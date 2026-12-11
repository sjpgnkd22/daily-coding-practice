"""Day 10: queue with deque.

Implement a first-in-first-out queue on top of collections.deque and
use it to simulate a simple print-job line.
Run: python3 day-10/queue_with_deque.py
"""

from collections import deque


class Queue:
    """A FIFO queue: items leave in the order they arrived."""

    def __init__(self) -> None:
        self._items: deque[str] = deque()

    def enqueue(self, item: str) -> None:
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self) -> str:
        """Remove and return the item at the front of the queue."""
        if not self._items:
            raise IndexError("dequeue from an empty queue")
        return self._items.popleft()

    def peek(self) -> str:
        """Return the front item without removing it."""
        if not self._items:
            raise IndexError("peek at an empty queue")
        return self._items[0]

    def __len__(self) -> int:
        return len(self._items)


def process_print_jobs(jobs: list[str]) -> list[str]:
    """Return the order in which print jobs finish (arrival order)."""
    queue = Queue()
    for job in jobs:
        queue.enqueue(job)
    finished = []
    while len(queue) > 0:
        finished.append(queue.dequeue())
    return finished


def _self_test() -> None:
    queue = Queue()
    queue.enqueue("report.pdf")
    queue.enqueue("photo.png")
    assert queue.peek() == "report.pdf"
    assert len(queue) == 2
    assert queue.dequeue() == "report.pdf"
    assert queue.dequeue() == "photo.png"
    assert len(queue) == 0

    try:
        queue.dequeue()
        raise AssertionError("expected IndexError for empty queue")
    except IndexError:
        pass

    jobs = ["a.txt", "b.txt", "c.txt"]
    assert process_print_jobs(jobs) == ["a.txt", "b.txt", "c.txt"]
    assert process_print_jobs([]) == []


if __name__ == "__main__":
    _self_test()
    print(process_print_jobs(["report.pdf", "photo.png", "slides.pptx"]))
    print("All self-tests passed.")
