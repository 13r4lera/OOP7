#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Вариант 12. Учёт дней рождения с фильтрацией по месяцу.
#
# Разработать консольное приложение для хранения информации
# о днях рождения пользователей.
# Каждая запись должна содержать фамилию, имя, номер телефона
# и дату рождения (день, месяц, год).
# Программа должна обеспечивать сортировку записей по алфавиту,
# добавление новых записей и выборку людей, чьи дни рождения
# приходятся на месяц, введённый пользователем.
# Если таких записей нет - вывести сообщение об их отсутствии.
# Предусмотреть пользовательское исключение при вводе
# недопустимого значения месяца и вести логирование всех действий.
#
# Общие требования к выполнению задач.
#
# 1. Общая структура программы.
# Каждая задача должна быть реализована в виде консольного
# приложения, предназначенного для работы с определённым типом
# данных (например, студентами, рейсами, поездами, маршрутами,
# товарами и т. д.).
# Приложение должно обеспечивать:
# - хранение данных о соответствующих сущностях
#   (объектах предметной области);
# - добавление, сортировку и поиск записей;
# - фильтрацию по заданным критериям;
# - сохранение и загрузку данных из XML-файла;
# - обработку ошибок через пользовательские исключения;
# - ведение журнала работы программы с помощью модуля logging.
#
# 2. Классы данных.
# Программа должна содержать как минимум два класса.
#
# 2.1. Класс для отдельной записи (единицы данных).
# Объекты этого класса должны хранить поля, описывающие сущность.
# Для неизменяемости записей рекомендуется использовать
# @dataclass(frozen=True).
#
# 2.2. Класс для коллекции записей.
# Класс должен содержать список объектов основного класса
# и методы для:
# - добавления новых записей (add());
# - сортировки данных (sort());
# - выборки по определённым критериям (select());
# - вывода данных в табличном виде (__str__());
# - сохранения данных в XML-файл (save());
# - загрузки данных из XML-файла (load()).
#
# 3. Работа с XML-файлами.
# Все данные должны храниться в формате XML.
# Для сериализации и десериализации следует использовать модуль
# xml.etree.ElementTree.
#
# 3.1. Формат XML-файла.
# Корневой элемент items содержит элементы item, каждый из
# которых содержит поля соответствующей записи.
#
# 3.2. Обязательные методы.
# save(filename) - сохраняет текущий список записей в XML-файл
# с декларацией <?xml version="1.0" encoding="utf-8"?>.
# load(filename) - загружает данные из XML-файла, создавая
# объекты нужного класса.
# Если структура файла некорректна, возбуждается
# пользовательское исключение DataFormatError.
#
# 4. Пользовательские классы исключений.
# Для обработки ошибок требуется реализовать отдельные классы
# пользовательских исключений, наследуемые от Exception.
# Использование пользовательских исключений обязательно
# в следующих случаях:
# - некорректный формат ввода;
# - значение выходит за допустимый диапазон;
# - некорректная структура XML-файла;
# - попытка выполнить недопустимую команду.
# Исключения должны обрабатываться в основном цикле программы,
# а сообщения о них выводиться пользователю и записываться
# в лог-файл.
#
# 5. Ведение журнала событий (logging).
# Для регистрации действий программы и ошибок использовать
# стандартный модуль logging.
# Журнал должен сохраняться в отдельный файл, например program.log.
# Обязательно логировать:
# - успешное добавление записей (logging.info);
# - сохранение и загрузку файлов (logging.info);
# - результаты выборки (logging.info);
# - ошибки при работе пользователя (logging.error).
#
# 6. Взаимодействие с пользователем.
# Программа должна работать в интерактивном режиме с помощью
# консольных команд:
# add - добавить новую запись;
# list - вывести весь список;
# select ... - выполнить выборку по критерию;
# save ... - сохранить в XML;
# load ... - загрузить из XML;
# help - вывести справку;
# exit - завершить программу.
# При вводе неизвестной команды должно возбуждаться
# пользовательское исключение UnknownCommandError.
#
# 7. Требования к оформлению кода.
# Код должен соответствовать PEP 8.
# Классы и функции должны иметь осмысленные имена.
# Желательно использовать аннотации типов (str, int и т. д.).
# Весь ввод и вывод должен быть обработан через исключения,
# чтобы программа не завершалась аварийно.
# Сортировка коллекций выполняется с помощью встроенной
# функции sorted() или метода .sort() с ключом lambda.
#
# 8. Пример структуры файлов проекта.
# main.py - основной файл с циклом обработки команд.
# models.py - классы данных.
# exceptions.py - пользовательские исключения.
# storage.py - класс для коллекции и работы с XML.
# program.log - лог-файл.
# data.xml - XML-файл с сохранёнными данными.
#
# 9. Минимальные критерии успешного выполнения.
# Для зачёта работа должна соответствовать всем требованиям:
# - реализованы классы данных и коллекций;
# - присутствует минимум один класс пользовательского исключения;
# - обеспечено корректное сохранение и загрузка данных в XML;
# - реализовано логирование (logging);
# - обеспечено корректное завершение работы при ошибках ввода.

