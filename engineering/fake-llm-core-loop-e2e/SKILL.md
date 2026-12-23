---
name: fake-llm-core-loop-e2e
description: Use when an LLM app needs an offline end-to-end test.
---

# Fake OpenAI-compatible server for core-loop e2e tests

Rules learned building ChampOracle's core loop test:

- Put the fake under the tests tree and select it only via the existing base URL and key env vars. Never add a stub switch to the production client: the test then proves the real client path.
- Answer `response_format: json_schema` by schema title for prompts whose content matters (entity and edge extraction must name real entities, dedupe ints default to -1), and synthesise every other schema from the schema itself (non-empty arrays). Route `json_object` prompts by keywords.
- Agents act through `tools`: return one tool call (prefer a posting tool, args synthesised from its parameters schema), and answer in text when the last message is a tool result, or agent loops never end.
- Embeddings: deterministic hash vectors sized from the request's `dimensions`.
- Failure modes per test (slow, 500, malformed JSON, empty) plus a `mode_after` counter, so a failure can land mid-build after the first chunks are stored. That is the only way to catch half-written graphs.
- Run the backend as a real subprocess with env pointing at the fake. Write the fake's request log to a temp file on teardown for debugging.
- If something hangs, start the server with PYTHONFAULTHANDLER=1 and send SIGABRT to dump every thread's stack.
- Mark the test opt-in (`addopts = -m "not core_loop"`). Skip without Docker locally, but `pytest.fail` when `CI` is set so the guard cannot silently stop guarding.
- A repo `.env` can leak into tests through libraries that call `load_dotenv()` on their own (graphiti_core does). Patch `dotenv.load_dotenv` in conftest before those imports.
