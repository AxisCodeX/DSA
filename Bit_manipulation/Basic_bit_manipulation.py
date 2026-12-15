

## swaping two numbers

a = 5
b = 10

a = a^b
b = a^b
a = a^b
# print(b)
# print(a)


## Checking if ith bit is set
a = 13
i = 2

c = 1 << i

if (a & c):
    print(True)
else:
    print(False)



d = 12
i = 2

c = d >> i
if (c & 1):
    print(True)
else:
    print(False)



## setting ith bit

a = 13
i = 1
c = 1 << i

d = a | c
print(d)


## clearning the ith bit

a = 13
i = 1

c = ~(1 << i)

d = a & c

## toggle the ith bit

a = 13
i = 1

c = 1 << i


d = a ^ c


## remove the last set bit from right most

a  = 40
b = a - 1

c = (a & b)

## check if power of 2

a = 16
b =a -1

c = True if (a & b == 0) else False
