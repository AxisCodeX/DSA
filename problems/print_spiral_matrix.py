import numpy as np
def row_iter(r,s,e,arr):
    res = []
    for j in range(s,e):
        res.append(arr[r][j])
    return res

def col_iter(c,s,e,arr):
    res = []
    for j in range(s,e):
        res.append(arr[j][c])
    return res


def col_reverse_iter(c , s, e, arr):
    res = []
    for j in range(s,e,-1):
        res.append(arr[j][c])
    return res


def row_reverse_iter(r,s,e,arr):
    res = []
    for j in range(s,e,-1):
        res.append(arr[r][j])
    return res


def spiral(arr):
    start = 0
    end = len(arr)
    res= []
    r = 0
    c = len(arr) - 1
    r_i = 0
    r_r = 1
    c_r = 1
    c_i = 1
    count = 0

    while True:
        if r_i == 0:

            r = start
            part = row_iter(r ,start , end - 1 ,arr)

            res.extend(part)
            r_i = 1
            c_i =0
        elif r_r == 0:

            r = end - 1
            part = row_reverse_iter(r , end - 2 , start  - 1 , arr)
            res.extend(part)
            r_r = 1
            c_r = 0
        elif c_i == 0:

            c = end - 1
            part = col_iter(c , start , end , arr)
            res.extend(part)
            c_i = 1
            r_r = 0
        elif c_r == 0:

            c = start
            part = col_reverse_iter(c , end - 2 , start , arr)
            res.extend(part)
            c_r = 1
            r_i = 0
            start += 1
            end -= 1
        count += 1
        if count >= (len(arr) ** 2 // 2) + 2:
            break





    return res






# arr = np.arange(1,5).reshape((2,2))
# arr = np.arange(1,10).reshape((3,3))
# arr = np.arange(1,17).reshape((4,4))
# arr = np.arange(1,26).reshape((5,5))
# arr = np.arange(1,37).reshape((6,6))
arr = np.arange(1,50).reshape((7,7))

for el in arr:
    print(el)


res = spiral(arr)
print(res)
