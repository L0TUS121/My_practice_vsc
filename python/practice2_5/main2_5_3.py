def common_keys(dict1, dict2):
    print("Спільні ключі:", end=" ")
    for key in dict1:
        if key in dict2:
            print(key, end=" ")
            

a = {'x': 1, 'y': 2, 'z': 3}
b = {'w': 10, 'x': 22, 'y': 2}
common_keys(a, b)