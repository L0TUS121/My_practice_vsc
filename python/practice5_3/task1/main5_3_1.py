import math
from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Combobox

window = Tk()
window.title("Калькулятор площі трикутника")
window.geometry("450x280")
window.resizable(False, False)

def selected(event):
    entry1.delete(0, END)
    entry2.delete(0, END)
    entry3.delete(0, END)

    if combobox.get() == "Через основу і висоту":
        label1.config(text="Основа трикутника")
        label2.config(text="Висота трикутника")
        label3.grid_remove()
        entry3.grid_remove()
    else:
        label1.config(text="Перша сторона")
        label2.config(text="Друга сторона")
        label3.config(text="Кут між сторонами (°)")
        label3.grid(row=4, column=0, sticky="w", pady=5)
        entry3.grid(row=4, column=1, pady=5)

def calculate():
    try:
        a = float(entry1.get().replace(",", "."))
        b = float(entry2.get().replace(",", "."))
        if a <= 0 or b <= 0:
            messagebox.showerror("Помилка", "Значення мають бути більшими за нуль")
            return
        if combobox.get() == "Через основу і висоту":
            area = 0.5 * a * b
        else:
            angle = float(entry3.get().replace(",", "."))
            if not (0 < angle < 180):
                messagebox.showerror("Помилка", "Кут має бути від 0 до 180 градусів")
                return
            area = 0.5 * a * b * math.sin(math.radians(angle))
        messagebox.showinfo("Результат", f"Площа трикутника = {round(area, 2)}")
    except ValueError:
        messagebox.showerror("Помилка", "Введіть коректні числа")

frame = Frame(window, padx=15, pady=15)
frame.pack(expand=True)

Label(frame, text="Оберіть спосіб розрахунку площі").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 5))

methods = ["Через основу і висоту", "Через дві сторони та кут"]
combobox = Combobox(frame, values=methods, width=30, state="readonly")
combobox.grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 15))
combobox.set("Через основу і висоту")
combobox.bind("<<ComboboxSelected>>", selected)

label1 = Label(frame, text="Основа трикутника")
label1.grid(row=2, column=0, sticky="w", pady=5)
entry1 = Entry(frame, width=20)
entry1.grid(row=2, column=1, pady=5)

label2 = Label(frame, text="Висота трикутника")
label2.grid(row=3, column=0, sticky="w", pady=5)
entry2 = Entry(frame, width=20)
entry2.grid(row=3, column=1, pady=5)

label3 = Label(frame, text="Кут між сторонами (°)")
entry3 = Entry(frame, width=20)

Button(frame, text="Розрахувати площу", command=calculate, width=20).grid(row=5, column=1, sticky="e", pady=15)

window.mainloop()