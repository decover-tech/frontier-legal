"""Run a benchmark runner with the episode actions declared as native tools, for models that
cannot work without them.

Gemini 4 Neon, asked for one JSON action per turn with no tools declared, tries a native
function call and Google ends the turn with MALFORMED_FUNCTION_CALL. For the models in
MODELS this wrapper declares the actions (search, read, list_artifacts, read_artifact,
write_artifact, submit) as OpenRouter tools and turns the model's tool call back into the same
JSON action text the environment already accepts. Plain JSON text replies still work.
Environments, graders and other models' requests are unchanged.

The patch is applied in memory, so the runner and provider files whose hashes are recorded for
replay stay byte-identical; replay itself makes no API calls and is unaffected. model_compare
records which models ran through this wrapper in its state.json.

    python3 -m tools.model_compare.native_tools tools.litigation_tasks.run --task ... --model ...
"""
import json
import runpy
import sys

from tools.rlvr import providers

MODELS = {'google/gemini-4-neon'}


def _tool(name, description, properties=None, required=()):
    parameters = {'type': 'object', 'properties': properties or {}}
    if required:
        parameters['required'] = list(required)
    return {'type': 'function', 'function': {'name': name, 'description': description, 'parameters': parameters}}


_STRING, _INT = {'type': 'string'}, {'type': 'integer'}
TOOLS = [
    _tool('search', 'Search the collection; literal words or quoted phrases. Page with offset.',
          {'query': _STRING, 'offset': _INT}, ['query']),
    _tool('read', 'Read one document page. Page with offset; locator is optional.',
          {'document_id': _STRING, 'offset': _INT, 'locator': _STRING}, ['document_id']),
    _tool('list_artifacts', 'List the declared artifact paths.'),
    _tool('read_artifact', 'Read one declared artifact.', {'path': _STRING}, ['path']),
    _tool('write_artifact', 'Write one declared artifact. content_json is the artifact as a JSON string.',
          {'path': _STRING, 'content_json': _STRING}, ['path', 'content_json']),
    _tool('submit', 'End the episode. answer_json is the final answer, matching the output schema, as a JSON string.',
          {'answer_json': _STRING}, ['answer_json']),
]
JSON_FIELDS = {'content_json': 'content', 'answer_json': 'answer'}


def to_action(function):
    """A tool call -> the environment's JSON action. Unparseable JSON strings are passed through
    as strings, so the environment rejects them exactly as it would bad text."""
    try:
        arguments = json.loads(function.get('arguments') or '{}')
    except ValueError:
        arguments = {}
    action = {'tool': function.get('name')}
    for key, value in (arguments if isinstance(arguments, dict) else {}).items():
        if key in JSON_FIELDS:
            try:
                value = json.loads(value) if isinstance(value, str) else value
            except ValueError:
                pass
            key = JSON_FIELDS[key]
        action[key] = value
    return action


_request_spec, _normalize = providers.request_spec, providers.normalize


def request_spec(provider, model, messages, max_tokens, reasoning_effort=None):
    url, body = _request_spec(provider, model, messages, max_tokens, reasoning_effort)
    if provider == 'openrouter' and model in MODELS:
        body.update(tools=TOOLS, tool_choice='auto')
    return url, body


def normalize(provider, response, requested_model):
    reply = _normalize(provider, response, requested_model)
    message = ((response.get('choices') or [{}])[0].get('message') or {})
    calls = message.get('tool_calls') or []
    if provider == 'openrouter' and requested_model in MODELS and calls:
        reply['completion'] = json.dumps(to_action(calls[0].get('function') or {}), ensure_ascii=False)
        reply['native_tool_call'] = True
    return reply


providers.request_spec, providers.normalize = request_spec, normalize

if __name__ == '__main__':
    target = sys.argv[1]
    sys.argv = [target] + sys.argv[2:]
    runpy.run_module(target, run_name='__main__', alter_sys=True)
