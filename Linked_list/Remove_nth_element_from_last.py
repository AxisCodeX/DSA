

def remove_from_end(head,n):
    f = head
    l = head


    while n > 0 and l:
        l = l.next


    if l == None:
        return head.next

    while l and l.next:
        f = f.next
        l = l.next


    f.next = f.next.next
    return head
