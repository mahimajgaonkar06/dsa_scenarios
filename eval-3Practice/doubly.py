class Node:
    def __init__(self,val):
        self.data=val
        self.next=None
        self.prev=None

class DLL():
    def __init__(self):
        self.head=None

    def insert_beg(self,new_node):
        new_node.next=self.head
        self.head=new_node
        

    def insert_end(self,new_node):
        if self.head==None:
            self.head=new_node

        else:
            temp=self.head
            while temp.next!=None:
                temp=temp.next
            temp.next=new_node
            new_node.next=prev

    def insert_pos(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node

        else:
            temp=self.head
            i=1

            while(i!=pos-1):
                new_node.next=temp.next
                new_node.prev=temp
                temp.next.prev=new_node
                temp.next=new_node
    def del_first(self):
        if self.head==None:
            print("empty")
        else:
            self.head=self.head.next
            self.head.prev=None

    def del_last(self):
        if self.head==None:
            print("empty")
        else:
            temp=self.head
            while temp.next.next!=None:
                temp=temp.next
            temp.next=None
