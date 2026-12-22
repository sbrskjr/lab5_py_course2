"""Вікно для завдання 2: файл з даними і графік функції (варіант 2)."""
import math
import tkinter
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


class Task2Window(tkinter.Frame):
    """Розрахунок кута тангажа літака, робота з файлом і побудова графіка."""

    SEPARATOR = ";"  # роздільник у файлі для парних варіантів
    FILE_TYPES = (("Текстові файли", "*.txt"), ("Усі файли", "*.*"))

    def __init__(self, parent):
        """Створює змінні з початковими значеннями і віджети вікна."""
        super().__init__(parent)
        self.parent = parent
        self.pack(fill=tkinter.BOTH, expand=True, padx=10, pady=10)

        # Дані, зчитані з файлу
        self.text = ""
        self.x = []
        self.y = []

        # Параметри з таблиці варіантів, користувач може їх змінити
        self.u_var = tkinter.StringVar(self, "0.1")
        self.t_var = tkinter.StringVar(self, "0.1")
        self.k_var = tkinter.StringVar(self, "3")
        self.xi_var = tkinter.StringVar(self, "0.2")
        self.n_var = tkinter.StringVar(self, "200")
        self.info_var = tkinter.StringVar(self, "Файл ще не відкрито")

        fields = (
            ("Вхідний сигнал U:", self.u_var),
            ("Стала часу T, с:", self.t_var),
            ("Коефіцієнт підсилення K:", self.k_var),
            ("Коефіцієнт загасання ξ:", self.xi_var),
            ("Кількість точок N:", self.n_var),
        )
        for row, (caption, variable) in enumerate(fields):
            tkinter.Label(self, text=caption, anchor=tkinter.W).grid(
                row=row, column=0, sticky=tkinter.NSEW, padx=4, pady=2)
            tkinter.Entry(self, textvariable=variable, width=10).grid(
                row=row, column=1, sticky=tkinter.NSEW, padx=4, pady=2)

        buttons = (
            ("Створити файл", self.create_file),
            ("Відкрити файл", self.open_file),
            ("Показати вміст", self.show_content),
            ("Побудувати графік", self.show_plot),
        )
        for row, (caption, command) in enumerate(buttons, start=len(fields)):
            tkinter.Button(self, text=caption, command=command).grid(
                row=row, column=0, columnspan=2, sticky=tkinter.NSEW,
                padx=4, pady=2)

        # Тут показуємо мінімальні та максимальні значення
        rows = len(fields) + len(buttons) + 1
        tkinter.Label(self, textvariable=self.info_var, justify=tkinter.LEFT,
                      relief=tkinter.SUNKEN, height=5).grid(
            row=rows - 1, column=0, columnspan=2, sticky=tkinter.NSEW,
            padx=4, pady=2)

        # Полотно для графіка займає праву частину вікна
        self.figure = Figure(figsize=(3, 3), layout="constrained")
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.get_tk_widget().grid(row=0, column=2, rowspan=rows,
                                         sticky=tkinter.NSEW, padx=4, pady=2)

        # Під час зміни розмірів вікна графік росте швидше за інші елементи
        for row in range(rows):
            self.grid_rowconfigure(row, weight=1)
        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_columnconfigure(2, weight=5)

    def calculate(self):
        """Обчислює N точок функції за рекурентним виразом.
        Повертає списки значень часу і кута тангажа.
        Якщо параметри некоректні, виникає виняток ValueError.
        """
        # Дробову частину можна відділяти і крапкою, і комою
        u, t, k_gain, xi = (
            float(variable.get().replace(",", "."))
            for variable in (self.u_var, self.t_var, self.k_var, self.xi_var))
        n = int(self.n_var.get())
        if t <= 0 or xi < 0 or not 20 <= n <= 1000:
            raise ValueError

        t0 = 2 * t / n  # крок за часом
        ratio = t0 / t
        x = [k * t0 for k in range(n)]
        y = [0.0, 0.0]  # початкові умови y[0] = y[1] = 0
        for k in range(n - 2):
            y.append((2 - 2 * xi * ratio) * y[k + 1]
                     + (2 * xi * ratio - 1 - ratio ** 2) * y[k]
                     + k_gain * ratio ** 2 * u)

        # Завеликі параметри дають нескінченність замість числа
        if not all(map(math.isfinite, x + y)):
            raise ValueError
        return x, y

    def create_file(self):
        """Обчислює значення функції та записує їх у текстовий файл."""
        try:
            x, y = self.calculate()
        except ValueError:
            messagebox.showerror(
                "Помилка даних",
                "Перевірте параметри: U і K - числа, T > 0, ξ >= 0,\n"
                "N - ціле число від 20 до 1000.", parent=self)
            return

        filename = filedialog.asksaveasfilename(
            parent=self, title="Створити файл", initialfile="graph_data.txt",
            defaultextension=".txt", filetypes=self.FILE_TYPES)
        if not filename:  # користувач натиснув "Скасувати"
            return
        try:
            with open(filename, "w", encoding="utf-8") as file:
                for x_value, y_value in zip(x, y):
                    file.write(f"{x_value:.6g}{self.SEPARATOR}{y_value:.6g}\n")
        except OSError:
            messagebox.showerror("Помилка файлу",
                                 "Не вдалося записати файл!", parent=self)
        else:
            messagebox.showinfo("Створення файлу",
                                f"Записано точок: {len(x)}", parent=self)

    def open_file(self):
        """Зчитує дані з файлу і показує найменші та найбільші значення."""
        filename = filedialog.askopenfilename(
            parent=self, title="Відкрити файл", filetypes=self.FILE_TYPES)
        if not filename:
            return
        try:
            with open(filename, encoding="utf-8") as file:
                text = file.read()
            x, y = self.parse_text(text)
        except OSError:
            messagebox.showerror("Помилка файлу",
                                 "Не вдалося прочитати файл!", parent=self)
            return
        except ValueError:
            messagebox.showerror("Помилка даних",
                                 "Неправильний формат файлу!", parent=self)
            return

        self.text, self.x, self.y = text, x, y
        self.info_var.set(f"Зчитано точок: {len(x)}\n"
                          f"t min = {min(x):.6g} с\n"
                          f"t max = {max(x):.6g} с\n"
                          f"υ min = {min(y):.6g} рад\n"
                          f"υ max = {max(y):.6g} рад")

    def parse_text(self, text):
        """Перетворює текст файлу на два списки чисел.
        Якщо формат неправильний, виникає виняток ValueError.
        """
        x = []
        y = []
        for line in text.splitlines():
            if not line.strip():  # порожні рядки пропускаємо
                continue
            x_text, y_text = line.split(self.SEPARATOR)
            x.append(float(x_text))
            y.append(float(y_text))
        if not x or not all(map(math.isfinite, x + y)):
            raise ValueError
        return x, y

    def show_content(self):
        """Показує вміст відкритого файлу в окремому вікні."""
        if not self.text:
            messagebox.showwarning("Немає даних",
                                   "Спочатку відкрийте файл!", parent=self)
            return
        window = tkinter.Toplevel(self)
        window.title("Вміст файлу")
        # Рядків багато, тому потрібне поле зі смугою прокручування
        text_widget = ScrolledText(window, width=30, height=20)
        text_widget.insert(tkinter.END, self.text)
        text_widget.configure(state=tkinter.DISABLED)
        text_widget.pack(fill=tkinter.BOTH, expand=True)

    def show_plot(self):
        """Будує графік функції за даними, зчитаними з файлу."""
        if not self.x:
            messagebox.showwarning("Немає даних",
                                   "Спочатку відкрийте файл!", parent=self)
            return
        self.figure.clear()  # прибираємо попередній графік
        axes = self.figure.add_subplot()
        axes.plot(self.x, self.y)
        axes.set_title("Кут тангажа літака υ(t)")
        axes.set_xlabel("Час t, с")
        axes.set_ylabel("Кут тангажа υ, рад")
        axes.grid(True)
        self.canvas.draw()
