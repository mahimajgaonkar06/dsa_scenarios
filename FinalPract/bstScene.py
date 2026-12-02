# Binary Search Tree 

# Online Examination Result Management- An examination department stores student examination scores in a BST. Each score is inserted as a node.

# Tasks:

# 1. Insert the following examination scores out of 100 into the BST. 

# 45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98

# 2.Display scores in ascending order.

# 3.Find the highest and lowest scores.

# 4.Count the number of students scoring above 50.

#5.Search for a particular score.

# 6. Delete the node 67

# 7.Find the average of all scores


class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None


class Bst:
    def __init__(self):
        self.root=None

    def insert(self,root,data):
        if root is None:
            return node(data)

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
    
    def count_above(self,root):
        if root is None:
            return 0
        count=0
        if root.data>50:
            count=1
        return count+self.count_above(root.left)+self.count_above(root.right)

    def search(self,root,n):
        if root is None:
            return False

        if root.data==n:
            return True

        if n<root.data:
            return self.search(root.left,n)
        else:
            return self.search(root.right,n)



b1=Bst()

scores=[45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]

for s in scores:
    b1.root=b1.insert(b1.root,s)


b1.display(b1.root)

b1.high(b1.root)

b1.low(b1.root)

print("students above 50: ",b1.count_above(b1.root))


n=1

if b1.search(b1.root,n):
    print(" node found")
else:
    print("not found")