
def Sum3(arr):
    hash_map = dict()
    res = []
    for i in range(len(arr)):
        for j in range(i+1 , len(arr)):
            for k in range(j+1,len(arr) ):
                if arr[i] + arr[j] + arr[k] == 0 :
                    res.append([arr[i],arr[j],arr[k]])
    return res

def Sum3(arr):
    if len(arr) < 3:
        return []
    hash_map = dict()
    res = []
    for i in range(len(arr)):
        for j in range(i+1 , len(arr)):
            hash_map[arr[i]+arr[j]] = [i,j]


    for k in range(2,len(arr)):
        if -arr[k] in hash_map:
            i,j = hash_map[-arr[k]]
            if i != j and j != k and i != k :
                res.append([arr[i] , arr[j] , arr[k]])
    return res


def Sum3(arr):
    hash_map = dict()
    for i in range(len(arr)):
        hash_map[arr[i]] = i

    res = set()
    for j in range(len(arr)):
        for k in range(j+1 , len(arr)):
            if -(arr[j] + arr[k]) in hash_map:
                i = hash_map[-(arr[j]+arr[k])]
                if i!= j and j!= k and i != k:
                    least = min(arr[i],arr[j],arr[k])
                    greatest = max(arr[i],arr[j],arr[k])
                    med = -(least + greatest)
                    s= [least,med,greatest]
                    res.add(tuple(s))
    return list(res)


def Sum3(arr):
    arr.sort()
    res = []
    for i in range(len(arr)):

        target = arr[i]
        l = i+1
        r = len(arr) - 1
        while l>=0 and r<len(arr):
            if arr[l] + arr[r] == -target :
                res.append((arr[i],arr[l],arr[r]))
                l+=1
                r-=1
                while l < r and arr[l] == arr[l-1]:
                    l+=1
                while l< r and arr[r] == arr[r+1]:
                    r-=1
            elif arr[l] + arr[r] < -target:
                l+=1
            else:
                r-=1
    return res












arr = [0,0,0,0]
res = Sum3(arr)
print(res)
