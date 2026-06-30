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
    def getsucessor(self,root):
        curr=root
        while curr.left:
            curr=curr.left
        return curr
    
    def delete(self,root,data):
        if self.root is None:
            return self.root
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
                s=self.getsucessor(root.right)
                root.data=s.data
                root.right=self.delete(root.right,s.data)
        return root
    def display(self,root):
        if root is None:
            return;
        else:
            self.display(root.left)
            print(root.data,end=" ")
            self.display(root.right)
    def twoSum(self,root,target,seen=None):
        if seen is None:
            seen=set()
        if root is None:
            return False
        else:
            if (target-root.data) in seen:
                print("The Pair is:",target-root.data,root.data)
                return True
            else:
                seen.add(root.data)
        return(self.twoSum(root.left,target,seen) or
        self.twoSum(root.right,target,seen))

obj=BST()
li=[10,20,30,40,50]
for x in li:
    obj.root=obj.insert(obj.root,x)
obj.display(obj.root)
print()
obj.twoSum(obj.root,30)