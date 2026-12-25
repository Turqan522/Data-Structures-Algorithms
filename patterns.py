"""Eight additional patterns. See README for contracts and invariants."""
from collections import deque
from heapq import heappush, heappop
from itertools import count


def longest_unique(text):
    left = best = 0
    last = {}
    for right, ch in enumerate(text):
        left = max(left, last.get(ch, -1) + 1)
        last[ch] = right
        best = max(best, right - left + 1)
    return best


def warmer_days(temps):
    wait = [0] * len(temps)
    pending = []
    for i, temp in enumerate(temps):
        while pending and temps[pending[-1]] < temp:
            j = pending.pop()
            wait[j] = i - j
        pending.append(i)
    return wait


def count_subarrays(values, target):
    seen = {0: 1}
    total = matches = 0
    for value in values:
        total += value
        matches += seen.get(total - target, 0)
        seen[total] = seen.get(total, 0) + 1
    return matches


def merge_intervals(intervals):
    result = []
    for a, b in sorted(intervals):
        if b < a:
            raise ValueError("Reversed interval")
        if result and a <= result[-1][1]:
            result[-1] = result[-1][0], max(result[-1][1], b)
        else:
            result.append((a, b))
    return result


def min_coins(coins, amount):
    if amount < 0 or any(c <= 0 for c in coins):
        raise ValueError("Use positive coins and a nonnegative amount")
    dp = [0] + [amount + 1] * amount
    for c in coins:
        for i in range(c, amount + 1):
            dp[i] = min(dp[i], 1 + dp[i - c])
    return dp[-1] if dp[-1] <= amount else -1


def distances(graph, source):
    """Dijkstra over adjacency lists of (neighbor, nonnegative weight)."""
    if any(w < 0 for edges in graph.values() for _, w in edges):
        raise ValueError("Negative weight")
    order = count()
    heap = [(0, next(order), source)]
    dist = {source: 0}
    while heap:
        cost, _, node = heappop(heap)
        if cost != dist[node]:
            continue
        for nxt, weight in graph.get(node, []):
            candidate = cost + weight
            if candidate < dist.get(nxt, float('inf')):
                dist[nxt] = candidate
                heappush(heap, (candidate, next(order), nxt))
    return dist


def schedule(graph):
    incoming = dict.fromkeys(graph, 0)
    for neighbors in graph.values():
        for v in neighbors:
            incoming[v] = incoming.get(v, 0) + 1
    ready = deque(v for v in incoming if not incoming[v])
    result = []
    while ready:
        v = ready.popleft()
        result.append(v)
        for w in graph.get(v, []):
            incoming[w] -= 1
            if not incoming[w]:
                ready.append(w)
    if len(result) != len(incoming):
        raise ValueError("Dependency cycle")
    return result


class UnionFind:
    def __init__(self, nodes):
        self.parent = {v: v for v in nodes}
        self.size = dict.fromkeys(self.parent, 1)

    def root(self, v):
        while self.parent[v] != v:
            self.parent[v] = self.parent[self.parent[v]]
            v = self.parent[v]
        return v

    def union(self, a, b):
        a, b = self.root(a), self.root(b)
        if a == b:
            return False
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        return True
