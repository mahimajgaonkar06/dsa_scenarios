# Topic: Binary Search Tree
# 50 Marks
# Scenario: Student Examination Result Management
# A college stores student examination marks using a Binary Search Tree (BST). Each student's marks are inserted as a node.
# Tasks:
# 1.	Insert the following marks into the BST:
# 65, 40, 85, 25, 50, 75, 95, 30, 45, 55, 80, 90
# 2.	Display all marks in ascending order.
# 3.	Find the highest and lowest marks.
# 4.	Count the number of students scoring above 60.
# 5.	Search for a particular score (75).
# 6.	Delete the node 50.
# 7.	Find the average of all marks.



class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self,root,data):
        if root is None:
            return Node(data)

        if data<root.data:
            root.left=self.insert(root.left,data)
        else:
            root.right=self.insert(root.right,data)
        return root

    def display(self,root):
        if root:
            self.display(root.left)
            print(root.data)
            self.display(root.right)

    def high(self,root):
        while root.right:
            root=root.right
        print("highest: ",root.data)

    def low(self,root):
        while root.left:
            root=root.left
        print("lowest: ",root.data)

    def count_abv(self,root):
        if root is None:
            return 0
        count=0

        if root.data>60:
            count=1

        return count+self.count_abv(root.left)+self.count_abv(root.right)


    def search(self,root,n):
        if root is None:
            return False
        if root.data==n:
            return True

        if n<root.data:
            return self.search(root.left,n)
        else:
            return self.search(root.right,n)



b1=BST()

marks=[65, 40, 85, 25, 50, 75, 95, 30, 45, 55, 80, 90]
for m in marks:
    b1.root=b1.insert(b1.root,m)

b1.display(b1.root)

b1.high(b1.root)

b1.low(b1.root)

b1.count_abv(b1.root)

n=int(input("enter any marks: "))

if b1.search(b1.root,n):
    print("found")
else:
    print("not found")
        
        