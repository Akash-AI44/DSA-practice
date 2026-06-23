def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i
        
        for j in range(i+1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


numbers = [40, 30, 50, 20, 10]
selection_sort(numbers)
print(numbers)
