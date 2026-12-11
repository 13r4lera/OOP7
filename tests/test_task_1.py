#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_1.speed.module import (
    SpeedLimitExceededError,
    check_speed,
)


@pytest.mark.parametrize("speed", [0, 150, 200])
def test_valid_speed(speed: float) -> None:
    check_speed(speed)


def test_speed_limit() -> None:
    with pytest.raises(SpeedLimitExceededError) as error:
        check_speed(230)

    assert error.value.speed == 230
    assert error.value.limit == 200
    assert "превышен лимит скорости" in str(error.value)


@pytest.mark.parametrize("speed", [-10, float("nan"), float("inf")])
def test_invalid_speed(speed: float) -> None:
    with pytest.raises(ValueError):
        check_speed(speed)
