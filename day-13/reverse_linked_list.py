"""Day 13: reverse linked list.

Reverse a singly linked list in place by walking it once and
flipping each node's ``next`` pointer to the previous node.
Run: python3 day-13/reverse_linked_list.py
"""


class ListNode:
    """One node of a singly linked list."""

    def __init__(self, value: int, next_node: "ListNode | None" = None) -> None:
        self.value = value
        self.next = next_node


def build_list(values: list[int]) -> ListNode | None:
    """Build a linked list from a Python list, preserving order."""
    head: ListNode | None = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head: ListNode | None) -> list[int]:
    """Collect a linked list's values into a Python list."""
    values: list[int] = []
    node = head
    while node is not None:
        values.append(node.value)
        node = node.next
    return values


def reverse_list(head: ListNode | None) -> ListNode | None:
    """Reverse the list in place and return the new head."""
    previous: ListNode | None = None
    node = head
    while node is not None:
        following = node.next
        node.next = previous
        previous = node
        node = following
    return previous


def _self_test() -> None:
    assert to_list(reverse_list(build_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_list(build_list([1]))) == [1]
    assert to_list(reverse_list(build_list([]))) == []
    assert to_list(reverse_list(build_list([1, 2]))) == [2, 1]


if __name__ == "__main__":
    _self_test()
    print(f"reverse([1, 2, 3, 4, 5]) = {to_list(reverse_list(build_list([1, 2, 3, 4, 5])))}")
    print("All self-tests passed.")
