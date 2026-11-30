

def rearange(arr):
    p = 0
    n = 0
    print(arr)
    while p < len(arr) and n < len(arr):
        while p < len(arr) and arr[p] < 0 :
            p+=1

        print("p: " , p)
        while n < len(arr) and arr[n] > 0:
            n +=1
        print("n:",n)
        if p < len(arr) and  p-1 == n :
            print("yo")
            arr[p],arr[n] = arr[n],arr[p]
            p+=1
            n=p
        elif p+1 < len(arr) and n < len(arr):
            arr[p + 1],arr[n] = arr[n],arr[p+1]
            p+=1
            n+=1
        else:
            p+=1
            n+=1
        print("arr : ", arr)
        print("\n")







def rearange(arr):
    res = [0]*len(arr)
    p = 0
    n = 1
    for i in range(len(arr)):
        if arr[i] >= 0:
            res[p] = arr[i]
            p+=2
        else:
            res[n] = arr[i]
            n+=2


    return res







arr =  [1, 2, 3, -4, -5]
#[1, -4, 2, -5, 3]
res = rearange(arr)
print(res)
