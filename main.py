import tkinter as tk
from tkinter import messagebox

from presentation.window import GameWindow

def main():
    try:
        root = tk.Tk()
        GameWindow(root)
        root.mainloop()

    except Exception as error:
        messagebox.showerror(
            "Ошибка запуска",
            f"Не удалось запустить приложение:\n{error}"
        )

if __name__ == "__main__":
    main()