from Double_Linked_list import Double_Linked_List

def reverse(dll):

    head = dll.head
    cur = head
    n = 1
    prev = None
    while cur:
        nxt = cur.next
        cur.next = prev
        cur.prev = next
        prev = cur
        cur = nxt
    dll.head = prev
    print(dll)


head= Double_Linked_List()

head.add_elements([1,2,3,4,5,6])

reverse(head)
