

def generate_combination(arr,target):
    arr = sorted(arr)

    res = []
    dup = []
    def solve(index , current , S):
        nonlocal dup
        if S == target:
            if dup == current:
                return
            res.append(current[:])
            dup = current[:]


        if index >= len(arr):
            return




        current.append(arr[index])
        solve(index + 1  , current , S + arr[index])
        current.pop()

        solve(index + 1 , current , S)

    solve(0 , [],0)
    return res




arr = [1,1,1,2]
target = 3
comb = generate_combination(arr,target)
print(comb)
