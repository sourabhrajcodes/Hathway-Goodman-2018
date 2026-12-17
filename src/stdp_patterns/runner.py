"""Experiment runner: config -> seeds -> inputs -> simulation -> artifacts + manifest."""
from __future__ import annotations

import argparse
import dataclasses
import json
import math
import platform
import shlex
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import brian2
import matplotlib
import numpy as np

from .config import RunConfig, config_hash, load_config, validate_config
from .inputs import generate_inputs, save_inputs
from .metrics import evaluate_behavior
from .network import run_simulation
from .seeds import seed_all


def default_eval_window(duration_s: float) -> tuple[float, float]:
    """Evaluation tail covering the last min(duration_s / 3, 150) seconds."""
    tail_s = min(duration_s / 3.0, 150.0)
    return duration_s - tail_s, duration_s


def _git_sha() -> str:
    try:
        proc = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=Path(__file__).resolve().parent,
            capture_output=True,
            text=True,
            check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return "unknown"
    return proc.stdout.strip() or "unknown"


ARTIFACT_NAMES = ("summary.json", "output_spikes.npy", "final_weights.npy", "inputs.npz")


def _json_safe(value):
    if isinstance(value, float):
        return value if math.isfinite(value) else None
    if isinstance(value, dict):
        return {key: _json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_safe(item) for item in value]
    if isinstance(value, np.generic):
        return _json_safe(value.item())
    return value


def _cached_manifest(manifest_path: Path, cfg_hash: str) -> bool:
    if not manifest_path.exists():
        return False
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    if not (isinstance(manifest, dict) and manifest.get("config_hash") == cfg_hash):
        return False
    return all((manifest_path.parent / name).exists() for name in ARTIFACT_NAMES)


def run_config_and_save(
    config_path: str | Path, out_dir: str | Path, preset: str = "reduced"
) -> Path:
    """Run a config end-to-end and save outputs, summary, and manifest to out_dir.

    Skips the run when out_dir/manifest.json records the same config_hash and all
    output artifacts exist (tracked manifests in fresh clones lack gitignored binaries).
    """
    cfg: RunConfig = load_config(config_path)
    validate_config(cfg)
    out = Path(out_dir)
    manifest_path = out / "manifest.json"
    cfg_hash = config_hash(cfg)
    if _cached_manifest(manifest_path, cfg_hash):
        return out

    started = time.perf_counter()
    seed_all(cfg.seed)
    spikes = generate_inputs(cfg.input, cfg.duration_s, cfg.dt_s, cfg.seed)
    result = run_simulation(cfg, spikes)
    wall_time_s = time.perf_counter() - started

    eval_start_s, eval_end_s = default_eval_window(cfg.duration_s)
    pattern_duration_s = cfg.input.pattern_duration_ms / 1000.0
    summary = evaluate_behavior(
        result.output_spike_times_s,
        spikes.pattern_starts_s,
        pattern_duration_s,
        eval_start_s,
        eval_end_s,
    )

    out.mkdir(parents=True, exist_ok=True)
    np.save(out / "output_spikes.npy", result.output_spike_times_s)
    np.save(out / "final_weights.npy", result.final_weights)
    save_inputs(spikes, out / "inputs.npz")
    summary_payload = {
        **dataclasses.asdict(summary),
        "eval_start_s": eval_start_s,
        "eval_end_s": eval_end_s,
        "pattern_duration_s": pattern_duration_s,
        "input_spike_count": result.input_spike_count,
        "input_duplicate_fraction": spikes.duplicate_fraction,
    }
    (out / "summary.json").write_text(
        json.dumps(_json_safe(summary_payload), indent=2, allow_nan=False),
        encoding="utf-8",
    )

    manifest = {
        "git_sha": _git_sha(),
        "config_hash": cfg_hash,
        "seed": cfg.seed,
        "preset": preset,
        "packages": {
            "numpy": np.__version__,
            "brian2": brian2.__version__,
            "matplotlib": matplotlib.__version__,
            "python": platform.python_version(),
        },
        "created_at": datetime.now(timezone.utc).isoformat(),
        "wall_time_s": wall_time_s,
        "command": shlex.join(
            [
                sys.executable,
                "-m",
                "stdp_patterns.runner",
                "--config",
                str(config_path),
                "--out",
                str(out_dir),
                "--preset",
                preset,
            ]
        ),
    }
    # Written last so an interrupted run never looks like a cache hit.
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run an STDP pattern-learning config.")
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--preset", choices=("reduced", "paper"), default="reduced")
    args = parser.parse_args(argv)
    out = run_config_and_save(args.config, args.out, preset=args.preset)
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
