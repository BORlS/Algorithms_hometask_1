# Задача 3.
# Развернуть часть массива целых чисел.

# Объявление функции:
def reverseArray(arr, left, right):
    while(left < right):
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

def solution(arr, k):
    n = len(arr)
    reverseArray(arr, 0, n - 1)
    reverseArray(arr, 0, k % (n - 1))
    reverseArray(arr, k % n, n - 1)
    return arr

# Применение функции:
arr_test = [1, 2, 3, 4, 5, 6, 7]
print('Исходный массив:', arr_test)
k_test = 3

arr_new = solution(arr_test, k_test)
print('Массив с развёрнутой частью:', arr_new)
