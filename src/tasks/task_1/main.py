#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Вариант 12. Проверка скорости автомобиля.
# Пользователь вводит текущую скорость автомобиля.
# Если значение превышает 200 км/ч, выбросите исключение
# SpeedLimitExceededError, содержащее текущую скорость
# и максимально допустимую (200).
#
# Пример:
# SpeedLimitExceededError: 230 -> превышен лимит скорости
# (200 км/ч).
# Иначе выведите: «Скорость в пределах нормы.»

from tasks.task_1.speed.module import (
    SpeedLimitExceededError,
    check_speed,
)


def main() -> None:
    try:
        speed = float(input("Введите скорость автомобиля: "))

        check_speed(speed)

        print("Скорость в пределах нормы.")

    except SpeedLimitExceededError as error:
        print(f"SpeedLimitExceededError: {error}")

    except ValueError as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
