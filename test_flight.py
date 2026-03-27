import unittest
from unittest.mock import MagicMock
from flight import Flight, BookingSystem


class TestFlight(unittest.TestCase):

    def setUp(self):
        """Setup für jeden Test"""
        self.flight = Flight("AB123", 2)

    def test_book_seat(self):
        """Testet Sitzbuchung"""
        seat = self.flight.book_seat("Max")

        self.assertEqual(seat, 1)
        self.assertEqual(self.flight.get_available_seats(), 1)

    def test_no_seats_available(self):
        """Testet Überbuchung"""
        self.flight.book_seat("A")
        self.flight.book_seat("B")

        with self.assertRaises(ValueError):
            self.flight.book_seat("C")


class TestBookingSystem(unittest.TestCase):

    def setUp(self):
        """Mock Payment + System"""
        self.mockPayment = MagicMock()

        self.system = BookingSystem(self.mockPayment)

        self.flight = Flight("AB123", 5)
        self.system.add_flight(self.flight)

    def test_successful_booking(self):
        """Test erfolgreiche Buchung"""
        self.mockPayment.process_payment.return_value = True

        seat = self.system.book_ticket(
            "AB123", "Max", "411111", 100
        )

        self.assertEqual(seat, 1)
        self.assertEqual(len(self.system.transactions), 1)

    def test_payment_failed(self):
        """Test fehlgeschlagene Zahlung"""
        self.mockPayment.process_payment.return_value = False

        with self.assertRaises(ValueError):
            self.system.book_ticket(
                "AB123", "Max", "411111", 100
            )

    def test_flight_not_found(self):
        """Test falsche Flugnummer"""
        self.mockPayment.process_payment.return_value = True

        with self.assertRaises(ValueError):
            self.system.book_ticket(
                "XX999", "Max", "411111", 100
            )


if __name__ == "__main__":
    unittest.main()