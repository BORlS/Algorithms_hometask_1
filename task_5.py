# Задача 5.
# Слияние двух отсортированных массивов без дополнительных аллокаций.

# Объявление функции:
def merge(arr1, arr2):
    pointer1 = len(arr1) - len(arr2) - 1
    pointer2 = len(arr2) - 1
    pointer3 = len(arr1) - 1
    while pointer2 >= 0:
        if (pointer1 >= 0) and (arr1[pointer1] > arr2[pointer2]):
            arr1[pointer3] = arr1[pointer1]
            pointer1 -= 1
        else:
            arr1[pointer3] = arr2[pointer2]
            pointer2 -= 1
        pointer3 -= 1
    return arr1

# Применение функции:
arr_1 = [3, 8, 10, 11, 0, 0, 0]
print('Массив №1:', arr_1)

arr_2 = [1, 7, 9]
print('Массив №2:', arr_2)

arr_new = merge(arr_1, arr_2)
print('Объединённый и отсортированный массив:', arr_new)
