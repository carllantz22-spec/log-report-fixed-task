# log-report — fixed Terminal-Bench 2 (Harbor) task

A repaired Harbor task: parse an Apache-style access log into a small JSON report.
The original authoring was broken in several ways; this repo contains the corrected,
reproducible, honestly-graded version.

## Run it

```bash
harbor run -p log-report -a oracle     # reference solution  -> reward 1
harbor run -p log-report --agent nop   # no-op agent         -> reward 0
```

## Layout

```
log-report/
  task.toml                 # valid TB2 TOML; artifacts = ["/app/report.json"]
  instruction.md            # unambiguous, 4 numbered success criteria
  environment/
    Dockerfile              # base pinned by @sha256 digest; no leaked solution
    access.log              # task input
  solution/
    solve.sh, solve.py      # oracle -> writes /app/report.json
  tests/
    test.sh                 # writes /logs/verifier/reward.txt + ctrf.json
    test_outputs.py         # one test per success criterion; checks real values
```

## Defects fixed

1. **task.toml `artifacts`** was a string (`"/app/out.json"`) pointing at the wrong
   file — this made Harbor's `TaskConfig` validation fail and rejected the whole task.
   Now a top-level array pointing at the real output: `artifacts = ["/app/report.json"]`.
2. **Unpinned base image** (`FROM python:latest`) → pinned by digest
   (`python@sha256:d50fb7611f86...`, official `python:3.12-slim-bookworm`).
3. **Leaked reference solution** — `environment/solution_hint.py` was copied into the
   agent image. File removed and the `COPY` line deleted; `/app` now holds only
   `access.log`.
4. **Gameable verifier** — tests only checked that the file existed. Now each test
   checks the real values (total_requests=6, unique_ips=3, top_path=/index.html),
   recomputed independently from the log.
5. **Wrong reward path / no CTRF** — `test.sh` wrote `/app/reward.txt` and emitted no
   CTRF. Now writes `/logs/verifier/reward.txt` and `pytest --ctrf /logs/verifier/ctrf.json`.
6. **Ambiguous instruction** — rewritten with the exact output path, JSON schema, and
   four numbered success criteria that map 1:1 to the four verifier tests.

Plus: `allow_internet = false` — the task builds its verifier deps at image-build time
and grades fully offline.

## Verifier results

| Run | reward.txt | CTRF |
| --- | --- | --- |
| `oracle` | 1 | 4 passed / 0 failed |
| `nop` | 0 | 0 passed / 4 failed |
