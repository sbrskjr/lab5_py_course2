"""Скрипт з меню для запуску вікон практичної роботи №5."""
import tkinter

from task1 import Task1Window
from task2 import Task2Window

# Для кожного пункту меню: клас вікна, заголовок і початковий розмір
TASKS = {
    "1": (Task1Window, "lab5_1-322-v02-Boiarskyi-Serhii", "640x240"),
    "2": (Task2Window, "lab5_2-322-v02-Boiarskyi-Serhii", "980x480"),
}

MENU = "\nМеню: 1 - Func4, 2 - графік функції, 0 - вихід"


def run_task(window_class, title, size):
    """Створює вікно завдання і чекає, доки користувач його закриє."""
    application = tkinter.Tk()
    application.title(title)
    application.geometry(size)
    window_class(application)
    application.mainloop()


if __name__ == "__main__":
    choice = ""
    while choice != "0":
        print(MENU)
        choice = input("Ваш вибір: ").strip()
        if choice in TASKS:
            run_task(*TASKS[choice])
        elif choice != "0":
            print("Невірний номер завдання!")
    print("До побачення!")
