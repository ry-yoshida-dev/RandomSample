from random import Random
from typing import override

import pytest

from array_sampling import RandomGenerator, SampleResult


class ZeroFirst(Random):
    """Generator whose first number is exactly zero."""

    def __init__(self) -> None:
        super().__init__(0)
        self._is_first: bool = True

    @override
    def random(self) -> float:
        if self._is_first:
            self._is_first = False
            return 0.0
        return 0.5


class TestRandomGenerator:
    def test_open_interval_leaves_out_zero(self) -> None:
        assert RandomGenerator(ZeroFirst()).open_unit_interval() == 0.5


class TestSampleResult:
    def test_items_and_indices_must_pair_up(self) -> None:
        with pytest.raises(ValueError, match="same length"):
            _ = SampleResult(items=("a", "b"), indices=(0,))
