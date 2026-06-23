def binary_search(arr, target):
    left = 0
    right = len(arr)-1

    while left <= right:
        mid = (left+right)//2

        if arr[mid] == target:
            return mid
        elif arr[mid] > target:
            left = mid+1
        else:
            left = mid-1

    return -1


arr = [2, 4, 5, 6, 7, 11, 8, 9, 15]
target = 9

print(binary_search(arr, target))
