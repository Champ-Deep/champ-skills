---
name: open-model-runnability-probes
description: Use when checking if an upstream model will actually run.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [model, self-hosting, evaluation, huggingface, licensing, gpu]
    category: engineering
    related_skills: [upstream-model-integration]
---

# Open-model runnability probes

Cheap probes that settle whether an upstream model can actually run in a given
environment, BEFORE downloading weights or writing an adapter.

## When to Use

Load this when someone proposes adopting or self-hosting an upstream model and
you need to know whether it will run, whether it is downloadable, or whether a
community port is real. Pair with `upstream-model-integration`, which owns the
broader adoption verdict; this skill is the fast pre-flight that stops an
expensive download from being the discovery mechanism.

## The rule

**Never let a multi-gigabyte download be the thing that discovers a format
mismatch.** Every probe below costs seconds. Run them in order and report which
one settled the question.

Once weights are already downloading, switch to
`references/local-runtime-verification.md`: device benchmark warm vs cold,
fresh-frame timing for vision models, offline rerun, dependency freeze, the loader warnings that decide whether the numbers
can be trusted, and the disk-plus-swap gate that decides whether the load may
start at all.

## 0. Shortlist for the job and check hosted availability before downloading

Split the workload into roles before ranking candidates. For desktop vision, rank target grounding and multi-step task completion separately: a model that finds a button accurately is not necessarily the best planner. Use published results to prioritize tests, not as a pass on the app's own fixtures.

If hosted testing is requested, check the exact model ID, instruction variant and image-input support in the provider's public catalog and endpoint list. For OpenRouter, use `GET /api/v1/models` and `GET /api/v1/models/{author}/{slug}/endpoints` without credentials; use search and independent catalogs to discover candidates, not to prove they are callable. A public page alone does not prove a serving endpoint exists. Report each exact match separately from any larger or otherwise different stand-in, and distinguish listed from inference-tested.

Apply Deep's current provider permissions before any authenticated request, including free endpoints and fallback routes. If inference is not permitted, report the public lookup results and what remains untested. When permitted, use identical synthetic inputs for the hosted quality screen and the installed adapter test. Do not transfer hosted latency or accuracy to a local quantized build; verify both on the target machine.

## 1. Parse the config through the loader that would read it

A successful parse proves the schema matches. A `KeyError` on a nested key proves
incompatibility for the price of one HTTP request:

```bash
curl -s https://huggingface.co/ORG/REPO/raw/main/config.json | head -40
python -c "from <pkg>.models.lm import LmConfig; import json,urllib.request as u; \
  print(LmConfig.from_config_dict(json.load(u.urlopen('https://huggingface.co/ORG/REPO/raw/main/config.json'))))"
```

Compare `model_type` and the **nesting shape**, not parameter counts. A flat
schema and a nested `temporal`/`depformer`/`mimi` schema are different loaders
wearing the same model name, and a reference implementation for the base model
will usually only parse the flat one.

## 2. An artifact existing is not the artifact being loadable

Community ports and quantisations are published as inert weights more often than
not. Before planning around "the <port> build exists", confirm all three:

- a loader exists that reads this exact file layout,
- it exposes the feature you are buying (voice-prompt API, batching path),
- the package version you install actually contains that code path.

Grep the candidate library for the feature, not just the model card. A conversion
whose only working consumer is a Swift package is not reachable from Python.

## 3. Probe credential gating with an HTTP status, never from memory

```bash
curl -s -o /dev/null -w '%{http_code}\n' https://huggingface.co/ORG/REPO/resolve/main/config.json
```

`401`/`403` means gated. A licence accepted in the user's browser session does
**not** grant API access, only a token does. "I accepted the licence" is
unverified until this returns `200`; re-probe rather than trusting the report.

## 4. Check `runtime.stage` before handing over a hosted demo

```bash
curl -s https://huggingface.co/api/spaces/OWNER/NAME | python3 -c \
  "import sys,json; print(json.load(sys.stdin)['runtime']['stage'])"
```

Most community Spaces for a new model are dead. `BUILD_ERROR`, `RUNTIME_ERROR`,
`CONFIG_ERROR` and `PAUSED` all return HTTP 200 on the space page while the app
is unusable. Verify `RUNNING` before passing a link, and state plainly that a
hosted demo can assess quality but cannot settle a latency claim.

## 5. Read the licence on the CONVERSION, not only on the base model

A community quantisation of a commercially-licensed base may itself be
non-commercial (`cc-by-nc-*`). Check the conversion repo's own licence field
before planning any customer-facing use and label R&D-only builds as such out
loud. A commercial base licence does not travel with a derivative somebody else
relicensed.

## 6. Check the local device path is wired, not merely present

```bash
grep -rnE 'Literal\["cuda"\]|Literal\["cpu"\]|mps|device\.type' <server module>
```

A device selector reading `Literal["cuda"] | Literal["cpu"]` with the consumer
branch commented out means that path was abandoned, not merely slow.

## 7. Weigh the disk and the swap before you load

A model file that downloaded cleanly can still be unrunnable on the machine that
carries it. Weights, venv, framework and the swap the load will need all come out
of the same volume on a Mac:

```bash
df -h /             # free disk, after the download, not before
sysctl vm.swapusage  # swap in use; it lives on the same volume
du -sh <weights dir> # actual bytes on disk
```

Swap growth spends free disk one for one, so a machine already near its swap cap
has no room left to page in the weights: the load will either fail or spend its
time thrashing, and a benchmark run under that pressure measures swap traffic,
not the model, making any latency number worthless. Free the memory first (close
the VMs and browsers), watch swap shrink, then load. Report both numbers next to
any timing you publish: "fast on a machine that was paging" is not a result.

## Thinking-on-by-default skews every token and latency number

Qwen3-family builds (and R1-style distills) frequently default to narrated reasoning
IN the content stream. Before benchmarking or sizing: probe once with a one-line
task, and if the reply is a monologue, disable thinking for the real run.
OpenRouter: `"reasoning": {"enabled": false}` in the request body. Ollama:
`"think": false` at the TOP level of the chat body (message-level think is ignored).
On a small Mac this is often the difference between a 5s answer and a 150s one,
and thinking tokens count against max_tokens / num_predict, so a "cut off"
deliverable is usually a thinking-budget artifact, not a model failure. Re-run
truncated outputs with thinking off before scoring a model down.

## A background `uv` lock means something still owns the cache

`uv cache clean` blocks up to `UV_LOCK_TIMEOUT` (default 300 s) on
`~/.cache/uv/.lock` while an install or daemon holds it, so a cache-clean in a
timed-out shell looks like a hung command rather than a lock. Do not raise the
timeout to force it: find the holder (`pgrep -fl uv`) and either wait for it or
clean the tool caches that have no lock of their own (npm's `_npx` and
`_cacache`) so the disk win still lands while uv is busy.

## Reporting

Lead with the verdict and the probe that produced it. If a probe killed the
proposal, that is the headline. Separate verified from inferred: name the file,
the line, and the status code. Give the user only the decisions they can make,
with numbers attached, and say plainly what will not run until they act.

State disk, swap and free memory beside any timing taken under memory pressure:
such a number measures thrashing, not the model, and belongs in the caveat rather
than the verdict.
