def maxmin(array):

    new_array = sorted(array)
    return [new_array[0], new_array[-1]]


print(maxmin([20, 50, 12, 6, 14]))
print(maxmin([2, 4, 1, 0, 2, -1]))
