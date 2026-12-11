


def find_min(arr):

        low = 0
        high = len(arr) -1

        while low <= high:
            mid = (low + high)//2




            if arr[mid]> arr[high]:
                low = mid + 1
            elif :
                high = mid

        return least






arr = [4,5,6,7,0,1,2]
t = find_min(arr)
print("min : ", t)
