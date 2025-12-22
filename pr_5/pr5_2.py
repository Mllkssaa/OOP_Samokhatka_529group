import tkinter as tk
from tkinter import messagebox, filedialog
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

class GraphWindow(tk.Frame):
    """
    GUI для створення файлу, зчитування даних та побудови графіка
    (варіант 16)
    """

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(fill=tk.BOTH, expand=1)

        self.grid_rowconfigure((0,1), weight=1)
        self.grid_columnconfigure((0,1,2), weight=1)

        tk.Button(self, text="Створити файл", command=self.create_file).grid(row=0, column=0, sticky=tk.NSEW)
        tk.Button(self, text="Відкрити файл", command=self.open_file).grid(row=0, column=1, sticky=tk.NSEW)
        tk.Button(self, text="Побудувати графік", command=self.plot).grid(row=0, column=2, sticky=tk.NSEW)

        self.data = []

    def calculate(self):
        T = 0.17
        K = 1
        U = 2
        N = 100
        T0 = 2 * T / N

        y = [0]
        t = [0]

        for k in range(1, N):
            y.append((1 - T0 / T) * y[k-1] + (T0 / T) * K * U)
            t.append(k * T0)

        return t, y

    def create_file(self):
        t, y = self.calculate()
        file = filedialog.asksaveasfile(mode="w", defaultextension=".txt")
        if not file:
            return

        for i in range(len(y)):
            file.write(f"{t[i]};{y[i]}\n")
        file.close()

    def open_file(self):
        file = filedialog.askopenfile(mode="r")
        if not file:
            return

        self.data = []
        try:
            for line in file:
                x, y = line.strip().split(";")
                self.data.append((float(x), float(y)))
        except:
            messagebox.showerror("Помилка", "Невірний формат файлу")

    def plot(self):
        if not self.data:
            messagebox.showwarning("Увага", "Спочатку відкрийте файл")
            return

        x = [i[0] for i in self.data]
        y = [i[1] for i in self.data]

        fig = Figure(figsize=(5,4))
        ax = fig.add_subplot(111)
        ax.plot(x, y)
        ax.set_title("Температура T(t)")
        ax.set_xlabel("t, c")
        ax.set_ylabel("T, K")
        ax.grid(True)

        canvas = FigureCanvasTkAgg(fig, master=self)
        canvas.get_tk_widget().grid(row=1, column=0, columnspan=3, sticky=tk.NSEW)
        canvas.draw()


if __name__ == "__main__":
    root = tk.Tk()
    root.title("lab5 - v16 - Samokhatka Karina")
    app = GraphWindow(root)
    root.mainloop()
