# Задача 6.
# Сортировка массива, состоящего из 0 и 1

# Объявление функции:
def sort_binary_array(arr):
    left = 0
    right = len(arr) - 1
    while left < right:
        if arr[left] == 0:
            left += 1
        elif arr[right] == 1:
            right -= 1
        else:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
            right -= 1
    return arr

# Применение функции:
arr = [0, 1, 1, 0, 1, 0, 1, 0]
print('Исходный бинарный массив:', arr)

arr_new = sort_binary_array(arr)
print('Отсортированный бинарный массив:', arr_new)
