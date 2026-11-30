


def sort(arr):
    for i in range(1,len(arr)):
        if arr[i] < arr[i - 1]:
            key = arr[i]
            for j in range(i-1,-2,-1):
                if arr[j] > key:
                    arr[j + 1] = arr[j]
                elif arr[j] <= key:
                    arr[j+1] = key
                    break
                if j == -1:
                    arr[0] = key




arr = [8,7,6,3,2,1]
sort(arr)
print(arr)
