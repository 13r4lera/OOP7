#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_0_2.matrix.module import generate_matrix


def test_matrix() -> None:
    matrix = generate_matrix(3, 4, -5, 5)

    assert len(matrix) == 3
    assert all(len(row) == 4 for row in matrix)
    assert all(-5 <= value <= 5 for row in matrix for value in row)


def test_fixed_range() -> None:
    assert generate_matrix(2, 2, 5, 5) == [[5, 5], [5, 5]]


@pytest.mark.parametrize(
    "rows, columns, minimum, maximum",
    [
        (0, 3, 1, 10),
        (3, -1, 1, 10),
        (3, 3, 10, 1),
    ],
)
def test_invalid_matrix(rows: int, columns: int, minimum: int, maximum: int) -> None:
    with pytest.raises(ValueError):
        generate_matrix(rows, columns, minimum, maximum)
