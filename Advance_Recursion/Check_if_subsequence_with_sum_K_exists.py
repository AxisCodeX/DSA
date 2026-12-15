

def subsequence_exists(arr,target):


    def split(index,acc):
        if acc == target:
            return True
        if index == len(arr):
            return False
        acc += arr[index]
        return split(index + 1 , acc) or split(index +1 ,acc - arr[index])
    return split(0,0)


arr = [5,9,1,4]
target = 19
exists = subsequence_exists(arr,target)
print(exists)
