# Задача 7.
# Задача флага Нидерландов.

# Объявление функции:
def sortColors(nums):
    low = 0
    mid = 0
    high = len(nums) - 1

    while(mid <= high):
        if (nums[mid] == 0):
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif (nums[mid] == 1):
            mid += 1
        elif (nums[mid] == 2):
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
    return arr

# Применение функции:
arr = [2, 0, 2, 1, 1, 0]
print('Исходный массив из 0, 1, 2:', arr)

arr_new = sortColors(arr)
print('Отсортированный массив:', arr_new)