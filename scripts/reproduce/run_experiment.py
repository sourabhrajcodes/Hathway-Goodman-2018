"""Run pre-registered extension experiments E1-E3 (vault 05 §3) and aggregate summaries.

Each condition/seed writes a per-run config (seed override) and calls the B7
runner into results/E<k>/<condition>/seed_<seed>/. Failures are caught per
condition/seed, recorded with traceback + wall time, and the sweep continues.
summary.csv/summary.json hold per-seed rows, per-condition aggregates,
paired-input hash checks, and the pre-registered verdict.
"""
from __future__ import annotations

import argparse
import csv
import dataclasses
import hashlib
import json
import math
import time
import traceback
import warnings
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np

from stdp_patterns.config import RunConfig, config_hash, load_config, validate_config
from stdp_patterns.runner import ARTIFACT_NAMES, run_config_and_save

ROOT = Path(__file__).resolve().parents[2]
CONFIG_DIR = ROOT / "experiments" / "configs"
RESULTS_DIR = ROOT / "results"

STOPPED = "STOPPED — infeasible"

CSV_COLUMNS = [
    "experiment",
    "condition",
    "seed",
    "rep",
    "status",
    "cached",
    "success",
    "hit_rate",
    "false_alarm_count",
    "mean_latency_ms",
    "n_output_spikes",
    "n_pattern_windows",
    "mean_w_pattern",
    "mean_w_nonpattern",
    "weight_separation",
    "weight_l2_to_linear",
    "weight_cosine_to_linear",
    "wall_time_s",
    "total_wall_time_s",
    "config_hash",
    "input_hash",
    "output_hash",
    "weights_hash",
    "error",
]

_ROW_DEFAULTS: dict[str, Any] = {
    "status": "error",
    "cached": False,
    "success": None,
    "hit_rate": None,
    "false_alarm_count": None,
    "mean_latency_ms": None,
    "n_output_spikes": None,
    "n_pattern_windows": None,
    "mean_w_pattern": None,
    "mean_w_nonpattern": None,
    "weight_separation": None,
    "weight_l2_to_linear": None,
    "weight_cosine_to_linear": None,
    "wall_time_s": None,
    "total_wall_time_s": None,
    "config_hash": None,
    "input_hash": None,
    "output_hash": None,
    "weights_hash": None,
    "error": None,
    "traceback": None,
    "warnings": [],
}


@dataclass(frozen=True)
class ConditionSpec:
    name: str
    config_file: str
    meta: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class ExperimentSpec:
    experiment_id: str
    title: str
    hypothesis: str
    criterion: str
    conditions: tuple[ConditionSpec, ...]
    seeds: tuple[int, ...]
    reps: int = 1


E1_CONDITIONS = tuple(
    ConditionSpec(
        name=f"k2_{k2}",
        config_file=f"E1_afterpotential_k2{k2}.toml",
        meta={"k2": k2, "afterpotential_A": -50.0 * k2},
    )
    for k2 in range(5)
)

E2_POLICIES = ("pre_post", "mean_ltp_ltd", "no_op")
E2_FREQS = ((0.25, "0.25"), (0.5, "0.50"))
E2_CONDITIONS = tuple(
    ConditionSpec(
        name=f"tie_{policy}_freq_{token}",
        config_file=f"E2_tie_{policy}_freq_{token}.toml",
        meta={"tie_policy": policy, "pattern_frequency": freq},
    )
    for freq, token in E2_FREQS
    for policy in E2_POLICIES
)

E3_INTEGRATORS = ("linear", "euler", "rk2", "rk4", "exponential_euler")
E3_CONDITIONS = tuple(
    ConditionSpec(
        name=f"integrator_{integrator}",
        config_file=f"E3_integrator_{integrator}.toml",
        meta={"integrator": integrator},
    )
    for integrator in E3_INTEGRATORS
)

EXPERIMENTS: dict[str, ExperimentSpec] = {
    "E1": ExperimentSpec(
        experiment_id="E1",
        title="Hyperpolarization (afterpotential) necessity: K2 -> afterpotential_A",
        hypothesis=(
            "H1: reducing/removing the afterpotential (K2 -> 0, A -> 0) degrades "
            "pattern-finding success/latency/false alarms/output rate vs baseline "
            "K2=3 (A=-3T), while K2=4 preserves or improves success/selectivity at "
            "lower output spike count (vault 05 §3.3)."
        ),
        criterion=(
            "H1 supported iff success count at K2=0 is lower than K2=3 by >=3/10 "
            "successful seeds (fallback 25-run preset: >=2/5) with paired-seed "
            "direction, AND >=1 secondary outcome degrades consistently across "
            "paired seeds with a traceable trend across K2; falsified if all K2 "
            "success counts differ from K2=3 by <=1 with no consistent paired "
            "secondary difference; capped at inconclusive on baseline floor/ceiling."
        ),
        conditions=E1_CONDITIONS,
        seeds=(0, 1, 2, 3, 4, 5, 6, 7, 8, 9),
        reps=1,
    ),
    "E2": ExperimentSpec(
        experiment_id="E2",
        title="Delta-t=0 tie policy x pattern presentation frequency at dt=1e-4",
        hypothesis=(
            "H2: at dt=1e-4 the Delta-t=0 tie policy affects learning and the "
            "degraded pattern_frequency=0.5 regime: mean_ltp_ltd (0.5*(a_plus+a_minus)) "
            "improves success and/or latency vs pre_post at frequency 0.5; pre_post "
            "at 0.5 is worse than at 0.25; no_op is distinct/intermediate (vault 05 §3.4)."
        ),
        criterion=(
            "H2 supported iff at frequency 0.5 mean_ltp_ltd beats pre_post by >=2 "
            "successful seeds (of 5) OR >=20% lower mean_latency_ms with equal/higher "
            "success and no false-alarm increase, AND pre_post at 0.5 is worse than "
            "at 0.25 (>=2 fewer successes or >=20% higher latency with no fewer "
            "successes); falsified if policies are indistinguishable at both "
            "frequencies or pre_post equals/beats mean_ltp_ltd at 0.5; capped at "
            "inconclusive on baseline floor/ceiling."
        ),
        conditions=E2_CONDITIONS,
        seeds=(0, 1, 2, 3, 4),
        reps=1,
    ),
    "E3": ExperimentSpec(
        experiment_id="E3",
        title="Integration-method sensitivity: five ODE integrators at dt=1e-4",
        hypothesis=(
            "H3: linear, euler, rk2 and rk4 agree on pattern-learning outcomes "
            "(success within +/-1 seed of linear, similar latency/hit/false-alarm/"
            "weights), while exponential_euler shows markedly lower success (>=2 "
            "fewer successful seeds of 5 than linear) (vault 05 §3.5)."
        ),
        criterion=(
            "H3 supported iff exponential_euler has >=2 fewer successful seeds than "
            "linear (of 5) while euler, rk2 and rk4 are each within +/-1 successful "
            "seed of linear with overlapping latency/false-alarm ranges; not supported "
            "if all five are within +/-1 of linear with no consistent latency/weight "
            "difference; any integrator that fails compile/run is STOPPED — infeasible; "
            "capped at inconclusive on baseline floor/ceiling."
        ),
        conditions=E3_CONDITIONS,
        seeds=(0, 1, 2, 3, 4),
        reps=1,
    ),
}
EXPERIMENT_SPECS = EXPERIMENTS


