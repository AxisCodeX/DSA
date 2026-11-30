

def sort(arr,low,high):

    if low < high:
        pivot_idx = partition(arr,low,high)
        sort(arr,low=pivot_idx+1,high=high)
        sort(arr,low=low,high=pivot_idx-1)
    return

def partition(arr,low,high):
    l=low
    r=high
    pivot=arr[low]

    while l <= r:
        while l <= r and arr[l] <= pivot:
            l+=1
        while l <= r and arr[r] > pivot:
            r-=1

        if l < r:
            arr[l],arr[r] = arr[r],arr[l]
            r -= 1
            l += 1
    arr[r],arr[low] = arr[low],arr[r]
    return r
arr=[6,4,8,5,1,7]
r = sort(arr,0,len(arr) -1)
print(r)
print(arr)
