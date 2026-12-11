#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import logging
from datetime import date
from pathlib import Path

import pytest

from tasks.task_2.birthday.module import Birthday
from tasks.task_2.exceptions.module import (
    DataFormatError,
    InvalidInputError,
    InvalidMonthError,
)
from tasks.task_2.main import main, read_month
from tasks.task_2.storage.module import BirthdayList


@pytest.fixture
def storage() -> BirthdayList:
    records = BirthdayList()

    records.add(Birthday("Петров", "Пётр", "79000000002", date(2004, 7, 20)))
    records.add(Birthday("Иванов", "Иван", "79000000001", date(2005, 3, 15)))

    return records


def test_add_and_sort(storage: BirthdayList) -> None:
    assert len(storage.records) == 2
    assert storage.records[0].surname == "Иванов"
    assert storage.records[1].surname == "Петров"


def test_select(storage: BirthdayList) -> None:
    records = storage.select(3)

    assert len(records) == 1
    assert records[0].surname == "Иванов"
    assert storage.select(12) == []


@pytest.mark.parametrize("month", [0, 13])
def test_invalid_month(storage: BirthdayList, month: int) -> None:
    with pytest.raises(InvalidMonthError):
        storage.select(month)


def test_search(storage: BirthdayList) -> None:
    assert storage.search("иванов") == [storage.records[0]]
    assert storage.search("Сидоров") == []


def test_empty_storage() -> None:
    assert str(BirthdayList()) == "Список записей пуст."


@pytest.mark.parametrize(
    "surname, name, phone",
    [
        ("", "Иван", "79000000001"),
        ("Иванов", "", "79000000001"),
        ("Иванов", "Иван", "abc"),
    ],
)
def test_invalid_birthday(surname: str, name: str, phone: str) -> None:
    with pytest.raises(InvalidInputError):
        Birthday(surname, name, phone, date(2005, 3, 15))


def test_xml_roundtrip(storage: BirthdayList, tmp_path: Path) -> None:
    filename = str(tmp_path / "data.xml")

    storage.save(filename)

    loaded = BirthdayList()
    loaded.load(filename)

    assert loaded.records == storage.records


@pytest.mark.parametrize(
    "content",
    [
        "<wrong></wrong>",
        "<items><item></item></items>",
        "<items>",
    ],
)
def test_invalid_xml(tmp_path: Path, content: str) -> None:
    filename = tmp_path / "invalid.xml"
    filename.write_text(content, encoding="utf-8")

    with pytest.raises(DataFormatError):
        BirthdayList().load(str(filename))


def test_missing_file(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        BirthdayList().load(str(tmp_path / "missing.xml"))


@pytest.mark.parametrize("value", ["abc", ""])
def test_read_month(value: str) -> None:
    with pytest.raises(InvalidMonthError):
        read_month(value)


def test_main(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    caplog: pytest.LogCaptureFixture,
    tmp_path: Path,
) -> None:
    commands = iter(
        [
            "add",
            "Иванов",
            "Иван",
            "79000000001",
            "15.03.2005",
            "select 3",
            "select 13",
            "save data.xml",
            "load data.xml",
            "unknown",
            "exit",
        ]
    )

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("builtins.input", lambda _: next(commands))
    caplog.set_level(logging.INFO)

    main()

    output = capsys.readouterr().out

    assert "Запись добавлена." in output
    assert "Иванов" in output
    assert "Месяц должен быть от 1 до 12" in output
    assert "Неизвестная команда" in output
    assert "Программа завершена." in output
    assert (tmp_path / "data.xml").exists()
    assert "Запись успешно добавлена" in caplog.text
    assert "Данные загружены" in caplog.text
