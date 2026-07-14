# dynamo/log-report — Terminal-Bench 2 (Harbor) task

Parse an Apache-style access log into a small JSON summary report. This is the
**repaired** version of a deliberately broken authoring exercise.

## Task

Given `/app/access.log`, write `/app/report.json` — a single JSON object with:

- `total_requests` (int) — number of non-empty request lines
- `unique_ips` (int) — number of distinct client IPs (first field of each line)
- `top_path` (str) — most frequently requested path

## Layout

```
task.toml                  # TB2 Harbor config (artifacts array, [task]/[metadata]/[verifier]/[agent]/[environment])
instruction.md             # agent brief with 4 numbered success criteria
environment/
  Dockerfile               # base pinned by @sha256 digest; pytest baked in; no leaked solution
  access.log               # task input
solution/
  solve.sh                 # oracle entrypoint
  solve.py                 # reference solution
tests/
  test.sh                  # runs pytest, writes /logs/verifier/{reward.txt,ctrf.json}
  test_outputs.py          # 4 outcome tests, 1:1 with the success criteria
```

## Verifying

```
harbor run -p . -a oracle     # reference solution  -> reward 1.000
harbor run -p . --agent nop   # no-op agent          -> reward 0.000
```

Verified with Harbor 0.18.0: oracle passes all four outcome checks; the no-op
fails all four. The verifier recomputes the expected values directly from
`access.log` and compares them to the agent's report, so a wrong answer (e.g. an
off-by-one count) scores reward 0 — the check grades the real result, not the
presence of a file.
