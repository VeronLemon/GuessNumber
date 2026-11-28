import random

class Game:
    def __init__(self, min_number=1, max_number=100):
        self.min_number = min_number
        self.max_number = max_number
        self.secret_number = random.randint(min_number, max_number)
        self.attempts = 0

    def check_guess(self, guess):
        if not isinstance(guess, int) or isinstance(guess, bool):
            raise ValueError("Введите целое число")

        if guess < self.min_number or guess > self.max_number:
            raise ValueError(
                f"Число должно быть от {self.min_number} до {self.max_number}"
            )

        self.attempts += 1

        if guess < self.secret_number:
            return "higher"

        elif guess > self.secret_number:
            return "lower"

        else:
            return "correct"

    def new_game(self):
        self.secret_number = random.randint(
            self.min_number, self.max_number
        )
        self.attempts = 0