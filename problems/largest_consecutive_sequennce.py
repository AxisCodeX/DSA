

def largest_sequence(arr):
    largest_seq = 1

    for el in arr:
        count = 1
        n = el + 1
        while n in arr:
            count +=1
            n +=1

        largest_seq = max(largest_seq , count)

    return largest_seq


def largest_sequence(arr):
    arr = sorted(arr)
    largest_seq = 0
    hash_map = dict()

    for el in arr:
        hash_map[el] = 1
        n = el
        count = 0
        while n in hash_map:
            print("n : ",n)
            count +=1
            largest_seq = max(largest_seq , count)
            n -=1
        print("\n")
    return largest_seq


def largest_sequence(arr):
    arr  = sorted(arr)
    largest_seq = 0

    hash_map = dict()

    for el in arr:
        hash_map[el] = hash_map.get(el , 1)
        if el - 1 in hash_map:
            hash_map[el] += hash_map.get(el - 1, 0)
            hash_map[el - 1] = 0
        largest_seq = max(largest_seq , hash_map[el])

        print(hash_map)
    return largest_seq



def largest_sequence(arr):
    seen = set()
    largest_seq = 0
    for el in arr:
        seen.add(el)


    for el in seen:
        if el - 1 not in seen:
            count = 0
            n = el
            while n in seen:
                count += 1
                n += 1
                largest_seq = max(largest_seq , count)

    return largest_seq




arr = [1,0,1,2]
t = largest_sequence(arr)
print(t)