def write_config_toml(cfg: RunConfig, path: str | Path) -> None:
    """Write a RunConfig as TOML using the same flat schema load_config reads."""
    def fmt(value: Any) -> str:
        if isinstance(value, bool):
            return "true" if value else "false"
        if isinstance(value, int):
            return repr(value)
        if isinstance(value, float):
            if not math.isfinite(value):
                raise ValueError(f"non-finite config value: {value!r}")
            return repr(value)
        if isinstance(value, str):
            return json.dumps(value)
        raise TypeError(f"unsupported TOML value type: {type(value).__name__}")

    lines = [
        f"seed = {fmt(cfg.seed)}",
        f"dt_s = {fmt(cfg.dt_s)}",
        f"duration_s = {fmt(cfg.duration_s)}",
    ]
    for section in ("input", "neuron", "synapse"):
        obj = getattr(cfg, section)
        lines.extend(["", f"[{section}]"])
        for item in dataclasses.fields(obj):
            lines.append(f"{item.name} = {fmt(getattr(obj, item.name))}")
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _finite_float(value: Any) -> float | None:
    if value is None or isinstance(value, bool):
        return None
    try:
        out = float(value)
    except (TypeError, ValueError):
        return None
    return out if math.isfinite(out) else None


def _sanitize(value: Any) -> Any:
    if isinstance(value, float):
        return value if math.isfinite(value) else None
    if isinstance(value, dict):
        return {k: _sanitize(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_sanitize(v) for v in value]
    if isinstance(value, (np.floating,)):
        return _sanitize(float(value))
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (np.bool_,)):
        return bool(value)
    return value


def _format_warnings(caught: list[warnings.WarningMessage]) -> list[str]:
    seen: list[str] = []
    for item in caught:
        text = f"{item.category.__name__}: {item.message}"[:500]
        if text not in seen:
            seen.append(text)
        if len(seen) >= 20:
            break
    return seen


def _run_dir(exp_dir: Path, condition: str, seed: int, rep: int, reps: int) -> Path:
    base = exp_dir / condition / f"seed_{seed}"
    return base if reps == 1 else base / f"rep_{rep}"


