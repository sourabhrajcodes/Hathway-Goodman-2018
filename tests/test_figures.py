import shutil
from pathlib import Path

import matplotlib
import pytest

from stdp_patterns.figures import save_comparison_figures
from stdp_patterns.runner import run_config_and_save

TINY_TOML = """
seed = 7
dt_s = 1e-4
duration_s = 0.2

[input]
n_neurons = 4
pattern_fraction = 0.5
pattern_duration_ms = 20.0
pattern_frequency = 0.5
jitter_sd_ms = 0.0

[synapse]
w_initial = 0.475
"""

EXPECTED_FIGURES = {
    "fig1_epsp_kernel.png",
    "fig2_learning_rules.png",
    "fig3_raster_weights.png",
    "fig4_manifest_summary.png",
}
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


@pytest.fixture(scope="module")
def tiny_results(tmp_path_factory):
    root = tmp_path_factory.mktemp("comparison_figures")
    cfg_path = root / "tiny.toml"
    cfg_path.write_text(TINY_TOML, encoding="utf-8")
    out_dir = root / "run"
    run_config_and_save(cfg_path, out_dir, preset="reduced")
    return out_dir


def _assert_pngs(paths, out_dir):
    assert len(paths) == len(EXPECTED_FIGURES)
    assert {Path(p).name for p in paths} == EXPECTED_FIGURES
    for p in paths:
        p = Path(p)
        assert p.parent == out_dir
        assert p.exists()
        assert p.stat().st_size > 1000
        assert p.read_bytes()[:8] == PNG_MAGIC


def test_save_comparison_figures_creates_pngs(tiny_results, tmp_path):
    rc_before = dict(matplotlib.rcParams)
    out_dir = tmp_path / "figures"
    paths = save_comparison_figures(tiny_results, out_dir)
    _assert_pngs(paths, out_dir)
    # Agg backend, non-interactive, and no global rcParams/style leak.
    assert matplotlib.get_backend().lower() == "agg"
    assert not matplotlib.is_interactive()
    assert dict(matplotlib.rcParams) == rc_before


def test_save_comparison_figures_regenerates_missing_arrays(tiny_results, tmp_path):
    partial = tmp_path / "partial_results"
    partial.mkdir()
    for name in ("manifest.json", "summary.json"):
        shutil.copy2(tiny_results / name, partial / name)
    out_dir = tmp_path / "regen_figures"
    paths = save_comparison_figures(partial, out_dir)
    _assert_pngs(paths, out_dir)


def test_save_comparison_figures_missing_results_raises(tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()
    with pytest.raises(FileNotFoundError, match="manifest.json"):
        save_comparison_figures(empty, tmp_path / "figs")

    summary_only = tmp_path / "summary_only"
    summary_only.mkdir()
    (summary_only / "manifest.json").write_text("{}", encoding="utf-8")
    with pytest.raises(FileNotFoundError, match="summary.json"):
        save_comparison_figures(summary_only, tmp_path / "figs2")
