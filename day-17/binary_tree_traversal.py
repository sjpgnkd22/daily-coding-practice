"""Day 17: binary tree traversal.

Build a small binary tree and walk it in three orders:
pre-order, in-order and post-order.
Run: python3 day-17/binary_tree_traversal.py
"""


class Node:
    """One node of a binary tree."""

    def __init__(self, value: int, left: "Node | None" = None, right: "Node | None" = None) -> None:
        self.value = value
        self.left = left
        self.right = right


def preorder(root: Node | None) -> list[int]:
    """Visit root, then left subtree, then right subtree."""
    if root is None:
        return []
    return [root.value] + preorder(root.left) + preorder(root.right)


def inorder(root: Node | None) -> list[int]:
    """Visit left subtree, then root, then right subtree."""
    if root is None:
        return []
    return inorder(root.left) + [root.value] + inorder(root.right)


def postorder(root: Node | None) -> list[int]:
    """Visit left subtree, then right subtree, then root."""
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.value]


def _self_test() -> None:
    # Tree:    4
    #         / \
    #        2   6
    #       / \ / \
    #      1  3 5  7
    tree = Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))
    assert preorder(tree) == [4, 2, 1, 3, 6, 5, 7]
    assert inorder(tree) == [1, 2, 3, 4, 5, 6, 7]
    assert postorder(tree) == [1, 3, 2, 5, 7, 6, 4]
    assert preorder(None) == []
    assert inorder(Node(9)) == [9]
    assert postorder(Node(1, Node(2))) == [2, 1]


if __name__ == "__main__":
    _self_test()
    demo = Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))
    print(f"inorder(demo) = {inorder(demo)}")
    print("All self-tests passed.")
