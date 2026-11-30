


def make_row_zeros(arr):
    for i in range(len(arr)):
        arr[i] = 0
    print("made zeros " )
    print(arr)


def make_column_zeros(arr,c):
    for r in range(len(arr)):
        arr[r][c] = 0



def set_zero(mat):
    zero_positions = []
    for r in range(len(mat)):
        for c in range(len(mat[0])):
            if mat[r][c] == 0:
                zero_positions.append([r,c])
    for z_p in zero_positions:
        r,c = z_p
        make_row_zeros(mat[r])
        make_column_zeros(mat , c)


def set_zero(mat):
    rows = set()
    columns = set()

    for r in range(len(mat)):
        for c in range(len(mat[0])):
            if mat[r][c] == 0:
                   rows.add(r)
                columns.add(c)

    for r in range(len(mat)):
        for c  in range(len(mat[0])):
            if r in rows or c  in columns:
                mat[r][c] = 0


arr = [[7,9,2,3],
        [20,8,0,10],
        [29,0,-10,5],
        [4,14,6,7]]

set_zero(arr)
for r in range(len(arr)):
    print(arr[r],"\n")
