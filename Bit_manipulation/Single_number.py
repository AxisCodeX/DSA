

def single_number(arr):
    v = 0
    for el in arr:
        v ^= el
    return v
