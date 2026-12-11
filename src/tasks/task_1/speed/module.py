#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math

MAX_SPEED = 200


class SpeedLimitExceededError(Exception):
    def __init__(self, speed: float, limit: int) -> None:
        self.speed = speed
        self.limit = limit

        super().__init__(f"{speed:g} -> превышен лимит скорости ({limit} км/ч).")


def check_speed(speed: float) -> None:
    if not math.isfinite(speed) or speed < 0:
        raise ValueError("Некорректное значение скорости")

    if speed > MAX_SPEED:
        raise SpeedLimitExceededError(speed, MAX_SPEED)
