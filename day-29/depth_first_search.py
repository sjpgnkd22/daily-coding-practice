"""Day 29: depth-first search.

Visit every reachable node of a graph depth-first from a start node.
Run: python3 day-29/depth_first_search.py
"""


def depth_first_search(graph: dict[str, list[str]], start: str) -> list[str]:
    """Return nodes in the order a depth-first search first visits them."""
    visited: list[str] = []
    seen: set[str] = set()

    def visit(node: str) -> None:
        seen.add(node)
        visited.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in seen:
                visit(neighbour)

    visit(start)
    return visited


def _self_test() -> None:
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    assert depth_first_search(graph, "A") == ["A", "B", "D", "C"]
    assert depth_first_search(graph, "D") == ["D"]
    assert depth_first_search({}, "X") == ["X"]


if __name__ == "__main__":
    _self_test()
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    print(f'depth_first_search(graph, "A") = {depth_first_search(graph, "A")}')
    print("All self-tests passed.")
