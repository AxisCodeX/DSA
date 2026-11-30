

def lower_bound(arr,target):
    low = 0
    high = len(arr) - 1
    lb = - len(arr)
    while low  <= high:
        mid = (low + high)//2

        if arr[mid] >= target:
            high = mid -1
            lb = mid
        else:
            low = mid +1
    return lb



def upper_bound(arr,target):
    low = 0
    high = len(arr) - 1
    ub = - len(arr)

    while low <= high:
        mid = (low + high )//2

        if arr[mid] > target:
            ub = mid
            high = mid - 1
        else:
            low = mid + 1
    return ub


arr = [1,1,1,2,3,3,3,5,6,7,7,7,9,12,12,13]
l = upper_bound(arr , 3)
print(l)
