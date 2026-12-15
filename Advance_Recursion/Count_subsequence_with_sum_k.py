


def count_subsequence(arr,target):

    def split(index,acc):

        if index == len(arr):
            return 1 if acc == target else 0


        return split(index +1 , acc + arr[index]) + split(index + 1 , acc - arr[index])


    c = split(0,0)
    return c



arr = [5,4,9,1]
target = 19

count = count_subsequence(arr,target)
print(count)
