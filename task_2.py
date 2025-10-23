# Задача 2.
# Развернуть массив целых чисел.

# Объявление функции:
def reverseArray(arr):
    left = 0
    right = len(arr) - 1
    while (left < right):
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr

# Применение функции:
arr_test = [3, 8, 6, 9, 8, 6]
print('Исходный массив:', arr_test)

arr_reversed = reverseArray(arr_test)
print('Развёрнутый массив:', arr_reversed)
