
from Double_Linked_list import Double_Linked_List


# def find_pairs(dll,target):
#     seen = set()
#     res = []
#     cur = dll.head

#     while cur:
#         seen.add(cur.val)
#         cur = cur.next


#     cur = dll.head

#     while cur:
#         t = target - cur.val

#         if t in seen and t!= cur.val:
#             res.append([cur.val , t])
#             seen.discard(cur.val)
#         cur = cur.next

#     return res



def find_pairs(dll,target):
    res = []
    tail = dll.head

    while tail.next:
        tail = tail.next


    front = dll.head

    while front != tail and front.prev != tail::
        s = front.val + tail.val

        if s == target:
            res.append([front.val , tail.val])
            front = front.next
            tail = tail.prev

        elif s < target:
            front = front.next
        else:
            tail = tail.prev
        print("i")
    return res





dll = Double_Linked_List()
dll.add_elements([1,2,3,4,5,6,7])
print(dll)
pairs = find_pairs(dll,target = 7)
print(pairs)
