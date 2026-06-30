class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
class BST:
    def __init__(self):
        self.root=None
        self.arr=[]
        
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
    def inorder(self,root):
        if root is None:
            return
        self.inorder(root.left)
        self.arr.append(root.data)
        self.inorder(root.right)
    def KthSmallest(self,k):
        return self.arr[k-1]
    def KthLargest(self,k):
        return self.arr[len(self.arr)-k]
obj=BST()
li=list(map(int,input().split()))
for x in li:
    obj.root=obj.insert(obj.root,x)
obj.inorder(obj.root)
print("Enter k value : ")
k=int(input())
print(obj.KthSmallest(k))
print(obj.KthLargest(k))
            