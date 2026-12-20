import string

def get_unique_words(filename):
    """
    Відкриває текстовий файл і повертає список усіх унікальних слів.
    """
    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()

    for punct in string.punctuation:
        text = text.replace(punct, " ")

    words = text.split()
    unique = []
    for word in words:
        if word and word not in unique:
            unique.append(word)

    return unique