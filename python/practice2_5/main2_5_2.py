def to_upper_all(lines_list):
    upper_list = []
    for line in lines_list:
        upper_list.append(line.upper())
    return upper_list


all_lines = []
while True:
    s = input("Введіть рядок: ")
    if s == "":
        break
    all_lines.append(s)
result = to_upper_all(all_lines)
print("\nВерхній регістр:")
for line in result:
    print(line)