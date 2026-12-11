#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from random import randint


def generate_matrix(
    rows: int, columns: int, minimum: int, maximum: int
) -> list[list[int]]:
    if rows <= 0 or columns <= 0:
        raise ValueError("Размеры матрицы должны быть положительными")

    if minimum > maximum:
        raise ValueError("Нижняя граница больше верхней")

    return [[randint(minimum, maximum) for _ in range(columns)] for _ in range(rows)]
