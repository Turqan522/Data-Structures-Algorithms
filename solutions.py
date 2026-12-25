from collections import deque


def two_sum(nums, target):
    seen = {}
    for i, value in enumerate(nums):
        if target - value in seen:
            return seen[target - value], i
        seen[value] = i
    return None


def balanced(text):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in text:
        if ch in pairs.values():
            stack.append(ch)
        elif ch in pairs and (not stack or stack.pop() != pairs[ch]):
            return False
    return not stack


def lower_bound(values, key):
    left, right = 0, len(values)
    while left < right:
        mid = (left + right) // 2
        if values[mid] < key:
            left = mid + 1
        else:
            right = mid
    return left


def shortest_path(graph, source, target):
    queue = deque([source])
    parent = {source: source}
    while queue:
        node = queue.popleft()
        if node == target:
            path = [node]
            while path[-1] != source:
                path.append(parent[path[-1]])
            return path[::-1]
        for neighbor in graph.get(node, []):
            if neighbor not in parent:
                parent[neighbor] = node
                queue.append(neighbor)
    return []


if __name__ == "__main__":
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([1], 2) is None
    assert balanced("a[b(c)]") and not balanced("([)]") and not balanced(")")
    assert lower_bound([1, 2, 2, 5], 2) == 1
    assert lower_bound([], 9) == 0
    graph = {"A": ["B", "C"], "B": ["A", "C"], "C": ["D"]}
    assert shortest_path(graph, "A", "D") == ["A", "C", "D"]
    assert shortest_path(graph, "A", "Z") == []
    assert shortest_path(graph, "A", "A") == ["A"]
    print("All algorithm checks passed")
