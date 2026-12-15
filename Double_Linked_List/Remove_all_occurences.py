from Double_Linked_list import Double_Linked_List


def remove_keys(dll,key):
    head = dll.head



    cur = head
    while cur :
        nxt = cur.next
        if cur.val == key :
            if cur.prev:
                cur.prev.next = cur.next
            else:
                dll.head = cur.next
                if dll.head:
                    dll.head.prev = None
            if cur.next:
                cur.next.prev = cur.prev
        cur = nxt
        print("i")





dll = Double_Linked_List()

dll.add_elements([1,2,1])
remove_keys(dll,key = 2)
print(dll)

