import json
import shutil
import struct
import sys
from pathlib import Path

import matplotlib
import pytest

from stdp_patterns.config import config_hash
from stdp_patterns.figures import (
    _resolve_config,
    _verdict_text,
    save_comparison_figures,
)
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


def _png_phys_dpi(path):
    data = path.read_bytes()
    pos = len(PNG_MAGIC)
    while pos + 8 <= len(data):
        length = int.from_bytes(data[pos:pos + 4], "big")
        ctype = data[pos + 4:pos + 8]
        payload = data[pos + 8:pos + 8 + length]
        if ctype == b"pHYs":
            ppu_x, ppu_y, unit = struct.unpack(">IIB", payload)
            assert unit == 1
            return ppu_x * 0.0254, ppu_y * 0.0254
        pos += 12 + length
    return None


def _assert_pngs(paths, out_dir):
    assert len(paths) == len(EXPECTED_FIGURES)
    assert {Path(p).name for p in paths} == EXPECTED_FIGURES
    for p in paths:
        p = Path(p)
        assert p.parent == out_dir
        assert p.exists()
        assert p.stat().st_size > 1000
        assert p.read_bytes()[:8] == PNG_MAGIC
        dpi = _png_phys_dpi(p)
        assert dpi is not None
        assert dpi[0] == pytest.approx(150.0, abs=0.1)
        assert dpi[1] == pytest.approx(150.0, abs=0.1)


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


def test_resolve_config_requires_matching_hash(tiny_results, tmp_path):
    partial = tmp_path / "stale_config"
    partial.mkdir()
    for name in ("manifest.json", "summary.json"):
        shutil.copy2(tiny_results / name, partial / name)
    manifest = json.loads((partial / "manifest.json").read_text(encoding="utf-8"))
    missing = tmp_path / "deleted_tiny.toml"
    manifest["command"] = f"--config '{missing.as_posix()}'"
    (partial / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

    # Original config gone and no local config.toml: reduced fallback hash differs.
    with pytest.raises(ValueError, match="config_hash"):
        _resolve_config(partial)

    # A local config.toml with different constants must also fail.
    (partial / "config.toml").write_text(
        TINY_TOML.replace("seed = 7", "seed = 8"), encoding="utf-8"
    )
    with pytest.raises(ValueError, match="config_hash"):
        _resolve_config(partial)

    # Matching local config.toml is accepted even when the manifest path is gone.
    (partial / "config.toml").write_text(TINY_TOML, encoding="utf-8")
    cfg = _resolve_config(partial)
    assert config_hash(cfg) == manifest["config_hash"]


def test_resolve_config_missing_config_hash_raises(tmp_path):
    no_hash = tmp_path / "no_hash"
    no_hash.mkdir()
    (no_hash / "manifest.json").write_text("{}", encoding="utf-8")
    with pytest.raises(ValueError, match="config_hash"):
        _resolve_config(no_hash)


def test_run_reduced_cli_out_override(tmp_path, monkeypatch, capsys):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "reproduce"))
    import run_reduced

    out_dir = tmp_path / "custom_out"
    calls = {}

    def fake_run(config_path, out, preset):
        assert preset == "reduced"
        out = Path(out)
        out.mkdir(parents=True, exist_ok=True)
        (out / "summary.json").write_text(json.dumps({"success": False}), encoding="utf-8")
        calls["out"] = out
        return out

    def fake_figs(results_dir, fig_dir):
        calls["figs"] = (Path(results_dir), Path(fig_dir))
        return []

    monkeypatch.setattr(run_reduced, "run_config_and_save", fake_run)
    monkeypatch.setattr(
        run_reduced, "save_epsp_figure", lambda cfg, path: calls.setdefault("epsp", Path(path))
    )
    monkeypatch.setattr(run_reduced, "save_comparison_figures", fake_figs)

    assert run_reduced.main(["--out", str(out_dir)]) == 0
    assert calls["out"] == out_dir
    assert calls["epsp"] == out_dir / "epsp.png"
    assert calls["figs"] == (out_dir, out_dir / "figures")
    assert '"success": false' in capsys.readouterr().out


def test_verdict_text_derives_reason_from_summary_fields():
    assert _verdict_text(
        {"success": True, "hit_rate": 1.0, "false_alarm_count": 0, "mean_latency_ms": 2.0}
    ) == "SUCCESS: true"

    false_alarms = _verdict_text(
        {"success": False, "hit_rate": 1.0, "false_alarm_count": 632, "mean_latency_ms": 3.0}
    )
    assert "false_alarm_count=632" in false_alarms
    assert "hit_rate" not in false_alarms
    assert "mean_latency_ms" not in false_alarms

    missing_latency = _verdict_text(
        {
            "success": False,
            "hit_rate": 1.0,
            "false_alarm_count": 0,
            "mean_latency_ms": float("nan"),
        }
    )
    assert "mean_latency_ms" in missing_latency
    assert "false_alarm_count" not in missing_latency
    assert "hit_rate" not in missing_latency

    slow = _verdict_text(
        {"success": False, "hit_rate": 1.0, "false_alarm_count": 0, "mean_latency_ms": 10.0}
    )
    assert "mean_latency_ms=10.0" in slow

    low_hit_rate = _verdict_text(
        {"success": False, "hit_rate": 0.5, "false_alarm_count": 0, "mean_latency_ms": 3.0}
    )
    assert "hit_rate=0.5" in low_hit_rate
    assert "false_alarm_count" not in low_hit_rate
