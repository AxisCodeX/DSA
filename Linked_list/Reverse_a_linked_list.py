

def reverse(ll):

    cur = ll
    prev = None
    while cur:

        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    return prev
