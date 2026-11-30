
def upper(arr,target,low,high):
    print("\n")
    print("upper")
    l = -1
    while low <= high:


        mid = (low + high)//2
        print("mid : ", mid)
        l = mid
        if arr[mid] <= target:
            low = mid +1
        else:

            high = mid -1
    return l


def search(arr,target):

    low = 0
    high = len(arr) -1


    while low <= high:
        mid = (low + high)//2




        print("low before : ", low)
        if  arr[low] == arr[high] and high - low > 1:
            while low < len(arr) -1 and arr[low] == arr[low + 1] :
                low += 1
            low += 1
            while low < high and arr[high ] == arr[high -1]:
                high -= 1
            mid = (low + high)//2

        print("low : ", (low,arr[low]))
        print("high  : ", (high , arr[high]))
        print("mid: ", (mid , arr[mid]))
        print("\n")
        if low >= len(arr):
            return False

        if arr[mid] == target or arr[low] == target or arr[high] == target:
            return True

        if arr[low] > arr[mid]:
            if target > arr[mid] and target <= arr[high]:
                low = mid + 1
            else:
                high = mid -1
        else:

            if target > arr[mid] or target < arr[low]:
                low = mid + 1
            else:
                high = mid -1
    return False







arr = [0,0,0]
target = 1


t = search(arr , target)
print(t)
