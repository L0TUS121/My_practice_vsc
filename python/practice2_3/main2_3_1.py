stringSignature = input('Введіть сигнатуру (або "exit" для завершення): ')

while True:
    if stringSignature == 'exit':
        break
    if 'SELECT' in stringSignature or 'UNION' in stringSignature:
        print('SQLi')
    elif '<script>' in stringSignature:
        print('XSS')
    elif '../' in stringSignature:
        print('Path_Traversal')
    else:
        print('Clean')
    stringSignature = input('Введіть сигнатуру (або "exit" для завершення): ')