"""Подготовка окружения pytest и общих фикстур для тестов."""

import importlib  # Нужен для динамического импорта модулей.
import sys  # Нужен для управления путями импорта и кэшем модулей.
import types  # Нужен для создания синтетического модуля-пакета.
from pathlib import Path  # Нужен для работы с путями проекта.
from unittest.mock import MagicMock  # Нужен для создания моков в фикстурах.

import pytest  # Нужен для объявления фикстур.


def _bootstrap_praktikum_package() -> None:
    """Создаёт алиасы модулей, чтобы импорты `praktikum.*` работали в тестах."""
    project_root = Path(__file__).resolve().parents[1]  # Вычисляем корень проекта.
    if str(project_root) not in sys.path:  # Проверяем, добавлен ли корень проекта в sys.path.
        sys.path.insert(0, str(project_root))  # Добавляем корень проекта в начало пути импорта.

    if "praktikum" not in sys.modules:  # Проверяем наличие пакета `praktikum` в кэше модулей.
        pkg = types.ModuleType("praktikum")  # Создаём синтетический модуль `praktikum`.
        pkg.__path__ = []  # Помечаем модуль как пакет.
        sys.modules["praktikum"] = pkg  # Регистрируем пакет в sys.modules.

    sys.modules.setdefault("praktikum.bun", importlib.import_module("bun"))  # Создаём алиас для модуля bun.
    sys.modules.setdefault("praktikum.ingredient", importlib.import_module("ingredient"))  # Создаём алиас для ingredient.


_bootstrap_praktikum_package()  # Запускаем bootstrap до старта сбора тестов.


@pytest.fixture
def ingredient_mock_factory():
    """Фикстура-фабрика для создания моков ингредиента с нужными параметрами."""

    def _make(price: float, ingredient_type: str = "FILLING", name: str = "item") -> MagicMock:
        """Создаёт мок ингредиента с заданной ценой, типом и названием."""
        ingredient = MagicMock()  # Создаём мок-объект ингредиента.
        ingredient.get_price.return_value = price  # Настраиваем возвращаемую цену.
        ingredient.get_type.return_value = ingredient_type  # Настраиваем возвращаемый тип.
        ingredient.get_name.return_value = name  # Настраиваем возвращаемое имя.
        return ingredient  # Возвращаем настроенный мок.

    return _make  # Возвращаем внутреннюю функцию-фабрику в тест.


@pytest.fixture
def prepared_receipt_lines(ingredient_mock_factory):
    """Фикстура, которая собирает тестовый бургер и возвращает строки его чека."""
    from burger import Burger  # Импортируем Burger после подготовки алиасов пакета.

    burger = Burger()  # Создаём новый объект бургера.
    bun = MagicMock()  # Создаём мок булки.
    bun.get_name.return_value = "Brioche"  # Настраиваем имя булки.
    bun.get_price.return_value = 50  # Настраиваем цену булки.
    burger.set_buns(bun)  # Устанавливаем булку в бургер.
    sauce = ingredient_mock_factory(price=10, ingredient_type="SAUCE", name="BBQ")  # Создаём мок соуса.
    filling = ingredient_mock_factory(price=15, ingredient_type="FILLING", name="Cutlet")  # Создаём мок начинки.
    burger.add_ingredient(sauce)  # Добавляем соус в бургер.
    burger.add_ingredient(filling)  # Добавляем начинку в бургер.
    receipt_lines = burger.get_receipt().split("\n")  # Формируем чек и разбиваем на строки.
    return receipt_lines  # Возвращаем строки чека для атомарных проверок.
