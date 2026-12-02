class Node:
    def __init__(self,val):
        self.data=val
        self.prev=None
        self.next=None

class Doubly:
    def __init__(self):
        self.head=None

    def create(self,new_node):

        if self.head==None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
    
            new.node.prev=temp   
            temp.next=new_node

    def insert(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node