class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)

values = list(map(int, input("Enter values: ").split()))

nodes = [None if x == -1 else Node(x) for x in values]

for i in range(len(nodes)):
    if nodes[i] is not None:
        if 2*i+1 < len(nodes):
            nodes[i].left = nodes[2*i+1]
        if 2*i+2 < len(nodes):
            nodes[i].right = nodes[2*i+2]

root = nodes[0]

print("Preorder Traversal:")
preorder(root)