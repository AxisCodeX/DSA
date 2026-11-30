


def ceil_and_floor(arr,target):
    low = 0
    high = len(arr) - 1
    fl =- 1
    cl = -1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] <= target:
            fl =  mid
            low = mid + 1
        else:
            high = mid - 1


    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) //2

        if arr[mid] >= target:
            cl = mid
            high = mid - 1
        else:
            low = mid + 1

    return (fl,cl)




def ceil_and_floor(arr,target):
    low = 0
    high = len(arr) -1

    fl = -1
    cl = -1

    while low <= high:
        mid = (low + high)


        if arr[mid] == target:
            return (mid,mid)
        elif arr[mid] > target:
            cl = mid
            high = mid - 1
        else:
            fl = mid
            low = mid +1

    return (fl , cl)






arr = [3,4,4,4,8,9,9,10,12,12,14,15]

t = ceil_and_floor(arr,11)
print(t)