def _load_status(status_path: Path, cfg_hash: str) -> dict[str, Any] | None:
    if not status_path.exists():
        return None
    try:
        payload = json.loads(status_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if isinstance(payload, dict) and payload.get("config_hash") == cfg_hash:
        return payload
    return None


def _execute_run(
    seed: int, base_cfg: RunConfig, out_dir: Path
) -> dict[str, Any]:
    """Run one condition/seed, reusing manifest cache hits or recorded failures."""
    out_dir.mkdir(parents=True, exist_ok=True)
    cfg = dataclasses.replace(base_cfg, seed=seed)
    validate_config(cfg)
    cfg_path = out_dir / "config.toml"
    write_config_toml(cfg, cfg_path)
    cfg_hash = config_hash(cfg)
    manifest_path = out_dir / "manifest.json"
    status_path = out_dir / "run_status.json"

    if manifest_path.exists() and all(
        (out_dir / name).exists() for name in ARTIFACT_NAMES
    ):
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            manifest = {}
        if isinstance(manifest, dict) and manifest.get("config_hash") == cfg_hash:
            status = _load_status(status_path, cfg_hash)
            return {
                "cached": True,
                "status": "ok",
                "total_wall_time_s": _finite_float(status.get("total_wall_time_s"))
                if status
                else _finite_float(manifest.get("wall_time_s")),
                "warnings": status.get("warnings", []) if status else [],
                "error": None,
                "traceback": None,
                "config_hash": cfg_hash,
            }

    status = _load_status(status_path, cfg_hash)
    if status is not None and status.get("status") == "error":
        # Cached failure: delete run_status.json to retry the run.
        return {
            "cached": True,
            "status": "error",
            "total_wall_time_s": _finite_float(status.get("total_wall_time_s")),
            "warnings": status.get("warnings", []),
            "error": status.get("error"),
            "traceback": status.get("traceback"),
            "config_hash": cfg_hash,
        }

    caught: list[warnings.WarningMessage] = []
    started = time.perf_counter()
    try:
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            run_config_and_save(cfg_path, out_dir, preset="reduced")
    except Exception as exc:  # noqa: BLE001 - infeasible condition must not abort sweep
        elapsed = time.perf_counter() - started
        tb = traceback.format_exc()
        payload = {
            "status": "error",
            "config_hash": cfg_hash,
            "total_wall_time_s": elapsed,
            "warnings": _format_warnings(caught),
            "error": f"{type(exc).__name__}: {exc}",
            "traceback": tb,
        }
        status_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        return {
            "cached": False,
            "status": "error",
            "total_wall_time_s": elapsed,
            "warnings": payload["warnings"],
            "error": payload["error"],
            "traceback": tb,
            "config_hash": cfg_hash,
        }

    elapsed = time.perf_counter() - started
    payload = {
        "status": "ok",
        "config_hash": cfg_hash,
        "total_wall_time_s": elapsed,
        "warnings": _format_warnings(caught),
    }
    status_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return {
        "cached": False,
        "status": "ok",
        "total_wall_time_s": elapsed,
        "warnings": payload["warnings"],
        "error": None,
        "traceback": None,
        "config_hash": cfg_hash,
    }


def _hash_arrays(arrays: dict[str, np.ndarray]) -> str:
    digest = hashlib.sha256()
    for name in sorted(arrays):
        arr = np.ascontiguousarray(arrays[name])
        digest.update(name.encode("utf-8"))
        digest.update(str(arr.dtype).encode("utf-8"))
        digest.update(str(arr.shape).encode("utf-8"))
        digest.update(arr.tobytes())
    return digest.hexdigest()


def _artifact_metrics(out_dir: Path) -> dict[str, Any]:
    keys = (
        "mean_w_pattern",
        "mean_w_nonpattern",
        "weight_separation",
        "input_hash",
        "output_hash",
        "weights_hash",
    )
    out: dict[str, Any] = {key: None for key in keys}
    try:
        with np.load(out_dir / "inputs.npz", allow_pickle=False) as data:
            times = np.asarray(data["times_s"])
            ids = np.asarray(data["neuron_ids"])
            starts = np.asarray(data["pattern_starts_s"])
            pattern_ids = np.asarray(data["pattern_neuron_ids"])
        out["input_hash"] = _hash_arrays(
            {
                "times_s": times,
                "neuron_ids": ids,
                "pattern_starts_s": starts,
                "pattern_neuron_ids": pattern_ids,
            }
        )
    except (OSError, ValueError, KeyError):
        pattern_ids = None
    try:
        weights = np.asarray(
            np.load(out_dir / "final_weights.npy", allow_pickle=False),
            dtype=np.float64,
        ).reshape(-1)
        out["weights_hash"] = _hash_arrays({"final_weights": weights})
    except (OSError, ValueError):
        weights = None
    try:
        output = np.asarray(
            np.load(out_dir / "output_spikes.npy", allow_pickle=False),
            dtype=np.float64,
        )
        out["output_hash"] = _hash_arrays({"output_spikes": output})
    except (OSError, ValueError):
        pass
    if weights is not None and pattern_ids is not None:
        mask = np.zeros(weights.size, dtype=bool)
        mask[pattern_ids.astype(np.int64)] = True
        if mask.any() and (~mask).any():
            mean_pat = float(weights[mask].mean())
            mean_non = float(weights[~mask].mean())
            out["mean_w_pattern"] = mean_pat
            out["mean_w_nonpattern"] = mean_non
            out["weight_separation"] = abs(mean_pat - mean_non)
    return out


def _collect_row(
    spec: ExperimentSpec,
    cond: ConditionSpec,
    seed: int,
    rep: int,
    out_dir: Path,
    runtime: dict[str, Any],
) -> dict[str, Any]:
    row: dict[str, Any] = {
        "experiment": spec.experiment_id,
        "condition": cond.name,
        "seed": seed,
        "rep": rep,
        **_ROW_DEFAULTS,
    }
    row["status"] = runtime["status"]
    row["cached"] = bool(runtime.get("cached"))
    row["config_hash"] = runtime.get("config_hash")
    row["total_wall_time_s"] = _finite_float(runtime.get("total_wall_time_s"))
    row["warnings"] = list(runtime.get("warnings", []))
    if runtime["status"] == "ok":
        try:
            summary = json.loads((out_dir / "summary.json").read_text(encoding="utf-8"))
            manifest = json.loads(
                (out_dir / "manifest.json").read_text(encoding="utf-8")
            )
        except (OSError, ValueError) as exc:
            row["status"] = "error"
            row["error"] = f"artifact read failed: {type(exc).__name__}: {exc}"
            row["traceback"] = traceback.format_exc()
            row["wall_time_s"] = row["total_wall_time_s"]
            return row
        row["success"] = bool(summary.get("success"))
        for key in ("hit_rate", "mean_latency_ms"):
            row[key] = _finite_float(summary.get(key))
        for key in ("false_alarm_count", "n_output_spikes", "n_pattern_windows"):
            value = summary.get(key)
            row[key] = int(value) if value is not None else None
        row["wall_time_s"] = _finite_float(manifest.get("wall_time_s"))
        row["config_hash"] = manifest.get("config_hash", row["config_hash"])
        row.update(_artifact_metrics(out_dir))
        return row

    row["error"] = runtime.get("error")
    row["traceback"] = runtime.get("traceback")
    row["wall_time_s"] = row["total_wall_time_s"]
    return row


def _load_weights(path: Path) -> np.ndarray | None:
    try:
        return np.asarray(
            np.load(path, allow_pickle=False), dtype=np.float64
        ).reshape(-1)
    except (OSError, ValueError):
        return None


def _add_e3_weight_distances(
    spec: ExperimentSpec, rows: list[dict[str, Any]], exp_dir: Path
) -> None:
    if spec.experiment_id != "E3":
        return
    linear = next(c for c in spec.conditions if c.meta.get("integrator") == "linear")
    linear_weights: dict[tuple[int, int], np.ndarray] = {}
    for row in rows:
        if row["condition"] == linear.name and row["status"] == "ok":
            weights = _load_weights(
                _run_dir(exp_dir, linear.name, row["seed"], row["rep"], spec.reps)
                / "final_weights.npy"
            )
            if weights is not None:
                linear_weights[(row["seed"], row["rep"])] = weights
    for row in rows:
        if row["status"] != "ok":
            continue
        weights = _load_weights(
            _run_dir(exp_dir, row["condition"], row["seed"], row["rep"], spec.reps)
            / "final_weights.npy"
        )
        ref = linear_weights.get((row["seed"], row["rep"]))
        if weights is None or ref is None:
            continue
        row["weight_l2_to_linear"] = float(np.linalg.norm(weights - ref))
        denom = float(np.linalg.norm(weights) * np.linalg.norm(ref))
        row["weight_cosine_to_linear"] = (
            float(np.dot(weights, ref) / denom) if denom > 0.0 else None
        )


def _mean(values: list[Any]) -> float | None:
    clean = [v for v in (_finite_float(x) for x in values) if v is not None]
    return float(np.mean(clean)) if clean else None


def _median(values: list[Any]) -> float | None:
    clean = [v for v in (_finite_float(x) for x in values) if v is not None]
    return float(np.median(clean)) if clean else None


def _aggregate_conditions(
    spec: ExperimentSpec, rows: list[dict[str, Any]]
) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for cond in spec.conditions:
        crows = [r for r in rows if r["condition"] == cond.name]
        ok = [r for r in crows if r["status"] == "ok"]
        err = [r for r in crows if r["status"] != "ok"]
        latencies = [
            r["mean_latency_ms"] for r in ok if r["mean_latency_ms"] is not None
        ]
        success_count = sum(1 for r in ok if r["success"] is True)
        status = "ok" if ok and not err else (STOPPED if err else "missing")
        out[cond.name] = {
            "condition": cond.name,
            "config_file": cond.config_file,
            "meta": dict(cond.meta),
            "status": status,
            "n_planned": len(spec.seeds) * spec.reps,
            "n_runs": len(crows),
            "n_ok": len(ok),
            "n_error": len(err),
            "success_count": success_count,
            "n_success": success_count,
            "n_latency_runs": len(latencies),
            "mean_latency_ms": _mean(latencies),
            "median_latency_ms": _median(latencies),
            "mean_hit_rate": _mean([r["hit_rate"] for r in ok]),
            "mean_false_alarm_count": _mean(
                [r["false_alarm_count"] for r in ok]
            ),
            "total_false_alarm_count": sum(
                int(r["false_alarm_count"])
                for r in ok
                if r["false_alarm_count"] is not None
            ),
            "mean_output_spikes": _mean([r["n_output_spikes"] for r in ok]),
            "mean_w_pattern": _mean([r["mean_w_pattern"] for r in ok]),
            "mean_w_nonpattern": _mean([r["mean_w_nonpattern"] for r in ok]),
            "mean_weight_separation": _mean(
                [r["weight_separation"] for r in ok]
            ),
            "mean_weight_l2_to_linear": _mean(
                [r["weight_l2_to_linear"] for r in ok]
            ),
            "mean_weight_cosine_to_linear": _mean(
                [r["weight_cosine_to_linear"] for r in ok]
            ),
            "wall_time_s": float(
                sum(
                    v
                    for v in (_finite_float(r["wall_time_s"]) for r in crows)
                    if v is not None
                )
            ),
            "errors": [
                {
                    "seed": r["seed"],
                    "rep": r["rep"],
                    "error": r["error"],
                    "traceback": r["traceback"],
                    "wall_time_s": r["wall_time_s"],
                }
                for r in err
            ],
        }
    return out


def _paired_input_check(
    spec: ExperimentSpec, rows: list[dict[str, Any]]
) -> dict[str, Any]:
    meta_by_cond = {c.name: c.meta for c in spec.conditions}
    groups: dict[tuple[Any, ...], list[str]] = {}
    for row in rows:
        if row["status"] != "ok" or not row["input_hash"]:
            continue
        meta = meta_by_cond[row["condition"]]
        if spec.experiment_id == "E2":
            key = (meta["pattern_frequency"], row["seed"], row["rep"])
        else:
            key = (row["seed"], row["rep"])
        groups.setdefault(key, []).append(row["input_hash"])
    mismatches = [
        {"group": list(key), "hashes": sorted(set(values))}
        for key, values in groups.items()
        if len(set(values)) > 1
    ]
    return {
        "grouping": "frequency+seed+rep" if spec.experiment_id == "E2" else "seed+rep",
        "groups_checked": len(groups),
        "mismatches": mismatches,
        "all_match": bool(groups) and not mismatches,
    }


def _find_condition(conditions: dict[str, dict[str, Any]], **filters: Any) -> dict[str, Any] | None:
    for agg in conditions.values():
        meta = agg.get("meta", {})
        if all(meta.get(k) == v for k, v in filters.items()):
            return agg
    return None


def _row_map(rows: list[dict[str, Any]], condition: str) -> dict[tuple[int, int], dict[str, Any]]:
    return {
        (r["seed"], r["rep"]): r
        for r in rows
        if r["condition"] == condition and r["status"] == "ok"
    }


def _paired_counts(
    rows: list[dict[str, Any]], cond_a: str, cond_b: str, metric: str
) -> dict[str, Any]:
    """Compare metric(A) vs metric(B) on paired (seed, rep) rows."""
    ma = _row_map(rows, cond_a)
    mb = _row_map(rows, cond_b)
    higher = lower = ties = 0
    for key in sorted(set(ma) & set(mb)):
        va = _finite_float(ma[key].get(metric))
        vb = _finite_float(mb[key].get(metric))
        if va is None or vb is None:
            continue
        if va > vb:
            higher += 1
        elif va < vb:
            lower += 1
        else:
            ties += 1
    return {
        "n_pairs": higher + lower + ties,
        "higher": higher,
        "lower": lower,
        "ties": ties,
    }


def _consistent(counts: dict[str, Any], direction: str, min_fraction: float = 0.8) -> bool:
    n = counts["n_pairs"]
    if n == 0:
        return False
    k = counts[direction]
    other = counts["lower"] if direction == "higher" else counts["higher"]
    return k >= max(1, math.ceil(min_fraction * n)) and other == 0


def _paired_success_counts(
    rows: list[dict[str, Any]], cond_a: str, cond_b: str
) -> dict[str, int]:
    """Count paired seeds where A fails while B succeeds (degraded) vs reverse."""
    ma = _row_map(rows, cond_a)
    mb = _row_map(rows, cond_b)
    degraded = improved = ties = 0
    for key in sorted(set(ma) & set(mb)):
        sa = bool(ma[key].get("success"))
        sb = bool(mb[key].get("success"))
        if sb and not sa:
            degraded += 1
        elif sa and not sb:
            improved += 1
        else:
            ties += 1
    return {"degraded": degraded, "improved": improved, "ties": ties}


def _any_consistent_paired_difference(
    rows: list[dict[str, Any]],
    condition_names: list[str],
    baseline: str,
    metrics: tuple[str, ...],
) -> tuple[bool, dict[str, Any]]:
    details: dict[str, Any] = {}
    any_diff = False
    for name in condition_names:
        if name == baseline:
            continue
        details[name] = {}
        for metric in metrics:
            counts = _paired_counts(rows, name, baseline, metric)
            consistent = _consistent(counts, "higher") or _consistent(counts, "lower")
            details[name][metric] = {**counts, "consistent": consistent}
            any_diff = any_diff or consistent
    return any_diff, details


def _monotonic(values: list[float | None], *, increasing: bool) -> bool:
    if not values or any(v is None for v in values):
        return False
    return all(
        (b >= a) if increasing else (b <= a)
        for a, b in zip(values, values[1:])
    )


def _metric_range(rows: list[dict[str, Any]], condition: str, metric: str) -> tuple[float, float] | None:
    vals = [
        v
        for v in (
            _finite_float(r.get(metric))
            for r in rows
            if r["condition"] == condition and r["status"] == "ok"
        )
        if v is not None
    ]
    return (min(vals), max(vals)) if vals else None


def _ranges_overlap(
    rows: list[dict[str, Any]], cond_a: str, cond_b: str, metric: str
) -> bool:
    ra = _metric_range(rows, cond_a, metric)
    rb = _metric_range(rows, cond_b, metric)
    if ra is None or rb is None:
        return False
    return max(ra[0], rb[0]) <= min(ra[1], rb[1])


def _verdict_e1(
    conditions: dict[str, dict[str, Any]], rows: list[dict[str, Any]]
) -> dict[str, Any]:
    names = [f"k2_{k}" for k in range(5)]
    missing = [n for n in names if n not in conditions]
    if missing:
        return {"verdict": STOPPED, "reasons": [f"missing conditions {missing}"], "details": {}}
    infeasible = [n for n in names if conditions[n]["status"] == STOPPED]
    if infeasible:
        return {
            "verdict": STOPPED,
            "reasons": [f"condition(s) {infeasible} marked STOPPED — infeasible; see errors/tracebacks"],
            "details": {"infeasible_conditions": infeasible},
        }
    baseline = conditions["k2_3"]
    low = conditions["k2_0"]
    n_ref = int(baseline["n_planned"])
    threshold = 3 if n_ref >= 10 else (2 if n_ref >= 5 else 1)
    diff = int(baseline["success_count"]) - int(low["success_count"])
    paired_success = _paired_success_counts(rows, "k2_0", "k2_3")
    secondary_directions = {
        "mean_latency_ms": "higher",
        "false_alarm_count": "higher",
        "n_output_spikes": "higher",
        "weight_separation": "lower",
    }
    secondary: dict[str, Any] = {}
    for metric, direction in secondary_directions.items():
        counts = _paired_counts(rows, "k2_0", "k2_3", metric)
        secondary[metric] = {
            **counts,
            "degrading_direction": direction,
            "consistent_degradation": _consistent(counts, direction),
        }
    any_secondary_diff, level_pair_diffs = _any_consistent_paired_difference(
        rows,
        names,
        "k2_3",
        ("mean_latency_ms", "false_alarm_count", "weight_separation"),
    )
    ordered = [conditions[n] for n in names]
    trends = {
        "success_counts": [int(c["success_count"]) for c in ordered],
        "success_nondecreasing": _monotonic(
            [int(c["success_count"]) for c in ordered], increasing=True
        ),
        "mean_latency_nonincreasing": _monotonic(
            [c["mean_latency_ms"] for c in ordered], increasing=False
        ),
        "mean_false_alarms_nonincreasing": _monotonic(
            [c["mean_false_alarm_count"] for c in ordered], increasing=False
        ),
        "mean_weight_separation_nondecreasing": _monotonic(
            [c["mean_weight_separation"] for c in ordered], increasing=True
        ),
    }
    traceable_trend = any(
        trends[key]
        for key in (
            "success_nondecreasing",
            "mean_latency_nonincreasing",
            "mean_false_alarms_nonincreasing",
            "mean_weight_separation_nondecreasing",
        )
    )
    baseline_floor = int(baseline["success_count"]) == 0
    all_ceiling = all(
        conditions[n]["n_ok"] > 0
        and conditions[n]["success_count"] == conditions[n]["n_ok"]
        for n in names
    )
    details = {
        "success_count_difference_k2_3_minus_k2_0": diff,
        "threshold_success_difference": threshold,
        "paired_success_k2_0_vs_k2_3": paired_success,
        "secondary_k2_0_vs_k2_3": secondary,
        "any_consistent_secondary_difference_vs_baseline": any_secondary_diff,
        "level_pair_differences": level_pair_diffs,
        "trends": trends,
        "traceable_trend": traceable_trend,
        "baseline_floor": baseline_floor,
        "all_levels_ceiling": all_ceiling,
    }
    if baseline_floor or all_ceiling:
        reasons = []
        if baseline_floor:
            reasons.append(
                "baseline K2=3 calibration at floor (0 successful seeds); shared §3.1 "
                "calibration caveat caps verdict at inconclusive with continuous outcomes reported"
            )
        if all_ceiling:
            reasons.append(
                "all K2 levels at ceiling (every run succeeded); shared §3.1 calibration caveat"
            )
        return {"verdict": "inconclusive", "reasons": reasons, "details": details}
    primary_ok = diff >= threshold
    paired_direction = paired_success["degraded"] > paired_success["improved"]
    secondary_ok = any(v["consistent_degradation"] for v in secondary.values())
    if primary_ok and paired_direction and secondary_ok and traceable_trend:
        return {
            "verdict": "supported",
            "reasons": [
                f"K2=0 success count is {diff} below K2=3 (threshold {threshold}) with paired degradation",
                "and a secondary outcome degrades consistently with a traceable trend across K2",
            ],
            "details": details,
        }
    all_within_1 = all(
        abs(int(conditions[n]["success_count"]) - int(baseline["success_count"])) <= 1
        for n in names
    )
    if all_within_1 and not any_secondary_diff:
        return {
            "verdict": "not supported",
            "reasons": [
                "all K2 success counts differ from K2=3 by <=1 seed and no secondary outcome "
                "shows a consistent paired difference (falsification criterion)"
            ],
            "details": details,
        }
    return {
        "verdict": "inconclusive",
        "reasons": [
            "effects are mixed or lack the pre-registered paired direction/traceable trend"
        ],
        "details": details,
    }

def _verdict_e2(
    conditions: dict[str, dict[str, Any]], rows: list[dict[str, Any]]
) -> dict[str, Any]:
    lookup: dict[tuple[str, float], dict[str, Any]] = {}
    for policy in E2_POLICIES:
        for freq, _token in E2_FREQS:
            agg = _find_condition(conditions, tie_policy=policy, pattern_frequency=freq)
            if agg is None:
                return {
                    "verdict": STOPPED,
                    "reasons": [f"missing condition tie_policy={policy} frequency={freq}"],
                    "details": {},
                }
            lookup[(policy, freq)] = agg
    infeasible = [
        f"{policy}@{freq}"
        for (policy, freq), agg in lookup.items()
        if agg["status"] == STOPPED
    ]
    if infeasible:
        return {
            "verdict": STOPPED,
            "reasons": [
                f"condition(s) {infeasible} marked STOPPED — infeasible; see errors/tracebacks"
            ],
            "details": {"infeasible_conditions": infeasible},
        }

    pp025 = lookup[("pre_post", 0.25)]
    pp050 = lookup[("pre_post", 0.5)]
    ml025 = lookup[("mean_ltp_ltd", 0.25)]
    ml050 = lookup[("mean_ltp_ltd", 0.5)]
    no025 = lookup[("no_op", 0.25)]
    no050 = lookup[("no_op", 0.5)]

    def lat(agg: dict[str, Any]) -> float | None:
        return _finite_float(agg.get("mean_latency_ms"))

    def fa(agg: dict[str, Any]) -> float | None:
        return _finite_float(agg.get("mean_false_alarm_count"))

    cells025 = [pp025, ml025, no025]
    floor = all(int(c["success_count"]) == 0 for c in cells025)
    ceiling = all(
        c["n_ok"] > 0 and int(c["success_count"]) == int(c["n_ok"]) for c in cells025
    )

    success_gain = int(ml050["success_count"]) - int(pp050["success_count"])
    latency_primary = (
        lat(ml050) is not None
        and lat(pp050) is not None
        and lat(ml050) <= 0.8 * lat(pp050)
        and int(ml050["success_count"]) >= int(pp050["success_count"])
        and fa(ml050) is not None
        and fa(pp050) is not None
        and fa(ml050) <= fa(pp050)
    )
    primary_ok = success_gain >= 2 or latency_primary
    secondary_degradation = (
        int(pp025["success_count"]) - int(pp050["success_count"]) >= 2
        or (
            lat(pp025) is not None
            and lat(pp050) is not None
            and lat(pp050) >= 1.2 * lat(pp025)
            and int(pp050["success_count"]) >= int(pp025["success_count"])
        )
    )

    indistinguishable: dict[str, Any] = {}
    for freq, token in E2_FREQS:
        aggs = [lookup[(p, freq)] for p in E2_POLICIES]
        counts = [int(a["success_count"]) for a in aggs]
        spread = max(counts) - min(counts)
        pair_details: dict[str, Any] = {}
        consistent_any = False
        for i, policy_a in enumerate(E2_POLICIES):
            for policy_b in E2_POLICIES[i + 1 :]:
                name_a = lookup[(policy_a, freq)]["condition"]
                name_b = lookup[(policy_b, freq)]["condition"]
                for metric in ("mean_latency_ms", "weight_separation"):
                    counts_ab = _paired_counts(rows, name_a, name_b, metric)
                    consistent = _consistent(counts_ab, "higher") or _consistent(
                        counts_ab, "lower"
                    )
                    consistent_any = consistent_any or consistent
                    pair_details[f"{policy_a}_vs_{policy_b}:{metric}"] = {
                        **counts_ab,
                        "consistent_difference": consistent,
                    }
        indistinguishable[token] = {
            "success_counts": counts,
            "success_spread": spread,
            "within_1": spread <= 1,
            "pair_details": pair_details,
            "no_consistent_paired_difference": not consistent_any,
            "indistinguishable": spread <= 1 and not consistent_any,
        }
    indistinguishable_all = all(v["indistinguishable"] for v in indistinguishable.values())
    prepost_equal_or_better = (
        not primary_ok
        and int(pp050["success_count"]) >= int(ml050["success_count"])
    )

    details = {
        "success_gain_mean_ltp_ltd_minus_pre_post_at_0.5": success_gain,
        "latency_primary_criterion_met": latency_primary,
        "primary_contrast_met": primary_ok,
        "secondary_pre_post_0.5_worse_than_0.25": secondary_degradation,
        "indistinguishable": indistinguishable,
        "pre_post_equal_or_better_than_mean_ltp_ltd_at_0.5": prepost_equal_or_better,
        "baseline_floor": floor,
        "baseline_ceiling": ceiling,
    }
    if floor or ceiling:
        reasons = []
        if floor:
            reasons.append(
                "baseline calibration at floor: 0 successful seeds in all frequency-0.25 cells; "
                "shared §3.1 calibration caveat caps verdict at inconclusive with continuous outcomes reported"
            )
        if ceiling:
            reasons.append(
                "baseline calibration at ceiling: every run succeeded in all frequency-0.25 cells; "
                "shared §3.1 calibration caveat"
            )
        return {"verdict": "inconclusive", "reasons": reasons, "details": details}
    if primary_ok and secondary_degradation:
        return {
            "verdict": "supported",
            "reasons": [
                "mean_ltp_ltd improves over pre_post at frequency 0.5 per pre-registered contrast "
                "and pre_post at 0.5 is worse than at 0.25"
            ],
            "details": details,
        }
    if indistinguishable_all or prepost_equal_or_better:
        return {
            "verdict": "not supported",
            "reasons": [
                "tie policies are indistinguishable at both frequencies or pre_post equals/beats "
                "mean_ltp_ltd at frequency 0.5 (falsification criterion)"
            ],
            "details": details,
        }
    return {
        "verdict": "inconclusive",
        "reasons": [
            "primary and/or secondary H2 contrast not met with mixed or below-threshold effects"
        ],
        "details": details,
    }

def _verdict_e3(
    conditions: dict[str, dict[str, Any]], rows: list[dict[str, Any]]
) -> dict[str, Any]:
    lookup: dict[str, dict[str, Any]] = {}
    for integrator in E3_INTEGRATORS:
        agg = _find_condition(conditions, integrator=integrator)
        if agg is None:
            return {
                "verdict": STOPPED,
                "reasons": [f"missing condition integrator={integrator}"],
                "details": {},
            }
        lookup[integrator] = agg
    infeasible = [
        integrator
        for integrator in E3_INTEGRATORS
        if lookup[integrator]["status"] == STOPPED
    ]
    if infeasible:
        return {
            "verdict": STOPPED,
            "reasons": [
                f"condition(s) {infeasible} marked STOPPED — infeasible; see errors/tracebacks"
            ],
            "details": {"infeasible_conditions": infeasible},
        }
    linear = lookup["linear"]
    exp = lookup["exponential_euler"]
    linear_name = linear["condition"]
    l_count = int(linear["success_count"])
    e_count = int(exp["success_count"])
    floor = l_count == 0
    ceiling_all = all(
        lookup[i]["n_ok"] > 0
        and int(lookup[i]["success_count"]) == int(lookup[i]["n_ok"])
        for i in E3_INTEGRATORS
    )
    exp_drop = (l_count - e_count) >= 2
    others_details: dict[str, Any] = {}
    others_ok = True
    for integrator in ("euler", "rk2", "rk4"):
        agg = lookup[integrator]
        cond_name = agg["condition"]
        count_ok = abs(int(agg["success_count"]) - l_count) <= 1
        latency_overlap = _ranges_overlap(
            rows, cond_name, linear_name, "mean_latency_ms"
        )
        fa_overlap = _ranges_overlap(
            rows, cond_name, linear_name, "false_alarm_count"
        )
        ok = count_ok and latency_overlap and fa_overlap
        others_details[integrator] = {
            "success_count_delta_vs_linear": int(agg["success_count"]) - l_count,
            "count_within_1": count_ok,
            "latency_range_overlap": latency_overlap,
            "false_alarm_range_overlap": fa_overlap,
            "ok": ok,
        }
        others_ok = others_ok and ok
    depart_others = any(
        abs(int(lookup[i]["success_count"]) - l_count) >= 2
        for i in ("euler", "rk2", "rk4")
    )
    all_within_1 = all(
        abs(int(lookup[i]["success_count"]) - l_count) <= 1 for i in E3_INTEGRATORS
    )
    non_linear_names = [
        lookup[i]["condition"] for i in E3_INTEGRATORS if i != "linear"
    ]
    consistent_diff, pair_details = _any_consistent_paired_difference(
        rows,
        non_linear_names,
        linear_name,
        ("mean_latency_ms", "false_alarm_count", "weight_separation"),
    )
    details = {
        "linear_success_count": l_count,
        "exponential_euler_success_count": e_count,
        "exponential_euler_drop": l_count - e_count,
        "exponential_euler_drop_ge_2": exp_drop,
        "others_details": others_details,
        "others_ok": others_ok,
        "depart_others_ge_2": depart_others,
        "all_within_1_of_linear": all_within_1,
        "any_consistent_paired_difference_vs_linear": consistent_diff,
        "pair_details": pair_details,
        "baseline_floor": floor,
        "all_levels_ceiling": ceiling_all,
    }
    if floor or ceiling_all:
        reasons = []
        if floor:
            reasons.append(
                "baseline linear calibration at floor (0 successful seeds); shared §3.1 "
                "calibration caveat caps verdict at inconclusive with continuous outcomes reported"
            )
        if ceiling_all:
            reasons.append(
                "all integrators at ceiling (every run succeeded); shared §3.1 calibration caveat"
            )
        return {"verdict": "inconclusive", "reasons": reasons, "details": details}
    if exp_drop and others_ok:
        return {
            "verdict": "supported",
            "reasons": [
                "exponential_euler has >=2 fewer successful seeds than linear while euler, rk2 "
                "and rk4 stay within +/-1 seed with overlapping latency/false-alarm ranges"
            ],
            "details": details,
        }
    if exp_drop and depart_others:
        return {
            "verdict": "inconclusive",
            "reasons": [
                "exponential_euler drops but euler/rk2/rk4 also depart by >=2 seeds; H3 isolation "
                "not supported on attribution"
            ],
            "details": details,
        }
    if exp_drop:
        return {
            "verdict": "inconclusive",
            "reasons": [
                "exponential_euler drops by >=2 seeds but euler/rk2/rk4 within-1/overlap criterion "
                "is not met"
            ],
            "details": details,
        }
    if all_within_1 and not consistent_diff:
        return {
            "verdict": "not supported",
            "reasons": [
                "all five integrators are within +/-1 successful seed of linear with no "
                "consistent paired latency/weight difference (falsification criterion)"
            ],
            "details": details,
        }
    if all_within_1:
        return {
            "verdict": "inconclusive",
            "reasons": [
                "success counts are within +/-1 seed of linear but consistent paired continuous "
                "differences exist (mixed)"
            ],
            "details": details,
        }
    return {
        "verdict": "not supported",
        "reasons": [
            "exponential_euler did not drop by >=2 seeds while another integrator departed; "
            "H3 pattern not observed"
        ],
        "details": details,
    }

def evaluate_verdict(
    spec: ExperimentSpec,
    conditions: dict[str, dict[str, Any]],
    rows: list[dict[str, Any]],
) -> dict[str, Any]:
    normalized = {
        name: (agg if "condition" in agg else {**agg, "condition": name})
        for name, agg in conditions.items()
    }
    if spec.experiment_id == "E1":
        return _verdict_e1(normalized, rows)
    if spec.experiment_id == "E2":
        return _verdict_e2(normalized, rows)
    if spec.experiment_id == "E3":
        return _verdict_e3(normalized, rows)
    raise ValueError(f"unknown experiment id: {spec.experiment_id!r}")


def _build_summary(
    spec: ExperimentSpec,
    rows: list[dict[str, Any]],
    exp_dir: Path,
    elapsed_s: float,
) -> dict[str, Any]:
    _add_e3_weight_distances(spec, rows, exp_dir)
    conditions = _aggregate_conditions(spec, rows)
    verdict = evaluate_verdict(spec, conditions, rows)
    summary = {
        "experiment": spec.experiment_id,
        "title": spec.title,
        "hypothesis": spec.hypothesis,
        "pre_registered_criterion": spec.criterion,
        "seeds": list(spec.seeds),
        "reps": spec.reps,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_wall_time_s": elapsed_s,
        "conditions": conditions,
        "paired_inputs": _paired_input_check(spec, rows),
        "rows": rows,
        "verdict": verdict,
    }
    return _sanitize(summary)


def _csv_value(value: Any) -> Any:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    return value


def _write_summary_files(exp_dir: Path, summary: dict[str, Any]) -> None:
    exp_dir.mkdir(parents=True, exist_ok=True)
    csv_path = exp_dir / "summary.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        for row in summary["rows"]:
            writer.writerow({col: _csv_value(row.get(col)) for col in CSV_COLUMNS})
    (exp_dir / "summary.json").write_text(
        json.dumps(summary, indent=2, allow_nan=False), encoding="utf-8"
    )


def _fmt_opt(value: Any, digits: int = 3) -> str:
    number = _finite_float(value)
    return "n/a" if number is None else f"{number:.{digits}f}"


def _print_summary(summary: dict[str, Any]) -> None:
    print(f"=== {summary['experiment']}: {summary['title']} ===")
    for name, agg in summary["conditions"].items():
        status = str(agg["status"]).replace("—", "-")
        print(
            f"  {name}: status={status} success={agg['success_count']}/{agg['n_ok']} "
            f"latency_ms={_fmt_opt(agg['mean_latency_ms'])} "
            f"hit_rate={_fmt_opt(agg['mean_hit_rate'])} "
            f"false_alarms={_fmt_opt(agg['mean_false_alarm_count'], 1)} "
            f"weight_sep={_fmt_opt(agg['mean_weight_separation'], 4)} "
            f"wall_s={_fmt_opt(agg['wall_time_s'], 1)}"
        )
    verdict = summary["verdict"]
    print(f"Verdict: {str(verdict['verdict']).replace('—', '-')}")
    for reason in verdict.get("reasons", []):
        print(f"  - {str(reason).replace('—', '-')}")
    paired = summary["paired_inputs"]
    print(
        f"Paired inputs all match: {paired['all_match']} "
        f"(groups={paired['groups_checked']})"
    )
    print(f"Summary: results/{summary['experiment']}/summary.json")


def run_experiment(
    spec: ExperimentSpec,
    config_dir: str | Path = CONFIG_DIR,
    results_dir: str | Path = RESULTS_DIR,
    *,
    verbose: bool = True,
) -> dict[str, Any]:
    config_dir = Path(config_dir)
    exp_dir = Path(results_dir) / spec.experiment_id
    exp_dir.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    rows: list[dict[str, Any]] = []
    for cond in spec.conditions:
        base_cfg = load_config(config_dir / cond.config_file)
        validate_config(base_cfg)
        for seed in spec.seeds:
            for rep in range(spec.reps):
                out_dir = _run_dir(exp_dir, cond.name, seed, rep, spec.reps)
                runtime = _execute_run(seed, base_cfg, out_dir)
                row = _collect_row(spec, cond, seed, rep, out_dir, runtime)
                rows.append(row)
                if verbose:
                    if runtime.get("cached"):
                        tag = "cached"
                    elif row["status"] == "ok":
                        tag = "ok"
                    else:
                        tag = "ERROR"
                    print(
                        f"[{spec.experiment_id}] {cond.name} seed={seed} {tag} "
                        f"success={row['success']} "
                        f"latency_ms={_fmt_opt(row['mean_latency_ms'])} "
                        f"wall_s={_fmt_opt(row['wall_time_s'], 1)}",
                        flush=True,
                    )
                    if row["status"] != "ok":
                        print(
                            f"  STOPPED/infeasible: {str(row.get('error'))[:300]}",
                            flush=True,
                        )
    summary = _build_summary(spec, rows, exp_dir, time.perf_counter() - started)
    _write_summary_files(exp_dir, summary)
    if verbose:
        _print_summary(summary)
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run pre-registered extension experiments E1-E3."
    )
    parser.add_argument(
        "--experiment",
        choices=("E1", "E2", "E3", "all"),
        default="all",
        help="Experiment to run (default: all).",
    )
    parser.add_argument("--config-dir", type=Path, default=CONFIG_DIR)
    parser.add_argument("--results-dir", type=Path, default=RESULTS_DIR)
    args = parser.parse_args(argv)
    names = ["E1", "E2", "E3"] if args.experiment == "all" else [args.experiment]
    for name in names:
        run_experiment(
            EXPERIMENTS[name],
            config_dir=args.config_dir,
            results_dir=args.results_dir,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
