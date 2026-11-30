

def sort(arr):

    for i in range(len(arr)):
        min_idx = i
        for j in range(i+1 , len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[min_idx],arr[i] = arr[min_idx],arr[i]




arr = [4,3,2,1,9,6,7]
sort(arr)
print(arr)
