# Local runtime verification (after the weights land)

The SKILL.md probes settle whether a download is worth doing. This settles whether
the installed runtime works, how fast it really is, and whether it stays local, all
before anything is wired to it.

## Procedure

1. **Install pinned, then freeze.** Dedicated venv, exact package version, then
   `pip freeze > requirements-lock.txt`. Pinning the model package does not pin
   torch/transformers/huggingface_hub; the freeze is what makes the setup
   reproducible next month.
2. **First inference on your own input**, not the model card's example. Print the
   structured output and the probability/score values so later runs are comparable.
3. **Benchmark the device the loader actually chose, warm and cold.**
   - Cold (first call) includes weight load, often download; it is not a latency
     number. Warm (second and third call) is the number to report, and report both.
   - Pass the accelerator explicitly when the API takes a device argument. The
     default resolved to CPU in one install while an explicit `device="mps"` gave
     a 200x speedup on the same machine, so the default device choice can dominate
     every latency claim about the model.
   - Measure on the target hardware. A T4 figure from the model card says nothing
     about this laptop.
   - For desktop vision, run the installed app's provider adapter with a synthetic
     screenshot and the app's expected output format. Warm up each candidate,
     then replay the same sequence of distinct frames for each model, varying
     harmless pixels outside the target while holding resolution, JPEG settings,
     prompt, and target constant. A repeated identical screenshot can hit the
     inference cache and hide the cost of processing a changed screen. Time a
     static cached screen separately if it represents a real workload.
   - Validate the expected answer with the installed parser before timing. In
     Freefall, compare the app's saved model and the CLI provider separately
     with Ollama's local tags. Use the bundled Python, planner prompt and
     `commands.parse_all` in the provider's coordinate space. A label such as
     `click @"Submit"` can look right but parse to no command. Move the target
     between trials and score one parsed click inside its actual bounds, with
     no extra actions. Include absent targets and count abstention separately from
     misclicks. Keep execution in dry-run or parser-only mode. Retry empty
     replies at the app's real token budget.
   - Isolate coordinate mismatches before scoring model quality. Use an off-center
     target on a non-square frame and compare the raw output against the app's
     pixel and normalized-grid interpretations. In Freefall, inspect
     `commands.coordinate_space(provider)` and replay the same output with
     `commands.parse_all(raw, width=w, height=h, space=...)` in `pixels` and
     `norm1000`. Check both against the known target bounds; in-range does not
     mean on-target. If the provider and upstream model use different conventions,
     verify a matched prompt and parser in dry-run before rejecting the checkpoint.
     Score the shipped adapter as shipped, and label alternate decoding separately.
   - Record first nonempty text delta and stream completion separately using a
     monotonic clock. Report valid outputs over attempts alongside median timings
     and run count. An empty response or a response the app cannot parse is not a
     fast step; inspect the stop reason and output budget before scoring it.
     Label this adapter latency, not app latency. To compare against a live
     product, time the same user-visible event through both apps, from input to a
     correct dry-run action. Do not infer live-mode speed from the adapter probe.
4. **Prove it is offline.** Rerun the same script with
   `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1`, ideally with networking down. A local
   model that silently phones home is not a local model, and a missing tokenizer or
   encoder config only shows up here.
5. **Record first-inference loader warnings as part of the verdict.** A loader that
   clamps an out-of-range hyperparameter shipped by the checkpoint is telling you
   the affected outputs are uncalibrated. Carry that caveat to wherever the numbers
   will be read; do not let it die in the terminal scrollback.
6. **Treat zero-shot as unproven.** Decision and classification checkpoints can
   score near chance on a domain task while looking confident. Run your own labelled
   examples before wiring it into a product path, and treat fine-tuning as the step
   that makes it usable rather than an optional extra.
7. **Price the disk and swap before the download, then again before loading.**
   Venv plus weights plus framework can cost multiple GB; check free space as part
   of the go/no-go, not after. On macOS swap lives on the same volume as the
   weights, so watch `sysctl vm.swapusage` while the download runs: swap growth
   spends free disk one for one. If swap is near capacity, do not load weights
   larger than the memory actually left, since the load will be served from disk
   and the benchmark will measure thrashing instead of the model. Free memory
   first (close the VMs and browsers), then load.
8. **Verify the bytes against the repo before trusting the file.** After a
   resumed (`curl -C -`) download completes, compare the file's size and
   `shasum -a 256` against the `lfs.oid` from
   `https://huggingface.co/api/models/ORG/REPO/tree/main`. A resume that retried
   a partial segment and an interrupted transfer both look finished to `ls`.
9. **Install into the runtime's own model directory.** Drop the GGUF where the
   server auto-discovers it (`~/.hermes/models` for Hermes's llama.cpp preset
   generation, not `~/models`), and keep the load as a separate, deliberate step:
   landing the file must not start the server or consume the memory yet.

## Pitfalls

- If the standalone llama.cpp build can load a GGUF but Hermes cannot, compare the actual server build and `general.architecture` failure before changing the weights. Hermes's managed runtime uses its own PM pin, not the shell's `llama-server`; an unsupported architecture will not be fixed by re-downloading. Use a supported engine update or a verified custom endpoint. Inspect listener PID and executable without dumping argv, which can contain the managed server's loopback API key.
- Current llama.cpp builds dropped `-no-cnv` from `llama-cli` (it exits 1 with `invalid argument`). For a one-shot smoke use `-st` (single turn) with `< /dev/null`, or `llama-completion`.
- A 17 GB mmap'd GGUF on a 32 GB Mac beside Chrome and OrbStack pushed swap from 7.7 to 18.6 GB and free disk from 25 to 13 GiB during `llama-bench`. Gate the run on free disk of at least 25 GiB after the download, and expect swap to stay high for a while after the model unloads.

## Reporting

Lead with: device, warm ms, cold ms, checkpoint size, disk cost, and whether the
offline rerun passed. Separate what you ran from what the model card claims.

State the swap and free-disk figures next to the timing when the machine was
under pressure: a load measured while swap was near capacity is a measurement of
thrashing, not of the model, and saying so is cheaper than a re-run.

A speed number published without those two figures is not reproducible on
another machine, so quote them in the same sentence as the number rather than in
a footnote the reader skips.
