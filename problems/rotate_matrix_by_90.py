

def transpose(arr):
    i = 0
    j = 0
    n = len(arr)
    # print("original arr")
    # for el in arr:
    #     print(el , "\n")
    row_count = 0
    while True:
        # print(i)
        # print(j)
        if j >= n:
            i += 1
            j = i
            row_count += 1


        if row_count >= len(arr):
            break
        arr[i][j],arr[j][i] = arr[j][i] , arr[i][j]
        # for el in arr:
        #     print(el , "\n")

        j += 1

def rotate_arr(arr):
    arr.reverse()
    transpose(arr)










arr = [
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],
    [13,14,15,16]
]
rotate_arr(arr)

for el in arr:
    print(el , "\n")