import logging
from datetime import datetime

from tasks.task_2.birthday.module import Birthday
from tasks.task_2.exceptions.module import (
    DataFormatError,
    InvalidInputError,
    InvalidMonthError,
    UnknownCommandError,
)
from tasks.task_2.storage.module import BirthdayList


def print_help() -> None:
    print("Доступные команды:")
    print("add - добавить запись")
    print("list - вывести все записи")
    print("sort - отсортировать записи")
    print("select <месяц> - выбрать дни рождения")
    print("search <фамилия> - найти запись")
    print("save <файл> - сохранить данные")
    print("load <файл> - загрузить данные")
    print("help - вывести справку")
    print("exit - завершить программу")


def read_birthday() -> Birthday:
    surname = input("Фамилия: ")
    name = input("Имя: ")
    phone = input("Телефон: ")
    value = input("Дата рождения (ДД.ММ.ГГГГ): ")

    try:
        birth_date = datetime.strptime(value, "%d.%m.%Y").date()
    except ValueError as error:
        raise InvalidInputError(value, "Некорректная дата рождения") from error

    return Birthday(surname, name, phone, birth_date)


def read_month(value: str) -> int:
    try:
        month = int(value)
    except ValueError as error:
        raise InvalidMonthError(value) from error

    if not 1 <= month <= 12:
        raise InvalidMonthError(month)

    return month


def print_records(records: list[Birthday]) -> None:
    if records:
        print(BirthdayList(records))
    else:
        print("Подходящие записи отсутствуют.")


def main() -> None:
    logging.basicConfig(
        filename="program.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s: %(message)s",
        encoding="utf-8",
    )

    storage = BirthdayList()

    logging.info("Программа запущена")

    print("Учёт дней рождения")
    print_help()

    while True:
        try:
            parts = input("\nВведите команду: ").strip().split(maxsplit=1)

            if not parts:
                raise UnknownCommandError("Пустая команда")

            command = parts[0].lower()
            argument = parts[1] if len(parts) == 2 else ""

            logging.info("Введена команда: %s", command)

            if command == "add":
                storage.add(read_birthday())
                print("Запись добавлена.")
                logging.info("Запись успешно добавлена")

            elif command == "list":
                print(storage)
                logging.info("Выведено записей: %s", len(storage.records))

            elif command == "sort":
                storage.sort()
                print("Записи отсортированы.")
                logging.info("Записи отсортированы")

            elif command == "select":
                month = read_month(argument)
                records = storage.select(month)

                print_records(records)
                logging.info(
                    "Выборка за месяц %s: найдено %s",
                    month,
                    len(records),
                )

            elif command == "search":
                if not argument:
                    raise InvalidInputError(argument, "Укажите фамилию")

                records = storage.search(argument)

                print_records(records)
                logging.info("Результат поиска: %s", len(records))

            elif command == "save":
                filename = argument or "data.xml"

                storage.save(filename)
                print(f"Данные сохранены в {filename}")
                logging.info("Данные сохранены в %s", filename)

            elif command == "load":
                filename = argument or "data.xml"

                storage.load(filename)
                print(f"Данные загружены из {filename}")
                logging.info("Данные загружены из %s", filename)

            elif command == "help":
                print_help()

            elif command == "exit":
                print("Программа завершена.")
                logging.info("Программа завершена")
                break

            else:
                raise UnknownCommandError(f"Неизвестная команда: {command}")

        except (
            InvalidInputError,
            DataFormatError,
            UnknownCommandError,
            OSError,
        ) as error:
            print(f"Ошибка: {error}")
            logging.error("%s", error)

        except (EOFError, KeyboardInterrupt):
            print("\nПрограмма завершена.")
            logging.info("Выполнение прервано пользователем")
            break


if __name__ == "__main__":
    main()
