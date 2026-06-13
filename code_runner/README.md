# code-runner

Self-hosted sandbox that executes **student Python** under resource limits and
returns pytest-style `stdout`/`stderr`. Replaces the remote Judge0 dependency.


## What it is

An internal HTTP service. The app backend's `SandboxCodeRunner` adapter calls
`POST /execute`; the service runs the program under a supervisor that applies
rlimits, a wall-clock timeout, and output caps, then classifies the outcome.

```
POST /execute
  { "language": "python", "source": "<student + unit tests>", "limits": {...?} }
->{ "status": "OK|RUNTIME_ERROR|TIMEOUT|OOM|OUTPUT_LIMIT|INTERNAL_ERROR",
    "stdout": "...", "stderr": "...", "exit_code": 0,
    "wall_time_ms": 11, "cpu_time_ms": 10, "memory_peak_kb": 35584,
    "stdout_truncated": false, "stderr_truncated": false }

GET /health -> { "status": "ok", "sandbox": "none", "max_concurrency": 4 }
```

## Isolation (v1, container-first)

The **container is the boundary** (set by compose): `network: none`, read-only
rootfs, `tmpfs` scratch at `/sandbox`, `cap_drop: ALL`, `no-new-privileges`,
`pids_limit`, memory cap, Docker's default seccomp profile. Inside it the
supervisor adds per-execution rlimits (CPU/AS/NPROC/NOFILE/FSIZE), a wall-clock
kill, and stdout/stderr byte caps.

**Hardening ladder** (documented, not in v1): `RUNNER_SANDBOX=nsjail` for
per-run namespaces + seccomp-bpf (already wired in `sandbox.py`), then gVisor
(`runsc`) as the container runtime.

## Configuration (env)

| Var | Default | Meaning |
|---|---|---|
| `RUNNER_SANDBOX` | `nsjail` | `none` (rlimits only, needs a locked-down container) or `nsjail`. The image sets `none`. |
| `RUNNER_PYTHON_BIN` | `sys.executable` | interpreter that runs student code (image: `/usr/local/bin/python`). |
| `RUNNER_WORKDIR_ROOT` | `/tmp` | parent of per-run scratch dirs (image: `/sandbox`, a tmpfs). |
| `RUNNER_MAX_CONCURRENCY` | `4` | bounded worker-pool size (semaphore). |
| `RUNNER_API_TOKEN` | _(unset)_ | if set, callers must send `X-Runner-Token`. |
| `RUNNER_NSJAIL_BIN` / `RUNNER_SECCOMP_POLICY` | — | nsjail mode only. |

## Tests

```bash
python code_runner/tests/test_supervisor.py   # containment suite, no pytest needed
```
The suite runs via the `none` path so it needs no elevated capabilities.
