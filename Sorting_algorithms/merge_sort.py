


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    d = len(arr)//2

    left = arr[:d]
    right = arr[d : ]

    left=merge_sort(left)
    right=merge_sort(right)


    res = sort(left,right)

    return res


def sort(arr1,arr2):
    i = 0
    j = 0
    res=[]
    while i < len(arr1) and j < len(arr2):

        if arr1[i] <= arr2[j]:
            res.append(arr1[i])
            i +=1
        else:
            res.append(arr2[j])
            j +=1
    if i < len(arr1):
        res.extend(arr1[i:])
    if j < len(arr2):
        res.extend(arr2[j:])
    return res

arr = [2,3,7,8,6,1,0]
left = [1,2,3,4]
right = [2,4,6,7]
res = merge_sort(arr)
print(res)
