class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)

values = list(map(int, input("Enter values: ").split()))

nodes = [None if x == -1 else Node(x) for x in values]

for i in range(len(nodes)):
    if nodes[i] is not None:
        if 2*i+1 < len(nodes):
            nodes[i].left = nodes[2*i+1]
        if 2*i+2 < len(nodes):
            nodes[i].right = nodes[2*i+2]

root = nodes[0]

print("Inorder Traversal:")
inorder(root)