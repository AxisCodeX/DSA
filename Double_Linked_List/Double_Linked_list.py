
class Node:
    def __init__(self,val,prev=None,nxt=None):
        self.val = val
        self.next = nxt
        self.prev = prev

    def __str__(self):
        return f"{self.val}"





class Double_Linked_List:
    def __init__(self,head=None):
        self.head = Node(val=head) if head else None


    def add_elements(self,arr):
        n = 0
        if not self.head:
            new_node = Node(arr[0])
            self.head = new_node
            n = 1


        cur = self.head
        while n <len(arr):
            new_node = Node(arr[n])
            cur.next = new_node
            new_node.prev = cur
            cur = cur.next
            n+=1



    def insert_at_head(self,val):
        new_node = Node(val)

        if self.head == None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

    def append(self,val):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
        else:
            cur = self.head
            while cur and cur.next:
                cur = cur.next
            cur.next = new_node
            new_node.prev = cur

    def insert_at(self,val,pos):
        if pos ==0:
            self.insert_at_head(val)
            return
        if not self.head and pos >0:
            raise IndexError("no head")
        n = 1
        cur = self.head
        new_node = Node(val)
        while cur.next and n <= pos:
            cur = cur.next
            n+=1
        print("n : ", n)
        print("cur:",cur)
        if cur and n==pos:
            new_node.next = cur.next
            new_node.prev = cur
            cur.next = new_node
        else:
            raise IndexError("IndexError")



    def __str__(self):
        if not self.head:
            return "None"
        ll = "None<-"

        cur = self.head
        while cur:
            ll+= f"{cur.val}<->"
            cur = cur.next

        ll = ll.rstrip("<->") + "->None"
        return ll




if __name__ == "__main__":
    dll = Double_Linked_List(6)
    dll.add_elements([7,8,9,10])
    print(dll)
