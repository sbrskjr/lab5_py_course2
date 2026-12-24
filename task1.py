import tkinter
from tkinter import messagebox


class Task1Window(tkinter.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(fill=tkinter.BOTH, expand=True, padx=10, pady=10)

        self.lb_r1 = tkinter.Label(self, text="Зовнішній радіус R1")
        self.lb_r2 = tkinter.Label(self, text="Внутрішній радіус R2")
        self.lb_s = tkinter.Label(self, text="Площа кільця S")
        self.lb_r1.grid(row=0, column=1, sticky=tkinter.NSEW, padx=4, pady=4)
        self.lb_r2.grid(row=0, column=2, sticky=tkinter.NSEW, padx=4, pady=4)
        self.lb_s.grid(row=0, column=3, sticky=tkinter.NSEW, padx=4, pady=4)

        self.lb1 = tkinter.Label(self, text="Кільце 1:")
        self.r1_1 = tkinter.Entry(self, justify=tkinter.CENTER)
        self.r2_1 = tkinter.Entry(self, justify=tkinter.CENTER)
        self.s1 = tkinter.StringVar()
        self.lb_s1 = tkinter.Label(self, textvariable=self.s1,
                                   relief=tkinter.SUNKEN, width=18)
        self.lb1.grid(row=1, column=0, sticky=tkinter.NSEW, padx=4, pady=4)
        self.r1_1.grid(row=1, column=1, sticky=tkinter.NSEW, padx=4, pady=4)
        self.r2_1.grid(row=1, column=2, sticky=tkinter.NSEW, padx=4, pady=4)
        self.lb_s1.grid(row=1, column=3, sticky=tkinter.NSEW, padx=4, pady=4)

        self.lb2 = tkinter.Label(self, text="Кільце 2:")
        self.r1_2 = tkinter.Entry(self, justify=tkinter.CENTER)
        self.r2_2 = tkinter.Entry(self, justify=tkinter.CENTER)
        self.s2 = tkinter.StringVar()
        self.lb_s2 = tkinter.Label(self, textvariable=self.s2,
                                   relief=tkinter.SUNKEN, width=18)
        self.lb2.grid(row=2, column=0, sticky=tkinter.NSEW, padx=4, pady=4)
        self.r1_2.grid(row=2, column=1, sticky=tkinter.NSEW, padx=4, pady=4)
        self.r2_2.grid(row=2, column=2, sticky=tkinter.NSEW, padx=4, pady=4)
        self.lb_s2.grid(row=2, column=3, sticky=tkinter.NSEW, padx=4, pady=4)

        self.lb3 = tkinter.Label(self, text="Кільце 3:")
        self.r1_3 = tkinter.Entry(self, justify=tkinter.CENTER)
        self.r2_3 = tkinter.Entry(self, justify=tkinter.CENTER)
        self.s3 = tkinter.StringVar()
        self.lb_s3 = tkinter.Label(self, textvariable=self.s3,
                                   relief=tkinter.SUNKEN, width=18)
        self.lb3.grid(row=3, column=0, sticky=tkinter.NSEW, padx=4, pady=4)
        self.r1_3.grid(row=3, column=1, sticky=tkinter.NSEW, padx=4, pady=4)
        self.r2_3.grid(row=3, column=2, sticky=tkinter.NSEW, padx=4, pady=4)
        self.lb_s3.grid(row=3, column=3, sticky=tkinter.NSEW, padx=4, pady=4)

        self.but1 = tkinter.Button(self, text="Обчислити площі",
                                   command=self.calc_areas)
        self.but1.grid(row=4, column=0, columnspan=4, sticky=tkinter.NSEW,
                       padx=4, pady=4)

        self.grid_rowconfigure((0, 1, 2, 3, 4), weight=1)
        self.grid_columnconfigure((0, 1, 2, 3), weight=1)

    def ring_s(self, r1, r2):
        return 3.14 * r1 * r1 - 3.14 * r2 * r2

    # площа одного кільця, якщо дані неправильні - повертає None
    def calc_one(self, number, r1_entry, r2_entry):
        try:
            # щоб можна було вводити і 2.5, і 2,5
            r1 = float(r1_entry.get().replace(",", "."))
            r2 = float(r2_entry.get().replace(",", "."))
        except ValueError:
            messagebox.showerror(
                "Помилка даних",
                f"Кільце {number}: радіуси мають бути числами!")
            return None
        if r1 <= 0 or r2 <= 0:
            messagebox.showerror(
                "Помилка даних",
                f"Кільце {number}: радіуси мають бути додатними!")
            return None
        if r1 <= r2:
            messagebox.showerror(
                "Помилка даних",
                f"Кільце {number}: R1 має бути більшим за R2!")
            return None
        return self.ring_s(r1, r2)

    def calc_areas(self):
        self.s1.set("")
        self.s2.set("")
        self.s3.set("")

        area1 = self.calc_one(1, self.r1_1, self.r2_1)
        if area1 is None:
            return
        area2 = self.calc_one(2, self.r1_2, self.r2_2)
        if area2 is None:
            return
        area3 = self.calc_one(3, self.r1_3, self.r2_3)
        if area3 is None:
            return

        self.s1.set(f"{area1:.10g}")
        self.s2.set(f"{area2:.10g}")
        self.s3.set(f"{area3:.10g}")
