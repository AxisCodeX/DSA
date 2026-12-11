

def cycle(ll):
    if not ll:
        return False

    slow = ll
    fast = ll.next

    while fast and fast.next:
        fast = fast.next.next
        slow = slow.next


        if fast == slow:
            return True
    return False
