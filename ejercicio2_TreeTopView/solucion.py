def topView(root):
    from collections import deque
    cola = deque([(root, 0)])
    columnas = {}
    while cola:
        nodo, col = cola.popleft()
        if col not in columnas:
            columnas[col] = nodo.info
        if nodo.left:
            cola.append((nodo.left, col - 1))
        if nodo.right:
            cola.append((nodo.right, col + 1))
    for col in sorted(columnas):
        print(columnas[col], end=" ")