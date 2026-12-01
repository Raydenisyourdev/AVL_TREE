class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def get_height(node):
    if node is None:
        return 0
    return node.height



def get_balance(node):
    if node is None:
        return 0
    return get_height(node.left) - get_height(node.right)



def right_rotate(y):
    x = y.left
    T2 = x.right

    x.right = y
    y.left = T2

    y.height = 1 + max(get_height(y.left),
                       get_height(y.right))

    x.height = 1 + max(get_height(x.left),
                       get_height(x.right))

    return x



def left_rotate(x):
    y = x.right
    T2 = y.left

    y.left = x
    x.right = T2

    x.height = 1 + max(get_height(x.left),
                       get_height(x.right))

    y.height = 1 + max(get_height(y.left),
                       get_height(y.right))

    return y



def insert(root, key):

    
    if root is None:
        return Node(key)

    if key < root.key:
        root.left = insert(root.left, key)

    elif key > root.key:
        root.right = insert(root.right, key)

    else:
        return root

    
    root.height = 1 + max(get_height(root.left),
                          get_height(root.right))

    
    balance = get_balance(root)

    # Case 1: Left Left (LL)
    if balance > 1 and key < root.left.key:
        return right_rotate(root)

    # Case 2: Right Right (RR)
    if balance < -1 and key > root.right.key:
        return left_rotate(root)

    # Case 3: Left Right (LR)
    if balance > 1 and key > root.left.key:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    # Case 4: Right Left (RL)
    if balance < -1 and key < root.right.key:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root



def display_tree(root, level=0, label="Root"):

    if root is not None:

        print("    " * level + label + ": " + str(root.key))

        display_tree(root.left, level + 1, "L")

        display_tree(root.right, level + 1, "R")



root = None

elements = [40, 30, 50, 20, 60, 35, 45, 46, 41, 70]


for element in elements:
    root = insert(root, element)

print("AVL TREE BEFORE INSERTING 44:")
display_tree(root)

# Inserting element 44
root = insert(root, 44)

print("\nAVL TREE AFTER INSERTING 44:")
display_tree(root)
