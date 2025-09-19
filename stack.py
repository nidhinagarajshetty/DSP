class Stack:
    def __init__(self):
        self.stack=[]

    def push(self,item):
        self.stack.append(item)
        print(f"Pushed{item}")

    def pop(self):
        if self.is__empty():
            return "Stack is empty"
        return f"popped {self.stack.pop()}"
    
    def peek(self):
        if self.is__empty():
            return "Stcak is empty"
        return f"top: {self.stack[-1]}"
    
    def is__empty(self):
        return len(self.stack)==0
    
    def size(self):
        return len(self.stack)
    
    def evenindex_position(self):
        print ("stack even index:", self.stack[::2])
                
s=Stack()
s.push(int(input("enter a item")))
s.push(int(input("enter a item")))
s.push(int(input("enter a item")))
s.push(int(input("enter a number")))
s.push(int(input("enter a number")))
s.push(50)
print(s.peek())
s.evenindex_position()




    

