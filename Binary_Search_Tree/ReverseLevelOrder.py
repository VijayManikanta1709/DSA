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
    def RoT(self,root):
        if root is None:
            return;
        queue=[root]
        stack=[]
        while queue:
            node=queue.pop(0)
            stack.append(node.data)
            if node.right:
                queue.append(node.right)
            if node.left:
                queue.append(node.left)
        while stack:
            print(stack.pop(),end=" ")
   
obj=BST()
li=list(map(int,input().split()))
for x in li:
    obj.root=obj.insert(obj.root,x)
obj.RoT(obj.root)