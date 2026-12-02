
class Node:
    def __init__(self,val):
        self.data=val
        self.next=None


class cirQueue:
    def __init__(self):
        self.rear=None
        self.front=None
    
    def enqueue(self,new_node):
        if self.rear:
            # if node is present in queue the the last node is linked
            #  to the new node at rear because queue and rear is updated to the newnode

            self.rear.next=new_node
            self.rear=new_node
        else:
            # if queue is empty then rear and front will prim point to same node
            self.rear=self.front=new_node
            # this will connect rear to front making it circular
        self.rear.next=self.front


        # incomplete