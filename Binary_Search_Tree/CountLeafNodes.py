class Node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None
class BST:
    def __init__(self,root=None):
        self.root=root
        self.c=0
    def insert(self,root,data):
        if root is None:
            return Node(data)
        elif data<root.data:
            root.left=self.insert(root.left,data)
        elif data>root.data:
            root.right=self.insert(root.right,data)
        else:
            print("Duplicates..")
            return;
        return root
    def getSuccessor(self,curr):
        while curr.left:
            curr = curr.left
        return curr
    
    def disply(self,root):
        if root is not None:
            self.disply(root.left)
            print(root.data,"->",end='')
            self.disply(root.right)
       
    def delete(self,root,data):
        if root is None:
            return root
        elif data<root.data:
            root.left=self.delete(root.left,data)
        elif data>root.data:
            root.right=self.delete(root.right,data)
        else:
            if root.left is None and root.right is None:
                return None
            elif root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            else:
                s=self.getSuccessor(self,root.right)
                s.data=root.data
                root.right=self.delete(root.right,s.data)
        return root
    def leafNode(self,root):
        if root is None:
            return root
        self.leafNode(root.left)
        if root.left is None and root.right is None:
            self.c=self.c+1
        self.leafNode(root.right)
        
obj=BST()
li=[1,22,0,20,11]
for x in li:
    obj.root=obj.insert(obj.root,x)
obj.leafNode(obj.root)
print(obj.c)
