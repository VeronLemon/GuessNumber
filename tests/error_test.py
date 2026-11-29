import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.withdraw()

messagebox.showerror("Ошибка", "Произошла ошибка!")

root.destroy()