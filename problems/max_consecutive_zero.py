

def max_consesutive_one(arr):
    i = 0
    count = 0
    p = 0
    for el in arr:
        if el  == 1:
            p+=1
        else:
            count = max(p,count)
            p = 0


    count = max(p , count)
    return count


arr = [0,1,1,0,1,1,1,0,0,0,1,1,1]
p = max_consesutive_one(arr)
print(p)
