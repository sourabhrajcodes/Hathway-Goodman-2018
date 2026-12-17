"""Deterministic seeding across NumPy, Brian2, and optional Numba."""
from __future__ import annotations

from dataclasses import dataclass

import brian2
import numpy as np

try:
    import numba

    _NUMBA_VERSION: str | None = numba.__version__

    @numba.njit
    def _seed_numba(seed: int) -> None:
        np.random.seed(seed)
except ImportError:
    _NUMBA_VERSION = None
    _seed_numba = None


@dataclass(frozen=True)
class SeedRecord:
    seed: int
    numpy_version: str
    brian2_version: str
    numba_version: str | None


def seed_all(seed: int) -> SeedRecord:
    """Seed global NumPy, Brian2, and (if installed) Numba RNGs.

    Legacy NumPy/Brian2/Numba seeding is reduced modulo 2**32 (the legacy
    NumPy seed range); ``SeedRecord.seed`` and ``generate_inputs`` keep the
    full non-negative integer.
    """
    if isinstance(seed, bool) or not isinstance(seed, int) or seed < 0:
        raise ValueError(f"seed must be a non-negative int, got {seed!r}")
    seed32 = seed % 2**32
    np.random.seed(seed32)
    brian2.seed(seed32)  # also resets the global NumPy state and Brian2 rand buffers
    if _seed_numba is not None:
        _seed_numba(seed32)
    return SeedRecord(
        seed=seed,
        numpy_version=np.__version__,
        brian2_version=brian2.__version__,
        numba_version=_NUMBA_VERSION,
    )
