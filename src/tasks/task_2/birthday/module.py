#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from dataclasses import dataclass
from datetime import date

from tasks.task_2.exceptions.module import InvalidInputError


@dataclass(frozen=True)
class Birthday:
    surname: str
    name: str
    phone: str
    birth_date: date

    def __post_init__(self) -> None:
        if not self.surname.strip():
            raise InvalidInputError(self.surname, "Пустая фамилия")

        if not self.name.strip():
            raise InvalidInputError(self.name, "Пустое имя")

        digits = self.phone.removeprefix("+")

        if not digits.isascii() or not digits.isdigit():
            raise InvalidInputError(self.phone, "Некорректный номер телефона")

        if self.birth_date > date.today():
            raise InvalidInputError(
                self.birth_date, "Дата рождения находится в будущем"
            )

    def __str__(self) -> str:
        return (
            f"{self.surname:<18} "
            f"{self.name:<15} "
            f"{self.phone:<16} "
            f"{self.birth_date:%d.%m.%Y}"
        )
