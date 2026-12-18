import random as rnd
import numpy as np


def func7(array: np.ndarray) -> None:
    print(f"Главная диагональ: {array.diagonal()}")
    print(f"Побочная диагональ: {np.fliplr(array).diagonal()}")


def func15(array: np.ndarray) -> np.ndarray:
    last_string = array[-1]
    for string in range(array.shape[0] - 1):
        array[string] -= last_string

    return array


def func17(array: np.ndarray) -> np.ndarray:
    return np.sort(array, axis=0)


def func27(array: np.ndarray) -> np.ndarray:
    max_col_index = np.argmax(array.max(axis=0))

    return np.delete(array, max_col_index, axis=1)


def func29(array: np.ndarray) -> np.ndarray:
    first_string_sum = sum(array[0])

    for y in range(array.shape[0]):
        for x in range(array.shape[1]):
            array[y, x] = max(array[y, x], first_string_sum)

    return array


def menu(index: int = 0) -> int:
    match index:
        case 0:
            print("""1. Ввод размера массива
2. Создание массива
3. Просмотр созданного массива
4. Выполнение функций
5. Выход""")

            while True:
                user_input = input()

                if user_input and user_input in "12345":
                    return int(user_input)
                else:
                    print("Введите номер пункта")
        case 2:
            print("""1. Создать массив вручную
2. Создать массив автоматически
3. Назад""")

            while True:
                user_input = input()

                if user_input and user_input in "123":
                    return int(user_input)
                else:
                    print("Введите номер пункта")
        case 4:
            print("""1. Первая функция
2. Вторая функция
3. Третья функция
4. Четвертая функция
5. Пятая функция""")

            while True:
                user_input = input()

                if user_input in {"1", "2", "3", "4", "5"}:
                    return int(user_input)
                else:
                    print("Введите номер пункта")
        case 41:
            print("1. Назад")

            while True:
                user_input = input()

                if user_input and user_input in "1":
                    return int(user_input)
                else:
                    print("Введите номер пункта")


def main() -> None:
    stopped = False
    array = np.empty((2, 2))

    while not stopped:
        match menu():
            case 1:
                print("Введите количество элементов по высоте и "
                      "ширине двумерного массива") 
                m, n = [int(x) for x in input().split()]

                array = np.empty((m, n))
            case 2:
                match menu(2):
                    case 1:
                        for y in range(array.shape[0]):
                            for x in range(array.shape[1]):
                                print(f"Элемент будет записан "
                                      f"под индексом {y} {x}")
                                array[y, x] = int(input())
                    case 2:
                        for y in range(array.shape[0]):
                            for x in range(array.shape[1]):
                                array[y, x] = rnd.randint(0, 100)
                    case 3:
                        continue
            case 3:
                print(array)
            case 4:
                match menu(4):
                    case 1:
                        func7(array)
                    case 2:
                        print(func15(array))
                    case 3:
                        print(func17(array))
                    case 4:
                        print(func27(array))
                    case 5:
                        print(func29(array))
                match menu(41):
                    case 1:
                        continue
            case 5:
                stopped = True


if __name__ == "__main__":
    main()
