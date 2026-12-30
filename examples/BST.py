class node:
    def __init__(self,val):
        self.data=val
        self.left=None
        self.right=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self,val):
        new_node=node(val)
        if self.root is None:
            self.root=new_node
        else:
            temp=self.root

            while temp:
                if val<temp.data:
                    if temp.left is None:
                        temp.left=new_node
                        break
                    else:
                        temp=temp.left
                else:
                    if temp.right is None:
                        temp.right=new_node
                        break
                    else:
                        temp=temp.right


    def inorder(self,temp):
        if temp:
            self.inorder(temp.left)
            print(temp.data)
            self.inorder(temp.right)

    def preorder(self,temp):
        if temp:
            print(temp.data)
            self.preorder(temp.left)
            self.preorder(temp.right)

    def postorder(self,temp):
        if temp:
            self.postorder(temp.left)
            self.postorder(temp.right)
            print(temp.data)

    def search(self,key):
        temp=self.root

        while temp:
            if temp.data==key:
                print("found")
                return
            elif key<temp.data:
                temp=temp.left

            else:
                temp=temp.right

        print("node not found")

    def findminmax(self):
        temp=self.root

        while temp.left:
            temp=temp.left
        print("min: ",temp.data)

        temp=self.root
        while temp.right:
            temp=temp.right
        print("max: ",temp.data)


    def count(self,temp):
        if temp is None:
            return 0

        return 1+ self.count(temp.left)+self.count(temp.right)


b=BST()

b.insert(10)
b.insert(2)
b.insert(17)
b.insert(40)
b.insert(1)
b.insert(13)
b.insert(9)

print("inorder")
b.inorder(b.root)
print("preorder")
b.preorder(b.root)

print("postorder")
b.postorder(b.root)

b.search(17)

b.findminmax()

b.count(b.root)