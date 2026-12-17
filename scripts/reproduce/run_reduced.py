"""Run the reduced baseline config, save results + figures, and print summary JSON."""
from __future__ import annotations

import json
from pathlib import Path

from stdp_patterns.config import load_config
from stdp_patterns.figures import save_comparison_figures, save_epsp_figure
from stdp_patterns.runner import run_config_and_save

ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = ROOT / "experiments" / "configs" / "reduced_baseline.toml"
OUT_DIR = ROOT / "results" / "reduced_baseline"
FIG_DIR = OUT_DIR / "figures"


def main() -> int:
    out = run_config_and_save(CONFIG_PATH, OUT_DIR, preset="reduced")
    summary = json.loads((out / "summary.json").read_text(encoding="utf-8"))
    save_epsp_figure(load_config(CONFIG_PATH), out / "epsp.png")
    print(json.dumps(summary, indent=2))
    for path in save_comparison_figures(OUT_DIR, FIG_DIR):
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
