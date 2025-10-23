# Задача 9.
# Нули в конец.

# Объявление функции:
def zeros_to_the_end(arr):
    length = len(arr)
    if length > 1:
        pointer_0 = 0
        pointer_1 = 1
        while (pointer_1 < length):
            if (arr[pointer_0] != 0):
                pointer_0 += 1
                pointer_1 += 1
            elif (arr[pointer_0] == 0):
                if (arr[pointer_1] != 0):
                    arr[pointer_0], arr[pointer_1] = arr[pointer_1], arr[pointer_0]
                elif (arr[pointer_1] == 0):
                    pointer_1 += 1
                else:
                    return None
            else:
                return None
        return arr
    elif 0 <= length <= 1:
        return arr
    else:
        return None


# Применение функции:
def application(arr):
    print('Исходный массив:', arr)
    arr_new = zeros_to_the_end(arr)
    if arr_new is not None:
        print('Отсортированный массив:', arr_new, '\n')
    else:
        print('Ошибка, некорректный массив')
    return None

arr_1 = [0, 0, 1, 0, 3, 12]
arr_2 = [0, 33, 57, 88, 60, 0, 0, 80, 99]
arr_3 = [0, 0, 0, 18, 16, 0, 0, 77, 99]

application(arr_1)
application(arr_2)
application(arr_3)
