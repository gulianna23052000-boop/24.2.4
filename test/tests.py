import pytest
from app.calculator import Calculator


class TestCalc:
    """Тесты для калькулятора - версия для pytest 7.4.4"""

    def setup(self):
        """Метод setup для инициализации перед каждым тестом"""
        self.calc = Calculator()
        print("\nИнициализация калькулятора перед тестом")

    def test_adding_success(self):
        """Тест сложения"""
        result = self.calc.adding(1, 1)
        assert result == 2
        print(f"✓ Тест сложения пройден: 1 + 1 = {result}")

    def test_subtraction_success(self):
        """Тест вычитания"""
        result = self.calc.subtraction(5, 3)
        assert result == 2
        print(f"✓ Тест вычитания пройден: 5 - 3 = {result}")

    def test_multiply_success(self):
        """Тест умножения"""
        result = self.calc.multiply(2, 2)
        assert result == 4
        print(f"✓ Тест умножения пройден: 2 * 2 = {result}")

    def test_division_success(self):
        """Тест деления"""
        result = self.calc.division(10, 2)
        assert result == 5
        print(f"✓ Тест деления пройден: 10 / 2 = {result}")

    def test_division_by_zero(self):
        """Тест деления на ноль"""
        with pytest.raises(ZeroDivisionError):
            self.calc.division(10, 0)
        print("✓ Тест деления на ноль пройден: ZeroDivisionError успешно обработан")

    def teardown(self):
        """Метод teardown для завершения после каждого теста"""
        print("Тест завершен\n" + "=" * 50)