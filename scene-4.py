# A multiplayer game maintains player IDs using a Circular Singly Linked List. After the last player, the turn goes back to the first player.

# Player IDs:

# 101, 102, 103, 104, 105
# Requirements:
# 1. Add a new player.
# 2. Insert a player at the beginning.
# 3. Insert a player at the end.
# 4. Insert a player at a specified position.
# 5. Remove the first player.
# 6. Remove the last player.
# 7. Remove a player using Player ID.
# 8. Search for a particular player.
# 9. Display all players exactly once.
# 10. Count the total number of players.


class Node:
    def __init__(self,id):
        self.data=id
        self.next=None


class CLL:
    def __init__(self):
        self.head=None

    def add_player(self,new_node):
        new_node=Node(id)

        if self.head==None:
            self.head=new_node
            new_node.next=self.head
        else:
            temp=self.head
            while temp.next!=self.head:
                temp=temp.next
            temp.next=new_node
            new_node.next=self.head

    def at_beg(self,new_node):
        if self.head==None:
            self.head=new_node
            new_node.next=self.head
        else:
            temp=self.head
            while temp.next!=self.head:
                temp=temp.next
            
            new_node.next=self.head
            self.head=new_node
            temp.next=new_node

    def at_end(self,new_node):
        if self.head==None:
            self.head=new_node
            new_node.next=self.head
        else:
            temp=self.head
            while temp.next!=self.head:
                temp=temp.next
            temp.next=new_node
            new_node.next=self.head


    def at_pos(self,new_node,pos):
        if pos==1:
            self.head=at_beg(new_node)
        else:
            temp=self.head
            i=1
            while i!=pos-1:
                temp=temp.next
                i+=1
            new_node.next=temp.next
            temp.next=new_node

