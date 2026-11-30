


def search(arr,target):
    low = 0
    high = len(arr) -1



    while low <= high:


        mid = (low + high)//2
        print("mid : ",arr[mid])
        print("high", high,arr[high])
        print("low : ",low, arr[low])
        print("\n")
        if arr[mid] == target or arr[low] == target or arr[high]== target:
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

    return -1









def reverse(arr,low , high):
    while low < high:
        arr[low],arr[high] =arr[high],arr[low]
        low += 1
        high -= 1




def rotate(arr,k):
    n = k % len(arr)
    reverse(arr , 0 , len(arr) - 1)
    reverse(arr , n , len(arr) - 1)
    reverse(arr , 0 , n - 1 )










arr = [1,1,1,1,1,1,1,1,1,1,1,1,1,2,1,1,1,1,1]
target = 2

t = search(arr , target)
print(t)
# for i in range(len(arr)):
#     rotate(arr , i)
#     print("searching in : ", arr)
#     for el in arr:
#         t = search(arr , el)
#         print("searching : ",el)
#         print("found at : ", t)
#         print("\n")
#     arr = [11,15,20,1,4,5,6,8,9,10]
