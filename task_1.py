# Задача 1.
# Найти в отсортированном массиве элементы, способные составить искомую сумму (считаем, что решение единственно).

# Объявление функции:
def twoSum(nums, target):
    left = 0
    right = len(nums) - 1
    while (left < right):
        sum = nums[left] + nums[right]
        if (sum == target):
            return left, right
        elif (sum < target):
            left += 1
        else:
            right -= 1
    return None, None

# Применение функции:
target_test = 25
nums_test = [3, 8, 9, 11, 16, 18, 19, 21]

left_index, right_index = twoSum(nums_test, target_test)
if (left_index is not None) and (right_index is not None):
    print('Сумма', target_test, 'образована двумя элементами массива')
    print('Индекс первого элемента:', left_index)
    print('Индекс второго элемента:', right_index)
else:
    print('В данном массиве, элементов, способных составить искомую сумму, НЕТ.')
