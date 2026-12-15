

def generate_sub_sequence(arr):

    res = []

    def split(index,current):
        if index == len(arr):
            res.append(current)
            return
        print("current : ",current)
        print("index:",index)
        left_half = current.copy()
        left_half.append(arr[index])
        right_half = current
        print("left_half : ",left_half)
        print("right_half :",right_half)
        print("\n")
        left = split(index + 1 , left_half)
        right = split(index + 1, right_half)
        print("index:",index)
        print("left : ", left)
        print("right : ", right)
        print("\n")



        return


    split(0,[])
    return res



def generate_sub_sequence(nums):
    result = []
    def solve(index,current):
        if index >= len(nums):
            result.append(current.copy())
            return

        current.append(nums[index])
        solve(index + 1 , current)
        current.pop()
        solve(index + 1 , current)

    solve(0,[])
    return result


arr = [1,2,3,4]
subsequences = generate_sub_sequence(arr)
print(subsequences)
print(len(subsequences))
