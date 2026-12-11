#!/usr/bin/env python3
# -*- coding: utf-8 -*-


class InvalidInputError(Exception):
    def __init__(self, value: object, message: str) -> None:
        self.value = value
        self.message = message

        super().__init__(f"{value} -> {message}")


class InvalidMonthError(InvalidInputError):
    def __init__(self, month: object) -> None:
        super().__init__(month, "Месяц должен быть от 1 до 12")


class DataFormatError(Exception):
    pass


class UnknownCommandError(Exception):
    pass
