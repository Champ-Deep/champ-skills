# Local voice control for desktop browsing

## Isolate the layers in order

1. **Identify the app's actual brain.** Inspect the installed version's CLI help, the process that owns its session port, and the app's startup log. Read back the loaded provider, exact model tag, speech backend, and local endpoints. Match the model tag against `ollama list` if Ollama is the selected runtime. A listener, a saved preference, or an installed model does not prove the app is using it. Ollama is needed only if a selected provider uses it; it does not supply microphone transcription in the setup below.
2. **Prove speech without the microphone.** Send a short, non-sensitive WAV with known words to the intended speech endpoint, then pass the same WAV through the app's own voice-file path in Dry Run. Check the actual transcript in both runs. A direct endpoint pass proves the server; a CLI transcript proves speech integration in that client, even if screen capture subsequently fails. Preserve and inspect the full result rather than filtering it to lines that say `voice`.
3. **Prove the real microphone path.** Read the current push-to-talk gesture and active input from the app, not a default shortcut from a binary or a generic microphone permission status. Have the user hold, speak a full benign sentence, and release. If the transcript is filler or in an unexpected language, inspect capture level or duration and isolate one competing hotkey at a time. Near-silent audio can yield plausible words; a language setting can reduce wrong-language output but cannot fix capture. Do not call the shortcut collision or mic fault confirmed without a discriminating test.
4. **Prove observation and action separately.** Start on a blank or disposable page. Ask the app in Guide or Dry Run to identify an obvious visible element. Require a real frame and a correct result. macOS permissions apply to the process that captures or injects input: verify the native app path rather than inferring it from a CLI test or vice versa. After the user enables Drive, use one explicitly authorized, reversible action, independently read back the visible result, and confirm the installed build's stop control before broader use. Test spoken playback in the app before claiming a spoken reply works.
5. **Measure and clean up after the replacement works.** Time warm endpoint transcription, the app's voice-file path, and screen-to-action separately. Compare identical inputs before swapping models. Inventory all consumers before removing a model or shared cache, keep a rollback path while verifying the replacement, and recheck the model inventory and live path after approved removal. Treat a running temporary server and startup persistence as separate checks: a saved LaunchAgent is only staged until the expected job owns the listener and the endpoint responds after a fresh login or service restart. Do not route around a supervisor restriction to load it.

## Verified component recipe: Freefall with whisper.cpp on Apple Silicon

Confirm supported arguments with the installed `whisper-server --help` and the app's own CLI help. Use a compatible GGML model from its publisher. Prefer the exact pinned artifact and compare `shasum -a 256` with the publisher's checksum for that artifact before loading. If a built-in model no longer matches its pinned digest, choose an independently verified compatible artifact or a different supported backend. Do not disable the integrity check.

The following loopback-only whisper.cpp configuration returned a correct transcript for a known speech fixture. The quantized `ggml-large-v3-turbo-q5_0.bin` ran through Metal. Set English only for an English task; check language requirements before pinning it.

```bash
whisper-server --host 127.0.0.1 --port 8178 \
  --inference-path /v1/audio/transcriptions -l en -m "$MODEL_FILE"
```

From a second shell, with `FIXTURE_WAV` pointing at the known local recording:

```bash
curl -fsS -w '\n%{time_total}s\n' \
  -F "file=@$FIXTURE_WAV" -F response_format=json \
  http://127.0.0.1:8178/v1/audio/transcriptions
```

For Freefall builds that expose `whisper-local`, use the bundled brain interpreter. Resolve `BRAIN_PYTHON` from the installed app's `Contents/Resources/brain/python/bin/python3`, then inspect output from:

```bash
"$BRAIN_PYTHON" -I -B -m freefall.cli doctor --stt whisper-local
"$BRAIN_PYTHON" -I -B -m freefall.cli run \
  --voice-file "$FIXTURE_WAV" --stt whisper-local \
  --provider ollama:qwen3-vl:4b --dry-run --max-turns 1
```

Use the exact locally installed compatible vision tag if different. `doctor` confirms the configured speech endpoint; the voice-file transcript confirms CLI integration. Neither verifies the GUI shortcut, microphone, screen, spoken reply, Drive, or login startup. Select `whisper-local` in the native app, relaunch as needed, and read back the loaded backend from the app process and log before the interactive checks above. Use synthetic or benign page content for privacy checks. Verify mode-specific data routes for microphone audio, screen frames, inference and replies before promising local-only processing; a local vision model alone does not establish that boundary.
