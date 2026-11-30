


def count_occurences(arr,target,low , high):
    count = 0

    if low > high:
        return count

    mid = (low + high)//2

    if arr[mid] == target:
        count +=1
        count += count_occurences(arr,target , mid + 1 , high)
        count += count_occurences(arr , target, low , mid -1)
    elif arr[mid] < target:
        count += count_occurences(arr , target , mid + 1 , high)
    else:
        count += count_occurences(arr , target , low , mid -1)


    return count


def count_occurences(arr ,target):



    def first(arr,target):
        low = 0
        high = len(arr) -1
        f = -1

        while low <= high:
            mid = (low + high)//2

            if arr[mid] == target:
                f = mid
                high = mid - 1
            elif arr[mid] < target:
                low = mid + 1
            else :
                high = mid - 1
        return f


    def last(arr,target):
        low = 0
        high = len(arr) -1
        l = -1

        while low <= high:
            mid = (low + high)//2

            if arr[mid] == target:
                l = mid
                low = mid + 1
            elif arr[mid] < target:
                low = mid + 1
            else :
                high = mid - 1
        return l

    f = first(arr,target)
    l = last(arr,target)
    print(f,l)
    return l - f + 1 if l-f != 0 else 0






arr = [1,2,3,3,3,3,3,5,6,8,9,9,10]
target= 20
c = count_occurences(arr ,target)
print(c)
