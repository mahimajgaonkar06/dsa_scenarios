class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class CLL:
    def __init__(self):
        self.head=None

    def insert_beg(self,new_node):
        if self.head==None:
            self.head=new_node
            new_node.next=self.head

        else:
            temp=self.head
            while temp.next!=self.head:
                temp=temp.next
            new.next=self.head
            temp.next=new_node
            self.head=new_node

    def insert_end(self,new_node):
        if self.head==None:
            self.head=new_node
            new_node.next=self.head

        else:
            temp=self.head
            while temp.next!=self.head:
                temp=temp.next
            new_node.next=self.head
            temp.next=new_node
            
    def insert_pos(self,pos):
        if pos==1:
            new_node.next=self.head
            self.head=new_node
        else:
            i=1
            temp=self.head
            while (i!=pos-1):
                temp=temp.next
                i+=1
            
            new_node.next=temp.next
            temp.next=new_node

    




