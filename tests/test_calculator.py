import unittest
from decimal import Decimal
from src.calculator import calculate_payment, calculate_processing_fee


class PaymentTests(unittest.TestCase):
    def test_base_amount(self):
        self.assertEqual(calculate_payment(100)['total'], Decimal('100.00'))

    def test_discount(self):
        self.assertEqual(calculate_payment(100, discount_percent=10)['total'], Decimal('90.00'))

    def test_tax(self):
        self.assertEqual(calculate_payment(100, tax_percent=7.5)['total'], Decimal('107.50'))

    def test_combined_payment(self):
        result = calculate_payment(100, discount_percent=10, tax_percent=5, fee=2)
        self.assertEqual(result['total'], Decimal('96.50'))

    def test_rounding(self):
        self.assertEqual(calculate_payment('1.05', tax_percent=10)['tax'], Decimal('0.11'))

    def test_negative_amount(self):
        with self.assertRaises(ValueError):
            calculate_payment(-1)

    def test_invalid_discount(self):
        with self.assertRaises(ValueError):
            calculate_payment(100, discount_percent=101)

    def test_invalid_tax(self):
        with self.assertRaises(ValueError):
            calculate_payment(100, tax_percent=-1)


class ProcessingFeeTests(unittest.TestCase):

    def test_default_processing_fee(self):
        self.assertEqual(
            calculate_processing_fee(100),
            Decimal("3.20")
        )

    def test_custom_processing_fee(self):
        self.assertEqual(
            calculate_processing_fee(200, 2, 0.50),
            Decimal("4.50")
        )

    def test_negative_amount(self):
        with self.assertRaises(ValueError):
            calculate_processing_fee(-100)

    def test_invalid_rate(self):
        with self.assertRaises(ValueError):
            calculate_processing_fee(100, 101)



if __name__ == '__main__':
    unittest.main()
