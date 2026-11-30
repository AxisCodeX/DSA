


def f_and_l(arr,target):
    low = 0
    high = len(arr) - 1
    f = -1
    l = -1
    while low <= high:
        mid = (low + high)//2

        if arr[mid] < target:
            low = mid + 1
        elif arr[mid] > target:
            high = mid - 1
        else:
            f = mid
            l = mid
            print(f,l)
            while  f > 0   and arr[f] == arr[f - 1]:
                f -= 1
                print(f)
            while l < len(arr) -1  and arr[l] == arr[l+1]:
                l +=1

            return (f,l)
    return (f,l)



def f_and_l(arr,target):
    def lower(arr,target):
        low = 0
        high = len(arr) -1


        f = -1

        while low <= high:


            mid = (low + high) //2


            if arr[mid] >= target:
                f = mid
                high = mid - 1
            else:
                low = mid + 1

        return f

    def upper(arr,target):
        low = 0
        high = len(arr) - 1

        l = -1


        while low <= high:
            mid = (low + high)

            if arr[mid] <= target:
                l = mid
                low = mid + 1

            else:
                high = mid -1
        return l


    f = lower(arr,target)
    l = upper(arr , target)
    return (f,l)






arr = [1,2,3,3,3,3,3,7,8,9]
t = f_and_l(arr,3)
print(t)
