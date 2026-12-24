import tkinter
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


class Task2Window(tkinter.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(fill=tkinter.BOTH, expand=True, padx=10, pady=10)

        self.text = ""
        self.x = []
        self.y = []

        # початкові значення для варіанта 2
        self.u_var = tkinter.StringVar(value="0.1")
        self.t_var = tkinter.StringVar(value="0.1")
        self.k_var = tkinter.StringVar(value="3")
        self.xi_var = tkinter.StringVar(value="0.2")
        self.n_var = tkinter.StringVar(value="200")
        self.info_var = tkinter.StringVar(value="Файл ще не відкрито")

        self.lb_u = tkinter.Label(self, text="Вхідний сигнал U:",
                                  anchor=tkinter.W)
        self.lb_t = tkinter.Label(self, text="Стала часу T, с:",
                                  anchor=tkinter.W)
        self.lb_k = tkinter.Label(self, text="Коефіцієнт підсилення K:",
                                  anchor=tkinter.W)
        self.lb_xi = tkinter.Label(self, text="Коефіцієнт загасання ξ:",
                                   anchor=tkinter.W)
        self.lb_n = tkinter.Label(self, text="Кількість точок N:",
                                  anchor=tkinter.W)
        self.lb_u.grid(row=0, column=0, sticky=tkinter.NSEW, padx=4, pady=2)
        self.lb_t.grid(row=1, column=0, sticky=tkinter.NSEW, padx=4, pady=2)
        self.lb_k.grid(row=2, column=0, sticky=tkinter.NSEW, padx=4, pady=2)
        self.lb_xi.grid(row=3, column=0, sticky=tkinter.NSEW, padx=4, pady=2)
        self.lb_n.grid(row=4, column=0, sticky=tkinter.NSEW, padx=4, pady=2)

        self.u_entr = tkinter.Entry(self, textvariable=self.u_var, width=10)
        self.t_entr = tkinter.Entry(self, textvariable=self.t_var, width=10)
        self.k_entr = tkinter.Entry(self, textvariable=self.k_var, width=10)
        self.xi_entr = tkinter.Entry(self, textvariable=self.xi_var, width=10)
        self.n_entr = tkinter.Entry(self, textvariable=self.n_var, width=10)
        self.u_entr.grid(row=0, column=1, sticky=tkinter.NSEW, padx=4, pady=2)
        self.t_entr.grid(row=1, column=1, sticky=tkinter.NSEW, padx=4, pady=2)
        self.k_entr.grid(row=2, column=1, sticky=tkinter.NSEW, padx=4, pady=2)
        self.xi_entr.grid(row=3, column=1, sticky=tkinter.NSEW, padx=4, pady=2)
        self.n_entr.grid(row=4, column=1, sticky=tkinter.NSEW, padx=4, pady=2)

        self.but1 = tkinter.Button(self, text="Створити файл",
                                   command=self.create_file)
        self.but2 = tkinter.Button(self, text="Відкрити файл",
                                   command=self.open_file)
        self.but3 = tkinter.Button(self, text="Показати вміст",
                                   command=self.show_content)
        self.but4 = tkinter.Button(self, text="Побудувати графік",
                                   command=self.show_plot)
        self.but1.grid(row=5, column=0, columnspan=2, sticky=tkinter.NSEW,
                       padx=4, pady=2)
        self.but2.grid(row=6, column=0, columnspan=2, sticky=tkinter.NSEW,
                       padx=4, pady=2)
        self.but3.grid(row=7, column=0, columnspan=2, sticky=tkinter.NSEW,
                       padx=4, pady=2)
        self.but4.grid(row=8, column=0, columnspan=2, sticky=tkinter.NSEW,
                       padx=4, pady=2)

        self.lb_info = tkinter.Label(self, textvariable=self.info_var,
                                     height=5, justify=tkinter.LEFT,
                                     relief=tkinter.SUNKEN)
        self.lb_info.grid(row=9, column=0, columnspan=2, sticky=tkinter.NSEW,
                          padx=4, pady=2)

        self.figure = Figure(figsize=(3, 3), layout="constrained")
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.get_tk_widget().grid(row=0, column=2, rowspan=10,
                                         sticky=tkinter.NSEW, padx=4, pady=2)

        self.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9), weight=1)
        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_columnconfigure(2, weight=5)

    def calculate(self):
        u = float(self.u_var.get().replace(",", "."))
        t = float(self.t_var.get().replace(",", "."))
        k_gain = float(self.k_var.get().replace(",", "."))
        xi = float(self.xi_var.get().replace(",", "."))
        n = int(self.n_var.get())
        if t <= 0 or xi < 0 or n < 20 or n > 1000:
            raise ValueError

        t0 = 2 * t / n
        a = t0 / t
        x = [0, t0]
        y = [0, 0]
        # рекурентна формула з умови завдання
        for k in range(n - 2):
            x.append((k + 2) * t0)
            y.append((2 - 2 * xi * a) * y[k + 1]
                     + (2 * xi * a - 1 - a ** 2) * y[k]
                     + k_gain * a ** 2 * u)
        return x, y

    def create_file(self):
        try:
            x, y = self.calculate()
        except ValueError:
            messagebox.showerror(
                "Помилка даних",
                "Перевірте параметри: U і K - числа, T > 0, ξ >= 0,\n"
                "N - ціле число від 20 до 1000.")
            return

        filename = filedialog.asksaveasfilename(
            initialfile="graph_data.txt", defaultextension=".txt",
            filetypes=(("Текстові файли", "*.txt"), ("Усі файли", "*.*")))
        if not filename:
            return
        try:
            with open(filename, "w", encoding="utf-8") as f:
                for i in range(len(x)):
                    f.write(f"{x[i]:.6g};{y[i]:.6g}\n")
        except OSError:
            messagebox.showerror("Помилка файлу", "Не вдалося записати файл!")
            return
        messagebox.showinfo("Створення файлу", f"Записано точок: {len(x)}")

    def open_file(self):
        filename = filedialog.askopenfilename(
            filetypes=(("Текстові файли", "*.txt"), ("Усі файли", "*.*")))
        if not filename:
            return
        x = []
        y = []
        try:
            with open(filename, encoding="utf-8") as f:
                text = f.read()
            for line in text.splitlines():
                words = line.split(";")
                x.append(float(words[0]))
                y.append(float(words[1]))
        except OSError:
            messagebox.showerror("Помилка файлу", "Не вдалося прочитати файл!")
            return
        except (ValueError, IndexError):
            messagebox.showerror("Помилка даних", "Неправильний формат файлу!")
            return
        if len(x) == 0:
            messagebox.showerror("Помилка даних", "Файл порожній!")
            return

        self.text = text
        self.x = x
        self.y = y
        self.info_var.set(f"Зчитано точок: {len(x)}\n"
                          f"t min = {min(x):.6g} с\n"
                          f"t max = {max(x):.6g} с\n"
                          f"υ min = {min(y):.6g} рад\n"
                          f"υ max = {max(y):.6g} рад")

    def show_content(self):
        if self.text == "":
            messagebox.showwarning("Немає даних", "Спочатку відкрийте файл!")
            return
        window = tkinter.Toplevel(self)
        window.title("Вміст файлу")
        text_widget = ScrolledText(window, width=30, height=20)
        text_widget.insert(tkinter.END, self.text)
        text_widget.configure(state=tkinter.DISABLED)
        text_widget.pack(fill=tkinter.BOTH, expand=True)

    def show_plot(self):
        if len(self.x) == 0:
            messagebox.showwarning("Немає даних", "Спочатку відкрийте файл!")
            return
        # без clear новий графік малюється поверх старого
        self.figure.clear()
        axes = self.figure.add_subplot()
        axes.plot(self.x, self.y)
        axes.set_title("Кут тангажа літака υ(t)")
        axes.set_xlabel("Час t, с")
        axes.set_ylabel("Кут тангажа υ, рад")
        axes.grid(True)
        self.canvas.draw()
