from LinkedList import LinkedList




def loop_length(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            break
    count = 0
    while slow and slow.next:
        slow = slow.next
        count += 1
        if slow == fast:
            return count

    return None
