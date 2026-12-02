# A music application maintains songs using a Doubly Linked List. 
# Each node contains Song ID, Song Name and Duration.

# Requirements:
# 1. Add a new song at the beginning.
# 2. Add a new song at the end.
# 3. Insert a song at a specified position.
# 4. Delete the first song.
# 5. Delete the last song.
# 6. Delete a song using Song ID.
# 7. Search for a particular song.
# 8. Display songs in forward direction.
# 9. Display songs in backward direction.
# 10. Count the total number of songs.


class Node:
    def __init__(self,songId,name,dur):
        self.data=songId
        self.name=name
        self.dur=dur
        self.prev=None
        self.next=None

class DLL:
    def __init__(self):
        self.head=None

    def at_beg(self,new_node):
        if self.head==None:
            self.head=new_node
        else:
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node

    def at_end(self,new_node):
        if self.head==None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next!=None:
                temp=temp.next
            temp.next=new_node
            new_node.prev=temp

    def at_pos(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node
        else:
            i=1
            temp=self.head
            while i!=pos-1:
                temp=temp.next
                i+=1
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
        
    def del_spc(self,songId):
        if self.head==None:
            print("empty")
        else:
            temp=self.head
            while temp!=None:
                if temp.data==songId:
                    if temp==self.head:
                        self.head=temp.next
                        self.head.prev=None

                elif temp.next==None:
                    temp.prev.next=None
                else:
                    temp.prev.next=temp.next
                    temp.next.prev=temp.prev

                
            temp=temp.next
        print("song not found")

    def search(self,songId):
        if self.head==None:
            print("empty")
        else:
            temp=self.head
            while temp.data!=songId:
                temp=temp.next
            print("found the song: ",temp.name)
            return
        print("song not found")

    def forward(self):
        temp=self.head
        while temp!=None:
            print("forward: ","song name: ",temp.name,"duration: ",temp.dur)
            temp=temp.next

    def back(self):
        temp=self.head
        while temp.next!=None:
            temp=temp.next
        while temp!=None:
            print("backwards:   ","song name: ",temp.name,"duration: ",temp.dur)
            temp=temp.prev

    def count_song(self):
        count=0
        temp=self.head
        while temp!=None:
            count+=1
            temp=temp.next

        print("total songs: ",count)



d1=DLL()

s1=Node(1,"material girl","1:50")
s2=Node(2,"Disco song","2:28")
s3=Node(3,"kaafi hai na","1:12")
s4=Node(4,"all over mars","2:52")
s5=Node(5,"subhanallah","1:10")

d1.at_beg(s5)
d1.at_beg(s4)
d1.at_beg(s3)
d1.at_beg(s2)
d1.at_beg(s1)
print("displaying all songs: ")
d1.forward()


print("displaying all songs after adding at pos: ")
d1.at_pos(Node(6,"perfect","3:19"),2)
d1.forward()


print("del at first: ")
d1.del_first()
d1.forward()

print("del at last: ")
d1.del_last()
d1.forward()


print("searching...")
d1.search(3)

d1.back()

d1.count_song()