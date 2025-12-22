import tkinter as tk
from tkinter import messagebox

class MainWindow(tk.Frame):
    """
    Графічний інтерфейс для задачі Func15:
    визначення N-ї цифри числа K
    """

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.pack(fill=tk.BOTH, expand=1)

        # Розтягування сітки
        for i in range(3):
            self.grid_columnconfigure(i, weight=1)
            self.grid_rowconfigure(i, weight=1)

        #віджети
        tk.Label(self, text="Введіть число K:").grid(row=0, column=0, sticky=tk.NSEW)
        self.entry_k = tk.Entry(self)
        self.entry_k.grid(row=0, column=1, sticky=tk.NSEW)

        tk.Label(self, text="Введіть номер цифри N:").grid(row=1, column=0, sticky=tk.NSEW)
        self.entry_n = tk.Entry(self)
        self.entry_n.grid(row=1, column=1, sticky=tk.NSEW)

        self.result_var = tk.StringVar()
        tk.Label(self, textvariable=self.result_var).grid(row=2, column=1, sticky=tk.NSEW)

        tk.Button(self, text="Обчислити", command=self.calculate).grid(row=2, column=0, sticky=tk.NSEW)

    def DigitN(self, K, N):
        """
        Повертає N-ту цифру числа K справа наліво
        """
        k_str = str(K)
        if N > len(k_str):
            return -1
        return int(k_str[-N])

    def calculate(self):
        try:
            K = int(self.entry_k.get())
            N = int(self.entry_n.get())

            if K <= 0 or N <= 0:
                raise ValueError

            result = self.DigitN(K, N)
            self.result_var.set(f"Результат: {result}")

        except:
            messagebox.showerror("Помилка", "Введіть коректні додатні цілі числа!")


#запуск програми
if __name__ == "__main__":
    root = tk.Tk()
    root.title("lab5 - v15 - DigitN")
    app = MainWindow(root)
    root.mainloop()
