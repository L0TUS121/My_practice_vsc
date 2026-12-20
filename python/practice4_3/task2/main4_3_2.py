class StringUp:
    def __init__(self):
        self.string = ""

    def get_string(self):
        self.string = input("Enter a string: ")

    def print_upper(self):
        print(f"Upper text: {self.string.upper()}")

text = StringUp()
text.get_string()
text.print_upper()