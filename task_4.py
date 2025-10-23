# Задача 4.
# Слияние двух отсортированных массивов, сложность O(n)

# Объявление функции:
def merge_sorted_arrays(arr1, arr2):
    merged_array = []
    i = 0
    j = 0
    while (i < len(arr1)) and (j < len(arr2)):
        if arr1[i] < arr2[j]:
            merged_array.append(arr1[i])
            i += 1
        else:
            merged_array.append(arr2[j])
            j += 1
    # Если в каком-то из массивов остались
    # элементы, то добавляем их в конец слияния:
    merged_array = merged_array + arr1[i:]
    merged_array = merged_array + arr2[j:]
    return merged_array

# Применение функции:
arr_1 = [3, 8, 10, 11]
print('Исходный массив №1:', arr_1)

arr_2 = [1, 7, 9]
print('Исходный массив №2:', arr_2)

arr_merged = merge_sorted_arrays(arr_1,arr_2)
print('Объединённый отсортированный массив:', arr_merged)

