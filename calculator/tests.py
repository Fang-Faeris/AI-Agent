import unittest

from pkg.calculator import Calculator


class TestCalculator(unittest.TestCase):
    """Tests for the Calculator expression evaluator."""

    def setUp(self) -> None:
        """Create a fresh calculator for each test."""
        self.calculator = Calculator()

    def test_addition(self) -> None:
        """Verify that addition returns the expected result."""
        result = self.calculator.evaluate("3 + 5")
        self.assertEqual(result, 8)

    def test_subtraction(self) -> None:
        """Verify that subtraction returns the expected result."""
        result = self.calculator.evaluate("10 - 4")
        self.assertEqual(result, 6)

    def test_multiplication(self) -> None:
        """Verify that multiplication returns the expected result."""
        result = self.calculator.evaluate("3 * 4")
        self.assertEqual(result, 12)

    def test_division(self) -> None:
        """Verify that division returns the expected result."""
        result = self.calculator.evaluate("10 / 2")
        self.assertEqual(result, 5)

    def test_nested_expression(self) -> None:
        """Verify that multiplication takes precedence over addition."""
        result = self.calculator.evaluate("3 * 4 + 5")
        self.assertEqual(result, 17)

    def test_complex_expression(self) -> None:
        """Verify that a mixed expression evaluates with correct precedence."""
        result = self.calculator.evaluate("2 * 3 - 8 / 2 + 5")
        self.assertEqual(result, 7)

    def test_empty_expression(self) -> None:
        """Verify that an empty expression returns None."""
        result = self.calculator.evaluate("")
        self.assertIsNone(result)

    def test_invalid_operator(self) -> None:
        """Verify that an unsupported token raises ValueError."""
        with self.assertRaises(ValueError):
            self.calculator.evaluate("$ 3 5")

    def test_not_enough_operands(self) -> None:
        """Verify that an operator without enough operands raises ValueError."""
        with self.assertRaises(ValueError):
            self.calculator.evaluate("+ 3")


if __name__ == "__main__":
    unittest.main()
