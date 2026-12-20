def del_spaces (string):
    return ' '.join(string.split())

s = input("Введіть рядок: ")
print(f"Рядок відформатований: {del_spaces(s)}")

# Вхідні дані: Beyond the green     swelling hills of the     Mittel Land rose mighty slopes of forest    up    to the lofty steeps of the Carpathians    themselves
