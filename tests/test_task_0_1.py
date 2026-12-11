#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_0_1.combine.module import combine


@pytest.mark.parametrize(
    "first, second, expected",
    [
        ("4", "5", 9.0),
        ("2.5", "3.5", 6.0),
        ("a", "9", "a9"),
        ("9", "a", "9a"),
        ("Hello", "World", "HelloWorld"),
    ],
)
def test_combine(first: str, second: str, expected: float | str) -> None:
    assert combine(first, second) == expected
