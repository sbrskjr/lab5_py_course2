"""Вікно для завдання 1: площі трьох кілець (задача Func4)."""
import math
import tkinter
from tkinter import messagebox


class Task1Window(tkinter.Frame):
    """Графічний інтерфейс і розрахунки для задачі Func4."""

    PI = 3.14  # значення числа пі задано в умові
    RINGS = 3  # кількість кілець

    def __init__(self, parent):
        """Створює віджети та розміщує їх у вікні."""
        super().__init__(parent)
        self.parent = parent
        # Фрейм займає все вікно і змінює розмір разом з ним
        self.pack(fill=tkinter.BOTH, expand=True, padx=10, pady=10)

        # Заголовки стовпців
        headers = ("", "Зовнішній радіус R1", "Внутрішній радіус R2",
                   "Площа кільця S")
        for col, header in enumerate(headers):
            tkinter.Label(self, text=header).grid(
                row=0, column=col, sticky=tkinter.NSEW, padx=4, pady=4)

        self.r1_entries = []
        self.r2_entries = []
        self.area_vars = []
        # Для кожного кільця свій рядок: два поля введення і результат
        for i in range(self.RINGS):
            r1_entry = tkinter.Entry(self, justify=tkinter.CENTER)
            r2_entry = tkinter.Entry(self, justify=tkinter.CENTER)
            area_var = tkinter.StringVar(self)
            area_label = tkinter.Label(self, textvariable=area_var,
                                       relief=tkinter.SUNKEN, width=18)
            name_label = tkinter.Label(self, text=f"Кільце {i + 1}:")

            row_widgets = (name_label, r1_entry, r2_entry, area_label)
            for col, widget in enumerate(row_widgets):
                widget.grid(row=i + 1, column=col, sticky=tkinter.NSEW,
                            padx=4, pady=4)

            self.r1_entries.append(r1_entry)
            self.r2_entries.append(r2_entry)
            self.area_vars.append(area_var)

        self.calc_button = tkinter.Button(self, text="Обчислити площі",
                                          command=self.calc_areas)
        self.calc_button.grid(row=self.RINGS + 1, column=0, columnspan=4,
                              sticky=tkinter.NSEW, padx=4, pady=4)

        # Рядки і стовпці сітки розтягуються разом з вікном
        for row in range(self.RINGS + 2):
            self.grid_rowconfigure(row, weight=1)
        for col in range(len(headers)):
            self.grid_columnconfigure(col, weight=1)

    def ring_s(self, r1, r2):
        """Повертає площу кільця із зовнішнім радіусом r1 і внутрішнім r2."""
        return self.PI * r1 ** 2 - self.PI * r2 ** 2

    def read_radius(self, entry):
        """Повертає радіус з поля введення.
        Якщо там не додатне число, виникає виняток ValueError.
        """
        # Дробову частину можна відділяти і крапкою, і комою
        value = float(entry.get().replace(",", "."))
        if not math.isfinite(value) or value <= 0:
            raise ValueError
        return value

    def calc_areas(self):
        """Зчитує радіуси, обчислює площі трьох кілець і показує їх."""
        # Старі результати прибираємо, щоб вони не лишились після помилки
        for area_var in self.area_vars:
            area_var.set("")

        areas = []
        for i in range(self.RINGS):
            try:
                r1 = self.read_radius(self.r1_entries[i])
                r2 = self.read_radius(self.r2_entries[i])
                area = self.ring_s(r1, r2)
            except ValueError:
                messagebox.showerror(
                    "Помилка даних",
                    f"Кільце {i + 1}: радіуси мають бути додатними числами!",
                    parent=self)
                return
            except OverflowError:
                messagebox.showerror(
                    "Помилка даних",
                    f"Кільце {i + 1}: радіус завеликий для обчислень!",
                    parent=self)
                return
            if r1 <= r2:
                messagebox.showerror(
                    "Помилка даних",
                    f"Кільце {i + 1}: R1 має бути більшим за R2!",
                    parent=self)
                return
            areas.append(area)

        # Усі дані правильні, виводимо результати
        for area_var, area in zip(self.area_vars, areas):
            area_var.set(f"{area:.10g}")
