def menu(index: int=0) -> int:
    match index:
        case 0:
            print("""1. Ввод размера массива
2. Создание массива
3. Просмотр созданного массива
4. Выполнение функций
5. Выход""")

            while True:
                user_input = input()
                if user_input in "12345":
                    return int(user_input)
                else:
                    print("Введите номер пункта")
