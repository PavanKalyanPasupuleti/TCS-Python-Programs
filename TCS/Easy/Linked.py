class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None
    def add(self,data):
        new_node=Node(data)
        if self.head==None:
            self.head=new_node
        else:                
            temp=self.head
            while temp.next!=None:
                temp=temp.next
            temp.next=new_node
    def insertbeg(self,data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node
    def display(self):
        temp=self.head
        if temp!=None:
            while temp.next!=None:
                print(temp.data)
                temp=temp.next
            print(temp.data)
node1=Node(1)
node2=Node(2)
list=LinkedList()
list.add(node1)
list.add(node2)
list.display()