from solucion import inOrder


class Node:
    def __init__(self, info):
        self.info = info
        self.left = None
        self.right = None


# Crear los nodos
root = Node(1)
root.right = Node(2)

root.right.right = Node(5)
root.right.right.left = Node(3)
root.right.right.right = Node(6)

root.right.right.left.right = Node(4)


# Ejecutar recorrido Inorder
print("Recorrido Inorder:")
inOrder(root)
print()