#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import date

from tasks.task_2.birthday.module import Birthday
from tasks.task_2.exceptions.module import (
    DataFormatError,
    InvalidInputError,
    InvalidMonthError,
)


@dataclass
class BirthdayList:
    records: list[Birthday] = field(default_factory=list)

    def add(self, record: Birthday) -> None:
        self.records.append(record)
        self.sort()

    def sort(self) -> None:
        self.records.sort(
            key=lambda record: (
                record.surname.casefold(),
                record.name.casefold(),
            )
        )

    def select(self, month: int) -> list[Birthday]:
        if not 1 <= month <= 12:
            raise InvalidMonthError(month)

        return [record for record in self.records if record.birth_date.month == month]

    def search(self, surname: str) -> list[Birthday]:
        return [
            record
            for record in self.records
            if record.surname.casefold() == surname.casefold()
        ]

    def __str__(self) -> str:
        if not self.records:
            return "Список записей пуст."

        lines = [
            f"{'Фамилия':<18} {'Имя':<15} {'Телефон':<16} Дата рождения",
            "-" * 67,
        ]

        lines.extend(str(record) for record in self.records)

        return "\n".join(lines)

    def save(self, filename: str) -> None:
        root = ET.Element("items")

        for record in self.records:
            item = ET.SubElement(root, "item")

            ET.SubElement(item, "surname").text = record.surname
            ET.SubElement(item, "name").text = record.name
            ET.SubElement(item, "phone").text = record.phone
            ET.SubElement(item, "birth_date").text = record.birth_date.isoformat()

        tree = ET.ElementTree(root)
        ET.indent(tree, space="    ")

        tree.write(
            filename,
            encoding="utf-8",
            xml_declaration=True,
        )

    def load(self, filename: str) -> None:
        try:
            root = ET.parse(filename).getroot()

            if root.tag != "items":
                raise DataFormatError("Некорректный корневой элемент XML")

            records: list[Birthday] = []

            for item in root:
                required = {"surname", "name", "phone", "birth_date"}

                if (
                    item.tag != "item"
                    or len(item) != 4
                    or {child.tag for child in item} != required
                    or any(len(child) for child in item)
                ):
                    raise DataFormatError("Некорректная структура записи")

                surname = item.findtext("surname", "")
                name = item.findtext("name", "")
                phone = item.findtext("phone", "")
                birth_date = item.findtext("birth_date", "")

                record = Birthday(
                    surname,
                    name,
                    phone,
                    date.fromisoformat(birth_date),
                )

                records.append(record)

            self.records = records
            self.sort()

        except (ET.ParseError, ValueError, InvalidInputError) as error:
            raise DataFormatError(f"Некорректное содержимое XML: {error}") from error
