'''class Node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None

class DoublyLinkedlist:
    def __init__(self):
        self.head=None

    def insert_at_start(self,data):
        new_node = Node(data)
        new_node.next=self.head
        if self.head:
            self.head.prev=new_node
        self.head=new_node

    def insert_at_end(self,data):                                    #double linked list
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_node
            new_node.prev=temp

    def display(self):
        temp=self.head
        while temp:
            print(temp.data,end="<->")
            temp=temp.next
        print("None")

    def delete_at_start(self):
        if self.head is None:
            print("List is empty,cannot delete.")
        else:
            self.head=self.head.next
            if self.head:
                self.head.prev=None

    def delete_at_end(self):
        if self.head is None:
            print("List is empty,cannot delete.")
        elif self.head.next is None:
            self.head=None
        else:
            temp = self.head
            while temp.next:
                temp=temp.next
            temp.prev.next=None

obj=DoublyLinkedlist()
obj.insert_at_start(12)
obj.insert_at_end(10)
obj.insert_at_start(5)
obj.insert_at_end(15)
obj.insert_at_start(1)
print("Doubly Linkled List:")
obj.display()
obj.delete_at_start()
print("Afetr deleting at start:")
obj.display()
obj.delete_at_end()
print("After deleting at end:")
obj.display()'''


class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class Stack:
    def __init__(self):
        self.top=None

    def is_empty(self):
        return self.top is None
    
    def push(self,data):
        new_node=Node(data)
        new_node.next=self.top
        self.top=new_node

    def pop(self):
        if self.is_empty():
            print("Stack Underflow")
            return None
        popped_data=self.top.data
        self.top=self.top.next
        return popped_data
    
    def peek(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        return self.top.data
    
    def display(self):
        if self.is_empty():
            print("Stack is empty")
            return
        current=self.top
        while current:
            print(current.data,end=' >-')
            current = current.next
        print("None")

stack=Stack()
stack.push(10)
stack.push(20)
stack.push(30)
stack.display()
print("Top element:",stack.peek())
print("popped element:",stack.pop())
stack.display()
print("Is stack empty?:",stack.is_empty())
