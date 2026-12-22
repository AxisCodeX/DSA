


def generate_combinations(arr,target):
    res = []
    def solve(index ,current , S):
        if S > target:
            return
        if index == len(arr):
            if S == target:
                res.append(current.copy())
            return


        current.append(arr[index])
        solve(index , current , S + arr[index])

        current.pop()

        solve(index + 1 , current ,S )




    solve(0,[],0)
    return res



arr = [2,3,6,7]
target = 8

combinations = generate_combinations(arr , target)
print(combinations)
