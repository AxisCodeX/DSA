


def min_bits_flip(start , goal):

    i = 0
    count = 0

    while start != goal:
        a = 1 << i

        g_set = 1 if (goal & a) else 0
        s_set = 1 if(start & a) else 0

        if (g_set != s_set):
            start = start ^ a
            count +=1
        i+=1
    return count


def min_bits_flip(start,goal):
    pass
