class node:
    def __init__(self,data):
        self.data = data
        self.next = None
class CircularLinkedList:
    def __init__(self):
        self.head=None

    def insert_begin(self,value):
        new_node = node(value)
        if self.head is None:
            new_node.next = new_node
            self.head = new_node
        else:
            temp=self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = new_node
            new_node.next = self.head
            self.head = new_node
            print (f"{value}inserted at the beginning")

    def delete__begin(self):
        if self.head is None:
            print("List is empty")
            return
        if self.head.next == self.head:
            print("Deleted:", self.head.data)
            self.head = None
            return
        last = self.head
        while last.next != self.head:
            last = last.next
        print("Deleted:", self.head.data)
        last.next = self.head.next
        self.head = self.head.next
print("After inserting at the beginning:")

cll=CircularLinkedList()
cll.insert_begin(10)
cll.insert_begin(20)
cll.delete__begin()
cll.delete__begin()