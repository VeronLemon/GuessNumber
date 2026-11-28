from domain.game import Game

class GameService:
    def __init__(self):
        self.game = Game()
        self.max_attempts = 10

    def check_number(self, number):
        if self.game.attempts >= self.max_attempts:
            raise ValueError("Попытки закончились. Начните новую игру.")

        result = self.game.check_guess(number)

        if result == "correct":
            return "Поздравляем! Вы угадали число!"

        elif result == "higher":
            return "Загаданное число больше!"

        else:
            return "Загаданное число меньше!"

    def get_attempts(self):
        return self.game.attempts

    def get_remaining_attempts(self):
        return self.max_attempts - self.game.attempts

    def new_game(self):
        self.game.new_game()