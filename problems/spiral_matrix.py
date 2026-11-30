import numpy as np


def spiral(arr):

    top = 0
    bottom = len(arr)
    left = 0
    right = len(arr[0])
    n = len(arr) * len(arr[0])
    print("n: ", n)
    count = 0
    res = []
    while bottom > top and right > left:

        r = top
        for j in range(left , right):
            res.append(arr[r][j])

        print("row traverse finished")
        print(res)

        top += 1

        c = right -1
        for j in range(top , bottom):
            res.append(arr[j][c])

        print("column traverse finished")
        print(res)

        right -= 1
        if top < bottom:
            r = bottom - 1
            for j in range(right - 1 ,left-1,-1):
                res.append(arr[r][j])
            print("row reverse traverse finished")
            print(res)
            bottom -=1

        if left < right :
            c = left
            for j in range(bottom- 1 , top - 1 , -1):
                res.append(arr[j][c])
            left += 1
            print("column reverse traverse finished")
            print(res)


        print("length : ", len(res))

    return res








arr = np.arange(5).reshape((5,1))
for el in arr:
    print(el)
print("\n")
res = spiral(arr)
print(res)
print(len(res), len(set(res)))
