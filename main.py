import tkinter

from task1 import Task1Window
from task2 import Task2Window

while True:
    print("\nМеню: 1 - Func4, 2 - графік функції, 0 - вихід")
    choice = input("Ваш вибір: ")
    if choice == "1":
        application = tkinter.Tk()
        application.title("lab5_1-322-v02-Boiarskyi-Serhii")
        application.geometry("640x240")
        window = Task1Window(application)
        application.mainloop()
    elif choice == "2":
        application = tkinter.Tk()
        application.title("lab5_2-322-v02-Boiarskyi-Serhii")
        application.geometry("980x480")
        window = Task2Window(application)
        application.mainloop()
    elif choice == "0":
        print("До побачення!")
        break
    else:
        print("Невірний номер завдання!")
