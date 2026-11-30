

import binascii


def binary_search(arr,target):
    low = 0
    high  = len(arr) - 1
    print(arr)
    while low <= high:
        mid = (low + high)//2
        print("low : ", low)
        print("high : ", high)
        print("mid : ", mid,arr[mid])
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low  = mid + 1
        else:
            high = mid - 1
    return -1




def binary_search(arr,target,low,high):
    if low > high:
        return -1

    mid = (low + high)//2

    if arr[mid] < target:
        low = mid +1
        return binary_search(arr,target,low,high)
    elif arr[mid] > target:
        high = mid- 1
        return binary_search(arr,target,low,high)
    else:
        return mid


arr = [2,4,6,7,9,11,18,19]
idx = binary_search(arr ,6,0,len(arr) - 1)
print(idx)



