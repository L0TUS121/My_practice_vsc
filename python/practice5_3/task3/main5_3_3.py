from tkinter import *

window = Tk()
window.title("Середня оцінка учня")
window.geometry("350x220")

def calculate_average():
    try:
        n = int(entry_n.get())
        if n <= 0:
            result_label.config(text="Кількість предметів має бути більшою за 0")
            return
        grades_list = entry_grades.get().split()
        if len(grades_list) != n:
            result_label.config(text=f"Потрібно ввести рівно {n} оцінок")
            return
        total = 0
        for g in grades_list:
            grade = float(g)
            if grade < 0 or grade > 12:
                result_label.config(text="Оцінки мають бути від 0 до 12")
                return
            total += grade
        average = total / n
        result_label.config(text=f"Середня оцінка: {average:.2f}")
    except ValueError:
        result_label.config(text="Помилка: вводьте лише числа")

Label(window, text="Кількість предметів (n):").pack(pady=5)
entry_n = Entry(window, width=25)
entry_n.pack(pady=5)

Label(window, text="Оцінки (через пробіл):").pack(pady=5)
entry_grades = Entry(window, width=25)
entry_grades.pack(pady=5)

Button(window, text="Обчислити", command=calculate_average).pack(pady=10)

result_label = Label(window, text="", fg="blue")
result_label.pack(pady=5)

window.mainloop()