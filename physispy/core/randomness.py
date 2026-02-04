from __future__ import annotations

import time
from abc import ABC, abstractmethod
from typing import Optional

import numpy as np


class Randomness(ABC):
    @abstractmethod
    def next_int(self, bound: Optional[int] = None) -> int:
        raise NotImplementedError

    @abstractmethod
    def next_double(self) -> float:
        raise NotImplementedError


class JavaUtilRandom(Randomness):
    # Java's LCG constants
    _multiplier = 0x5DEECE66D
    _addend = 0xB
    _mask = (1 << 48) - 1

    def __init__(self, seed: Optional[int] = None) -> None:
        if seed is None:
            seed = int(time.time() * 1000) & self._mask
        self.seed = 0
        self.set_seed(seed)

    def set_seed(self, seed: int) -> None:
        self.seed = (seed ^ self._multiplier) & self._mask

    def _next(self, bits: int) -> int:
        self.seed = (self.seed * self._multiplier + self._addend) & self._mask
        return self.seed >> (48 - bits)

    def next_int(self, bound: Optional[int] = None) -> int:
        if bound is None:
            return self._next(32) - (1 << 31)
        if bound <= 0:
            raise ValueError("bound must be positive")
        if (bound & (bound - 1)) == 0:
            return (bound * self._next(31)) >> 31
        while True:
            bits = self._next(31)
            val = bits % bound
            if bits - val + (bound - 1) >= 0:
                return val

    def next_double(self) -> float:
        high = self._next(26)
        low = self._next(27)
        return ((high << 27) + low) / float(1 << 53)


class MersenneTwister(Randomness):
    def __init__(self, seed: Optional[int] = None) -> None:
        if seed is None:
            seed = int(time.time() * 1000)
        self._rng = np.random.Generator(np.random.MT19937(seed))

    def next_int(self, bound: Optional[int] = None) -> int:
        if bound is None:
            return int(self._rng.integers(-(1 << 31), (1 << 31), dtype=np.int64))
        return int(self._rng.integers(0, bound, dtype=np.int64))

    def next_double(self) -> float:
        return float(self._rng.random())
