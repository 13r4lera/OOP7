#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Решите следующую задачу: напишите программу, которая будет
# генерировать матрицу из случайных целых чисел.
# Пользователь может указать число строк и столбцов, а также
# диапазон целых чисел. Произведите обработку ошибок ввода
# пользователя.

from tasks.task_0_2.matrix.module import generate_matrix


def main() -> None:
    try:
        rows = int(input("Введите количество строк: "))
        columns = int(input("Введите количество столбцов: "))
        minimum = int(input("Введите нижнюю границу: "))
        maximum = int(input("Введите верхнюю границу: "))

        matrix = generate_matrix(rows, columns, minimum, maximum)

        print("Сгенерированная матрица:")

        for row in matrix:
            print(*row)

    except ValueError as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
