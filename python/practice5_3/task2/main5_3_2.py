from tkinter import *

window = Tk()
window.title("Порівняння літер")
window.geometry("400x200")
window.resizable(False, False)

def compare_letters():
    letter1 = entry1.get().strip().lower()
    letter2 = entry2.get().strip().lower()

    if len(letter1) != 1 or len(letter2) != 1 or not letter1.isalpha() or not letter2.isalpha():
        result_label.config(text="Будь ласка, введіть лише одну англійську літеру в кожному полі.")
        return

    if letter1 < letter2:
        result_label.config(text=f"{letter1} is less than {letter2}")
    elif letter1 > letter2:
        result_label.config(text=f"{letter1} is greater than {letter2}")
    else:
        result_label.config(text=f"{letter1} is equal to {letter2}")

frame = Frame(window, padx=15, pady=15)
frame.pack(expand=True)

Label(frame, text="Введіть першу літеру:").grid(row=0, column=0, sticky="w", pady=5)
entry1 = Entry(frame, width=20)
entry1.grid(row=0, column=1, pady=5)

Label(frame, text="Введіть другу літеру:").grid(row=0, column=0, sticky="w", pady=5)
entry2 = Entry(frame, width=20)
entry2.grid(row=1, column=1, pady=5)

compare_button = Button(frame, text="Порівняти", command=compare_letters)
compare_button.grid(row=2, column=0, columnspan=2, pady=10)
result_label = Label(frame, text="", fg="blue")
result_label.grid(row=3, column=0, columnspan=2, pady=5)

window.mainloop()