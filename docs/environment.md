# Local Environment (recorded 2026-12-17)

Environment for the local tests and reduced baseline run. Determinism is claimed only within this recorded environment/platform; cross-platform bitwise equality is not claimed (see `docs/method_notes.md` §1.4).

## Machine and Python

| Item | Value |
|---|---|
| OS | Windows 11 (`10.0.26300`, SP0), 64-bit ARM64 |
| `platform.platform()` | `Windows-11-10.0.26300-SP0` |
| Processor | ARMv8 64-bit, Qualcomm Technologies Inc. (Snapdragon), 8 logical CPUs |
| Python | 3.12.10 `[MSC v.1943 64 bit (ARM64)]` |
| Interpreter | `.venv\Scripts\python.exe` |
| pip | 26.3.1 |

## Package versions

Key packages installed in `.venv` (full pinned list in `constraints.txt`; generated 2026-12-17):

| Package | Version | Role |
|---|---|---|
| numpy | 2.5.5 | arrays and `default_rng` (PCG64) input generation |
| Brian2 | 2.10.1 | simulation engine |
| matplotlib | 3.11.2 | figures |
| joblib | 1.6.0 | declared dependency |
| pytest | 9.2.0 | test runner |
| Cython | 3.1.3 | Brian2 codegen support |
| sympy | 1.14.0 | Brian2 dependency |
| pyparsing | 3.3.4 | Brian2 dependency (source of the external `PyparsingDeprecationWarning` in tests) |
| setuptools | 84.2.1 | build backend/editable install |
| numba | not installed | optional `[numba]` extra; Numba seeding branch not exercised locally |

## Brian2 device and codegen target

- **Device:** default Brian2 `runtime` device; the package never calls `set_device` (upstream's `cpp_standalone` path is not used).
- **Codegen target:** Brian2 preference `prefs.codegen.target` is left at its default `"auto"`. On this machine it resolves to **`cython`** (Cython 3.1.3; Brian2's Cython availability compile test succeeds), not `numpy`. The pure-NumPy target is available as a fallback by setting `prefs.codegen.target = "numpy"`; it was not used for the recorded runs.

Verify the resolved target:

```powershell
.venv\Scripts\python.exe -c "from brian2 import prefs; from brian2.devices.device import auto_target; print(prefs.codegen.target, auto_target().class_name)"
# auto cython
```

## Setup from scratch

Windows (PowerShell), from the repository root:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -U pip
.venv\Scripts\python.exe -m pip install -e ".[dev]" -c constraints.txt
```

Linux/macOS: replace `.venv\Scripts\python.exe` with `.venv/bin/python`. Optional Numba extra: `pip install -e ".[dev,numba]"` (unpinned here because Numba was not installed when `constraints.txt` was frozen). Omit `-c constraints.txt` if resolving newer compatible versions instead of the recorded pins.

### `constraints.txt`

Generated with:

```powershell
.venv\Scripts\python.exe -m pip freeze --exclude-editable > constraints.txt
```

`--exclude-editable` omits the project's own editable `-e ...` line, which pip does not allow in constraints files; `constraints.txt` pins the third-party direct and transitive dependencies used for the recorded runs. Use it via `pip install -e ".[dev]" -c constraints.txt`.

## Commands

Run from the repository root:

```powershell
# Full test suite
.venv\Scripts\python.exe -m pytest -q

# Fetch the pinned upstream reference read-only under reference/ (gitignored)
.venv\Scripts\python.exe scripts\fetch_reference.py

# Reduced baseline + figures under results/reduced_baseline
.venv\Scripts\python.exe scripts\reproduce\run_reduced.py
```

The reduced baseline was measured on this environment at 93.90 s total script time (`manifest.json` `wall_time_s = 51.1684 s`); see `docs/method_notes.md` §4. Paper-scale and upstream reference baselines were not run (reference environment blocked; `docs/deviation_log.md` §5).

## Verification

Full test suite run twice at B11 on 2026-12-17 in this environment: `110 passed, 58 warnings` both times (59.13 s and 43.88 s). After the B12/B13 test additions the local full suite at B13 is `127 passed, 62 warnings` (123.74 s, warm Cython cache). In the fresh-clone verification the same suite was `127 passed, 62 warnings in 1816.35s (0:30:16)` exit 0 with a cold Cython cache (70 Cython extensions compiled on this Windows/MSVC machine); commands/outcomes are recorded in `docs/results_summary.md` §5. All warnings are the external Brian2 `PyparsingDeprecationWarning` (`parseAll` argument deprecated in pyparsing).
