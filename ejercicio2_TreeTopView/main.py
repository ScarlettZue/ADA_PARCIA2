from solucion import topView


class Node:
    def __init__(self, info):
        self.info = info
        self.left = None
        self.right = None


# nodos
root = Node(1)
root.right = Node(2)

root.right.right = Node(5)
root.right.right.left = Node(3)
root.right.right.right = Node(6)

root.right.right.left.right = Node(4)


# vista top
print("Vista superior:")
topView(root)
print()