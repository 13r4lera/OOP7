#!/usr/bin/env python3
# -*- coding: utf-8 -*-


def combine(first: str, second: str) -> float | str:
    try:
        return float(first) + float(second)
    except ValueError:
        return first + second
