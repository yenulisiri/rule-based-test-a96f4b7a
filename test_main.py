import unittest
from unittest.mock import patch, MagicMock
from calculator import Calculator
from calculator_ui import CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5, -3)
        self.assertEqual(result, -8)
        self.assertEqual(self.calculator.getResult(), -8)

    def test_add_mixed_numbers(self):
        result = self.calculator.add(5, -3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(5, 3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5, -3)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.getResult(), -2)

    def test_subtract_mixed_numbers(self):
        result = self.calculator.subtract(5, -3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(5, 3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-5, -3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_mixed_numbers(self):
        result = self.calculator.multiply(5, -3)
        self.assertEqual(result, -15)
        self.assertEqual(self.calculator.getResult(), -15)

    def test_multiply_by_zero(self):
        result = self.calculator.multiply(5, 0)
        self.assertEqual(result, 0)
        self.assertEqual(self.calculator.getResult(), 0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(15, 3)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-15, -3)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_mixed_numbers(self):
        result = self.calculator.divide(15, -3)
        self.assertEqual(result, -5)
        self.assertEqual(self.calculator.getResult(), -5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_getResult(self):
        self.calculator.result = 10.5
        self.assertEqual(self.calculator.getResult(), 10.5)

    def test_clear(self):
        self.calculator.result = 10.5
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_clear_functionality(self, mock_print, mock_input):
        self.calculator.add(5, 3)
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 0.0)
        mock_print.assert_called_with("Calculator cleared!")

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_addition_functionality(self, mock_print, mock_input):
        self.ui.start()
        expected_calls = [unittest.mock.call(f"{5.0} + {3.0} = {8.0}")]
        self.assertTrue(any(call in mock_print.mock_calls for call in expected_calls))

    @patch('builtins.input', side_effect=['2', '5', '3', '6'])
    @patch('builtins.print')
    def test_subtraction_functionality(self, mock_print, mock_input):
        self.ui.start()
        expected_calls = [unittest.mock.call(f"{5.0} - {3.0} = {2.0}")]
        self.assertTrue(any(call in mock_print.mock_calls for call in expected_calls))

    @patch('builtins.input', side_effect=['3', '5', '3', '6'])
    @patch('builtins.print')
    def test_multiplication_functionality(self, mock_print, mock_input):
        self.ui.start()
        expected_calls = [unittest.mock.call(f"{5.0} * {3.0} = {15.0}")]
        self.assertTrue(any(call in mock_print.mock_calls for call in expected_calls))

    @patch('builtins.input', side_effect=['4', '6', '3', '6'])
    @patch('builtins.print')
    def test_division_functionality(self, mock_print, mock_input):
        self.ui.start()
        expected_calls = [unittest.mock.call(f"{6.0} / {3.0} = {2.0}")]
        self.assertTrue(any(call in mock_print.mock_calls for call in expected_calls))

    @patch('builtins.input', side_effect=['4', '5', '0', '6'])
    @patch('builtins.print')
    def test_division_by_zero_handled(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Error: Cannot divide by zero")

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_invalid_choice_handled(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Invalid choice! Please enter 1-6.")

    @patch('builtins.input', side_effect=['1', 'abc', '5', '3', '6'])
    @patch('builtins.print')
    def test_invalid_number_input_handled(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Please enter a valid number!")

    @patch('builtins.input', side_effect=[KeyboardInterrupt])
    @patch('builtins.print')
    def test_keyboard_interrupt_handled(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("\nGoodbye!")

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_current_result_displayed(self, mock_print, mock_input):
        self.ui.start()
        expected_calls = [unittest.mock.call(f"Current result: {self.calculator.getResult()}")]
        self.assertTrue(any(call in mock_print.mock_calls for call in expected_calls))

if __name__ == '__main__':
    unittest.main()