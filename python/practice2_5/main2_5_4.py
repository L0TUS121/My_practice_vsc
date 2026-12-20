string_maps = {
    '1': 'abc',
    '2': 'def',
    '3': 'ghi',
    '4': 'jkl',
    '5': 'mno',
    '6': 'pqrs',
    '7': 'tuv',
    '8': 'wxy',
    '9': 'z'
}

def letter_combinations(digits):
    if len(digits) != 2:
        return []
    first = string_maps[digits[0]]
    second = string_maps[digits[1]]
    result = []
    for a in first:
        for b in second:
            result.append(a + b)
    return result

digit = input("Комбінація літер: ")
print(letter_combinations(digit))