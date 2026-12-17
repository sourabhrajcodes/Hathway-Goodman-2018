import importlib.util

import brian2
import numpy as np
from stdp_patterns.seeds import SeedRecord, seed_all

def test_seed_repeatable():
    r1 = seed_all(42); x1 = np.random.random(3)
    r2 = seed_all(42); x2 = np.random.random(3)
    assert r1.seed == r2.seed == 42
    assert np.array_equal(x1, x2)

def test_different_seed_differs():
    seed_all(1); a = np.random.random(3)
    seed_all(2); b = np.random.random(3)
    assert not np.array_equal(a, b)

def test_seed_record_versions():
    rec = seed_all(0)
    assert isinstance(rec, SeedRecord)
    assert rec.seed == 0
    assert rec.numpy_version == np.__version__
    assert rec.brian2_version == brian2.__version__
    if importlib.util.find_spec("numba") is None:
        assert rec.numba_version is None
    else:
        assert isinstance(rec.numba_version, str)
    assert seed_all(0) == rec

def test_seed_all_does_not_touch_local_rng():
    # seed_all must not disturb a freshly created independent Generator.
    g = np.random.default_rng(5)
    expected = np.random.default_rng(5).random(3)
    seed_all(99)
    assert np.array_equal(g.random(3), expected)
