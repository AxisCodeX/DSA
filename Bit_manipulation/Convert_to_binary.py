


def Convert2Binary(num):
    b=""
    while num >1:
        r = num % 2
        num = num // 2
        b += f"{r}"
    b = f"{num}" + b

    return b


def ConvertB2Decimal(binary):
    n = len(binary) -1
    num = 0
    for el in binary:
        num += int(el)* (2**n)
        n-=1

    return num

num = "1010"
dec = ConvertB2Decimal(num)
print(dec)
