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
        elif data<root.data:
            root.left=self.insert(root.left,data)
        elif data>root.data:
            root.right=self.insert(root.right,data)
        else:
            print("Duplicates Found")
        return root
    def SearchElement(self,root,value):
        if root is None:
            return False
        if root.data == value:
            return True
        if value<root.data:
            return self.SearchElement(root.left,value)
        else:
            return self.SearchElement(root.right,value)
obj=BST()
li=list(map(int,input().split()))
for x in li:
    obj.root=obj.insert(obj.root,x)
print("Enter value to Search : ")
v=int(input())
print(obj.SearchElement(obj.root,v))

