


def two_sum(arr,target):
   for i in range(len(arr)):
        for j in range(i+1 , len(arr)):
            s = arr[i] + arr[j]
            if s == target:
                return (i,j)


def two_sum(arr,target):
    hash_map = dict()
    for idx,num in enumerate(arr):
        hash_map[num] = idx
        diff = target - num
        partner = hash_map.get(diff , "Not_found")
        if partner != "Not_found":
            return [idx , partner]


arr = [5,9,1,2,4,15,6,3]
t= two_sum(arr , 13)
print(t)
