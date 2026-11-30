

def sort(arr):
    r = len(arr) - 1
    while True:
        swapped = False
        for i in range(r):
            if arr[i+1] < arr[i]:
                arr[i],arr[i+1] = arr[i+1],arr[i]
                swapped = True
        r -=1

        if not swapped:
            break
        if r < 0:
            break






arr = [9,6,7,5,4,2,3,2,1]
sort(arr)
print(arr)
