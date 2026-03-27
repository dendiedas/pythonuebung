import unittest
from bank_account import BankAccount


class TestBankAccount(unittest.TestCase):

    def setUp(self):
        """Wird vor jedem Test ausgeführt"""
        self.konto = BankAccount("Max", 100.0)

    def test_deposit(self):
        """Testet Einzahlung"""
        self.konto.deposit(50)
        self.assertEqual(self.konto.get_balance(), 150.0)

    def test_deposit_invalid(self):
        """Testet ungültige Einzahlung"""
        with self.assertRaises(ValueError):
            self.konto.deposit(0)

    def test_withdraw(self):
        """Testet Abhebung"""
        self.konto.withdraw(40)
        self.assertEqual(self.konto.get_balance(), 60.0)

    def test_withdraw_too_much(self):
        """Testet Abhebung mit zu wenig Guthaben"""
        with self.assertRaises(ValueError):
            self.konto.withdraw(200)

    def test_transaction_history(self):
        """Testet Transaktionsverlauf"""
        self.konto.deposit(20)
        self.konto.withdraw(10)

        history = self.konto.get_transaction_history()

        self.assertEqual(len(history), 2)
        self.assertIn("Einzahlung", history[0])
        self.assertIn("Abhebung", history[1])


if __name__ == "__main__":
    unittest.main()