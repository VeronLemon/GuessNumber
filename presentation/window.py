import tkinter as tk
from tkinter import messagebox

from application.game_service import GameService

class GameWindow:
    def __init__(self, root):
        self.root = root
        self.service = GameService()
        self.game_over = False

        self.root.title("Игра «Угадай число»")
        self.root.geometry("600x450")
        self.root.resizable(True, True)

        self.create_menu()
        self.create_widgets()

    def create_menu(self):
        menu_bar = tk.Menu(self.root)

        game_menu = tk.Menu(menu_bar, tearoff=0)
        game_menu.add_command(
            label="Новая игра",
            command=self.new_game
        )
        game_menu.add_separator()
        game_menu.add_command(
            label="Выход",
            command=self.exit_game
        )

        settings_menu = tk.Menu(menu_bar, tearoff=0)
        settings_menu.add_command(
            label="Размер окна",
            command=self.open_settings
        )

        menu_bar.add_cascade(label="Игра", menu=game_menu)
        menu_bar.add_cascade(label="Настройки", menu=settings_menu)

        self.root.config(menu=menu_bar)

    def create_widgets(self):
        self.title_label = tk.Label(
            self.root,
            text="Игра «Угадай число»",
            font=("Calibri", 22, "bold")
        )
        self.title_label.pack(pady=20)

        self.info_label = tk.Label(
            self.root,
            text="Я загадал число от 1 до 100. Попробуй угадать!",
            font=("Calibri", 12)
        )
        self.info_label.pack(pady=10)

        self.entry = tk.Entry(
            self.root,
            font=("Calibri", 16),
            justify="center"
        )
        self.entry.pack(pady=10)

        self.entry.bind("<Return>", lambda event: self.check_number())

        self.check_button = tk.Button(
            self.root,
            text="Проверить",
            font=("Calibri", 12),
            command=self.check_number
        )
        self.check_button.pack(pady=10)

        self.result_label = tk.Label(
            self.root,
            text="",
            font=("Calibri", 14, "bold")
        )
        self.result_label.pack(pady=15)

        self.attempts_label = tk.Label(
            self.root,
            text="Попыток использовано: 0",
            font=("Calibri", 11)
        )
        self.attempts_label.pack(pady=5)

        self.remaining_label = tk.Label(
            self.root,
            text="Осталось попыток: 10",
            font=("Calibri", 11)
        )
        self.remaining_label.pack(pady=5)

        self.new_game_button = tk.Button(
            self.root,
            text="Новая игра",
            font=("Calibri", 12),
            command=self.new_game
        )
        self.new_game_button.pack(pady=15)

    def check_number(self):
        if self.game_over:
            return

        try:
            number = int(self.entry.get())

            result = self.service.check_number(number)

            self.result_label.config(text=result)

            self.attempts_label.config(
                text=f"Попыток использовано: {self.service.get_attempts()}"
            )

            remaining = self.service.get_remaining_attempts()

            self.remaining_label.config(
                text=f"Осталось попыток: {remaining}"
            )

            self.entry.delete(0, tk.END)

            if result == "Поздравляем! Вы угадали число!":
                self.game_over = True
                self.check_button.config(state="disabled")

            elif remaining == 0:
                self.game_over = True
                self.result_label.config(
                    text="Попытки закончились! Начните новую игру."
                )
                self.check_button.config(state="disabled")

        except ValueError as error:
            messagebox.showwarning("Ошибка ввода", str(error))

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Произошла ошибка: {error}"
            )

    def new_game(self):
        self.service.new_game()
        self.game_over = False

        self.entry.delete(0, tk.END)
        self.result_label.config(text="")
        self.attempts_label.config(text="Попыток использовано: 0")
        self.remaining_label.config(text="Осталось попыток: 10")

        self.check_button.config(state="normal")

    def open_settings(self):
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Настройки")
        settings_window.geometry("300x200")
        settings_window.resizable(False, False)

        tk.Label(
            settings_window,
            text="Выберите размер окна:",
            font=("Calibri", 12)
        ).pack(pady=15)

        size = tk.StringVar(value=self.root.geometry().split("+")[0])

        sizes = ["600x450", "800x600", "1000x700"]

        for window_size in sizes:
            tk.Radiobutton(
                settings_window,
                text=window_size,
                variable=size,
                value=window_size,
                font=("Calibri", 11)
            ).pack()

        def apply_settings():
            self.root.geometry(size.get())
            settings_window.destroy()

        tk.Button(
            settings_window,
            text="Применить",
            command=apply_settings
        ).pack(pady=10)

    def exit_game(self):
        if messagebox.askyesno("Выход", "Вы действительно хотите выйти?"):
            self.root.destroy()