

def Sum4(arr,target):
    arr = sorted(arr)
    res = []
    for i in range(len(arr)-3):
        print("target : ", target)
        print("i : ", arr[i])
        print("\n")
        if i > 0 and arr[i-1]==arr[i]:
            continue

        smallest = arr[i] + arr[j] + arr[j+1] + arr[j+1]
        largest = arr[i] + arr[j] + arr[-1] + arr[-2]

        if smallest > target:
            break
        if largest < target:
            continue
        for j in range(i+1,len(arr)-2):
            if j > i+1 and arr[j] == arr[j-1]:
                continue
            smallest = arr[i] + arr[j] + arr[j+1] + arr[j+1]
            largest = arr[i] + arr[j] + arr[-1] + arr[-2]

            if smallest > target:
                break
            if largest < target:
                continue

            k = target - arr[j] - arr[i]
            print("i : ", arr[i])
            print("j : ", arr[j])
            print("new_target : ", k)
            print("\n")
            l = j+1
            r = len(arr) - 1
            while l < r:
                print("l  :", arr[l])
                print("r : ", arr[r])
                print("\n")
                if arr[l] + arr[r] == k:
                    print("appending element : ")
                    print("\n")
                    s = [arr[i],arr[j],arr[l],arr[r]]
                    res.append(s)
                    l+=1
                    r-=1
                    while l < r and arr[l-1] == arr[l]:
                        l+=1
                    while l < r and arr[r] == arr[r+1]:
                        r-=1
                elif arr[l] + arr[r] <k:
                    l+=1
                else:
                    r-=1
    return res



arr = [-5,-4,-3,-2,-1,0,0,1,2,3,4,5]
target = 0
res = Sum4(arr,target)
print(res)
