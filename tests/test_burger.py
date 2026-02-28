"""Набор юнит-тестов для класса Burger."""

from unittest.mock import MagicMock  # Инструмент для создания мок-объектов.

import pytest 

from burger import Burger  # Класс, который тестируем.


class TestBurger:
    """Тесты поведения класса Burger с использованием pytest-фикстур."""

    def test_burger_init_defaults(self):
        """Проверяет значения по умолчанию после создания бургера."""
        burger = Burger()  # Создаём новый объект бургера.
        assert burger.bun is None  # Булка по умолчанию не установлена.
        assert burger.ingredients == []  # Список ингредиентов по умолчанию пуст.

    def test_set_buns_sets_bun(self):
        """Проверяет, что булка сохраняется в поле burger.bun."""
        burger = Burger()  # Создаём новый объект бургера.
        bun = MagicMock()  # Создаём мок булки.
        burger.set_buns(bun)  # Устанавливаем булку в бургер.
        assert burger.bun is bun  # Проверяем, что сохранён тот же объект булки.

    def test_add_ingredient_appends_to_list(self, ingredient_mock_factory):
        """Проверяет добавление ингредиента в конец списка."""
        burger = Burger()  # Создаём новый объект бургера.
        ingredient = ingredient_mock_factory(price=10)  # Получаем мок ингредиента.
        burger.add_ingredient(ingredient)  # Добавляем ингредиент в бургер.
        assert burger.ingredients == [ingredient]  # Проверяем список ингредиентов.

    @pytest.mark.parametrize(
        "index,expected_names",  # Передаём индекс удаления и ожидаемые имена после удаления.
        [
            (0, ["B", "C"]),
            (1, ["A", "C"]),
            (2, ["A", "B"]),
        ],
    )
    def test_remove_ingredient_by_index(self, index, expected_names, ingredient_mock_factory):
        """Проверяет удаление ингредиента по индексу на доменных объектах."""
        burger = Burger()  # Создаём новый объект бургера.
        burger.ingredients = [  # Формируем начальный состав бургера.
            ingredient_mock_factory(price=10, name="A"),
            ingredient_mock_factory(price=20, name="B"),
            ingredient_mock_factory(price=30, name="C"),
        ]
        burger.remove_ingredient(index)  # Удаляем ингредиент по индексу.
        actual_names = [ingredient.get_name() for ingredient in burger.ingredients]  # Получаем имена в новом порядке.
        assert actual_names == expected_names  # Сравниваем с ожидаемым результатом.

    @pytest.mark.parametrize(
        "invalid_index",  # Передаём невалидные индексы удаления.
        [
            3,
            -4,
        ],
    )
    def test_remove_ingredient_raises_index_error_for_invalid_index(self, invalid_index, ingredient_mock_factory):
        """Проверяет ошибку IndexError при удалении по невалидному индексу."""
        burger = Burger()  # Создаём новый объект бургера.
        burger.add_ingredient(ingredient_mock_factory(price=10, name="A"))  # Добавляем один ингредиент для сценария.
        raised_exception = None  # Готовим переменную для перехваченного исключения.
        try:  # Выполняем операцию удаления по невалидному индексу.
            burger.remove_ingredient(invalid_index)
        except Exception as error:  # Перехватываем исключение для явной проверки через assert.
            raised_exception = error
        assert isinstance(raised_exception, IndexError)  # Проверяем, что поднят именно IndexError.

    @pytest.mark.parametrize(
        "index,new_index,expected_names",  # Передаём исходный/новый индекс и ожидаемый порядок.
        [
            (0, 2, ["B", "C", "A"]),
            (2, 0, ["C", "A", "B"]),
            (1, 1, ["A", "B", "C"]),
        ],
    )
    def test_move_ingredient_changes_order(self, index, new_index, expected_names, ingredient_mock_factory):
        """Проверяет перемещение ингредиента и итоговый порядок."""
        burger = Burger()  # Создаём новый объект бургера.
        burger.ingredients = [  # Формируем начальный состав бургера.
            ingredient_mock_factory(price=10, name="A"),
            ingredient_mock_factory(price=20, name="B"),
            ingredient_mock_factory(price=30, name="C"),
        ]
        burger.move_ingredient(index, new_index)  # Перемещаем ингредиент на новую позицию.
        actual_names = [ingredient.get_name() for ingredient in burger.ingredients]  # Читаем итоговый порядок имён.
        assert actual_names == expected_names  # Проверяем корректность порядка.

    @pytest.mark.parametrize(
        "invalid_source_index",  # Передаём невалидные исходные индексы перемещения.
        [
            3,
            -4,
        ],
    )
    def test_move_ingredient_raises_index_error_for_invalid_source_index(
        self,
        invalid_source_index,
        ingredient_mock_factory,
    ):
        """Проверяет ошибку IndexError при перемещении по невалидному исходному индексу."""
        burger = Burger()  # Создаём новый объект бургера.
        burger.add_ingredient(ingredient_mock_factory(price=10, name="A"))  # Добавляем один ингредиент для сценария.
        raised_exception = None  # Готовим переменную для перехваченного исключения.
        try:  # Выполняем перемещение по невалидному исходному индексу.
            burger.move_ingredient(invalid_source_index, 0)
        except Exception as error:  # Перехватываем исключение для явной проверки через assert.
            raised_exception = error
        assert isinstance(raised_exception, IndexError)  # Проверяем, что поднят именно IndexError.

    @pytest.mark.parametrize(
        "bun_price,ingredient_prices,expected_total",  # Передаём цену булки, цены ингредиентов и ожидаемый итог.
        [
            (100, [], 200),
            (125.5, [10], 261.0),
            (50, [5, 6, 7], 118),
        ],
    )
    def test_get_price_returns_expected_total(
        self,
        bun_price,
        ingredient_prices,
        expected_total,
        ingredient_mock_factory,
    ):
        """Проверяет только итоговую стоимость бургера."""
        burger = Burger()  # Создаём новый объект бургера.
        bun = MagicMock()  # Создаём мок булки.
        bun.get_price.return_value = bun_price  # Настраиваем цену булки.
        burger.set_buns(bun)  # Устанавливаем булку в бургер.
        ingredients = [ingredient_mock_factory(price=value) for value in ingredient_prices]  # Готовим ингредиенты.
        for ingredient in ingredients:  # Добавляем все ингредиенты.
            burger.add_ingredient(ingredient)
        result = burger.get_price()  # Рассчитываем стоимость бургера.
        assert result == pytest.approx(expected_total)  # Проверяем итог расчёта.

    def test_get_price_calls_price_methods_once(self, ingredient_mock_factory):
        """Проверяет только взаимодействие с методами получения цены."""
        burger = Burger()  # Создаём новый объект бургера.
        bun = MagicMock()  # Создаём мок булки.
        bun.get_price.return_value = 100  # Настраиваем цену булки.
        burger.set_buns(bun)  # Устанавливаем булку.
        first = ingredient_mock_factory(price=10, name="S1")  # Создаём первый мок ингредиента.
        second = ingredient_mock_factory(price=20, name="S2")  # Создаём второй мок ингредиента.
        burger.add_ingredient(first)  # Добавляем первый ингредиент.
        burger.add_ingredient(second)  # Добавляем второй ингредиент.
        burger.get_price()  # Запускаем расчёт цены.
        assert bun.get_price.call_count == 1  # Цена булки должна запрашиваться один раз.
        assert first.get_price.call_count == 1  # Цена первого ингредиента должна запрашиваться один раз.
        assert second.get_price.call_count == 1  # Цена второго ингредиента должна запрашиваться один раз.

    def test_get_price_raises_attribute_error_without_bun(self):
        """Проверяет ошибку AttributeError при расчёте цены без установленной булки."""
        burger = Burger()  # Создаём объект бургера без булки.
        raised_exception = None  # Готовим переменную для перехваченного исключения.
        try:  # Выполняем расчёт цены без установленной булки.
            burger.get_price()
        except Exception as error:  # Перехватываем исключение для явной проверки через assert.
            raised_exception = error
        assert isinstance(raised_exception, AttributeError)  # Проверяем, что поднят именно AttributeError.

    def test_get_receipt_contains_bun_borders(self, prepared_receipt_lines):
        """Проверяет наличие верхней и нижней строк булки в чеке."""
        lines = prepared_receipt_lines  # Получаем подготовленные строки чека из фикстуры.
        assert lines[0] == "(==== Brioche ====)"  # Проверяем верхнюю строку булки.
        assert lines[3] == "(==== Brioche ====)"  # Проверяем нижнюю строку булки.

    def test_get_receipt_uses_lowercase_ingredient_types(self, prepared_receipt_lines):
        """Проверяет, что типы ингредиентов в чеке записываются в нижнем регистре."""
        lines = prepared_receipt_lines  # Получаем подготовленные строки чека из фикстуры.
        assert lines[1].startswith("= sauce ")  # Проверяем регистр типа первого ингредиента.
        assert lines[2].startswith("= filling ")  # Проверяем регистр типа второго ингредиента.

    def test_get_receipt_keeps_ingredient_order(self, prepared_receipt_lines):
        """Проверяет, что порядок ингредиентов в чеке совпадает с порядком добавления."""
        lines = prepared_receipt_lines  # Получаем подготовленные строки чека из фикстуры.
        assert lines[1:3] == ["= sauce BBQ =", "= filling Cutlet ="]  # Проверяем порядок строк ингредиентов.

    def test_get_receipt_has_blank_line_before_price(self, prepared_receipt_lines):
        """Проверяет наличие пустой строки перед строкой итоговой цены."""
        lines = prepared_receipt_lines  # Получаем подготовленные строки чека из фикстуры.
        assert lines[4] == ""  # Проверяем пустую строку перед ценой.

    def test_get_receipt_contains_correct_price_line(self, prepared_receipt_lines):
        """Проверяет корректность строки итоговой цены в чеке."""
        lines = prepared_receipt_lines  # Получаем подготовленные строки чека из фикстуры.
        assert lines[5] == "Price: 125"  # Проверяем точную строку с ценой.

    def test_get_receipt_raises_attribute_error_without_bun(self):
        """Проверяет ошибку AttributeError при формировании чека без булки."""
        burger = Burger()  # Создаём объект бургера без булки.
        raised_exception = None  # Готовим переменную для перехваченного исключения.
        try:  # Выполняем формирование чека без установленной булки.
            burger.get_receipt()
        except Exception as error:  # Перехватываем исключение для явной проверки через assert.
            raised_exception = error
        assert isinstance(raised_exception, AttributeError)  # Проверяем, что поднят именно AttributeError.
