from pkg1.os_info import get_os_info

result = get_os_info()

with open("output1.txt", "w", encoding="utf-8") as f:
    f.write(result)