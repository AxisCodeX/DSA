


def cycle(head):


    slow = head
    fast = head

    while fast and fast.next.next:

        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            slow = head
            break

    while fast and fast.next:
        slow = slow.next
        fast = fast.next

        if slow == fast:
            return slow
