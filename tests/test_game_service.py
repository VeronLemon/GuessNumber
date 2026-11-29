import unittest

from application.game_service import GameService

class TestGameService(unittest.TestCase):

    def setUp(self):
        self.service = GameService()
        self.service.game.secret_number = 50

    def test_correct_guess(self):
        result = self.service.check_number(50)

        self.assertEqual(result, "Поздравляем! Вы угадали число!")

    def test_number_is_higher(self):
        result = self.service.check_number(30)

        self.assertEqual(result, "Загаданное число больше!")

    def test_number_is_lower(self):
        result = self.service.check_number(70)

        self.assertEqual(result, "Загаданное число меньше!")

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            self.service.check_number("abc")

    def test_number_out_of_range(self):
        with self.assertRaises(ValueError):
            self.service.check_number(150)

    def test_negative_number(self):
        with self.assertRaises(ValueError):
            self.service.check_number(-5)

    def test_attempts_count(self):
        self.service.check_number(30)

        self.assertEqual(self.service.get_attempts(), 1)

    def test_remaining_attempts(self):
        self.service.check_number(30)

        self.assertEqual(self.service.get_remaining_attempts(), 9)

    def test_attempts_limit(self):
        for i in range(10):
            self.service.check_number(30)

        with self.assertRaises(ValueError):
            self.service.check_number(30)

    def test_new_game(self):
        self.service.check_number(30)
        self.service.new_game()

        self.assertEqual(self.service.get_attempts(), 0)
        self.assertEqual(self.service.get_remaining_attempts(), 10)

if __name__ == "__main__":
    unittest.main()