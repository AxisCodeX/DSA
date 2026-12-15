


def generate_sequence(arr,target):
    res =[]

    def split(index,current,acc):
        if index == len(arr):
            if acc == target:
                res.append(current.copy())
            return
        acc += arr[index]
        current.append(arr[index])

        split(index + 1 ,current,acc)

        current.pop()
        acc -= arr[index]

        split(index + 1 ,current,acc)

    split(0,[],0)
    return res




arr = [5,9,3,4,1]
target = 4
subsequence = generate_sequence(arr,target)
print(subsequence)
