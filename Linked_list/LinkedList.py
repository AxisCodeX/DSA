



class LinkedList:
    def __init__(self,val,nxt=None):
        self.val = val
        self.next = nxt
        self.cycle = False


    def add_element(self,arr,cycle=None):
        self.cycle = True if cycle else False
        cur = head
        for el in arr:
            cur.next = LinkedList(el)
            cur = cur.next


    def __str__(self):
        cur = head
        ll=""
        while cur:
            ll+=f"{cur.val}->"
            cur = cur.next
        ll+="None"
        return ll






if __name__ == "__main__":
    head = LinkedList(6)
    head.add_element([5,7])
    head.next.next.next = head
    print(head)




