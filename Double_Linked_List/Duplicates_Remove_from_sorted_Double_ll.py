from Double_Linked_list import Double_Linked_List


def remove_duplicates(dll):

    cur = dll.head

    while cur:
        nxt = cur.next
        if cur.prev:
            prev = cur.prev
            if cur.val == prev.val:
                prev.next = cur.next
                if cur.next:
                    cur.next.prev = prev

        cur = nxt



dll = Double_Linked_List()
dll.add_elements([1,1,2,3,3,4,4,5,6,7,7])
remove_duplicates(dll)
print(dll)
