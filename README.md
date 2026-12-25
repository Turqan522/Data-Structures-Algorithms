# Algorithms · choosing the right tool

[**Live demo · Route choice and algorithm design ↗**](https://turqan-data-lab.vercel.app/#dsa)　·　[Full screenshot](demo.jpg)

**Business problem** · Choosing a route by the wrong objective can turn the fewest stops into a longer trip.

**My contribution** · I combined my Python exercises with a pattern guide and reproducible comparisons against simpler solutions. The implementation and documentation were developed with AI assistance.

**System architecture** · Adjacency lists → choose hop or weight objective → traverse → compare against reference cases.

<details>
<summary>Demo screenshot, scope and next steps</summary>

![Route choice and algorithm design interactive demonstration](demo.jpg)

The demo uses three nodes. The tests use small generated arrays and fixed graph cases. Compare BFS with Dijkstra below. Next, measure runtime and memory on sparse and dense networks separately.

</details>

**12 patterns** · **300 seeded test inputs** · Python standard library

A bus can travel directly from A to B in nine minutes. Going through C takes two minutes plus three. Which path is shortest? [BFS](solutions.py) finds the single hop. [Dijkstra](patterns.py) finds the five-minute route. [Run both on the same network](test_patterns.py).

```sh
python -m unittest -v
python solutions.py
python functions.py
```

## Pattern guide

| [Implementation](patterns.py) | What stays true at every step | Time | Space |
| --- | --- | --- | --- |
| longest_unique | The left edge never moves backward, even in “abba” | O(n) | O(n) |
| warmer_days | The stack holds unresolved days in non-increasing temperature order | O(n) | O(n) |
| count_subarrays | Each earlier prefix with sum S − target completes a match | O(n) | O(n) |
| merge_intervals | Closed intervals that touch are merged | O(n log n) | O(n) |
| min_coins | Ascending amounts allow a coin to be used again | O(kA) | O(A) |
| distances | Ignore obsolete heap entries and reject negative weights | O((V+E) log(E+2)) | O(V+E) |
| schedule | Only nodes with zero remaining prerequisites enter the queue | O(V+E) | O(V) |
| UnionFind | Attach the smaller component to the larger root | O(α(n)) amortized per operation | O(n) |

A is the target amount, k is the number of denominations. Hash table costs are expected. Graph inputs use adjacency lists. UnionFind takes O(n) time to initialize.

**A greedy trap** · For coins 1, 3 and 4, picking the largest coin first makes 6 with 4 + 1 + 1. Dynamic programming finds 3 + 3.

**Verification** · The [test suite](test_patterns.py) compares sliding windows, prefix sums and monotonic stacks to exhaustive scans and binary search to Python’s bisect on 300 small arrays. Fixed cases cover cycles, negative weights and unreachable amounts.

## Four foundations

[**Python practice from PyCharm**](functions.py) · Eight functions covering Fibonacci, geometry, comparisons, averages, search, filtering and strings. Run `python functions.py` to check ten examples.

[Read the solutions](solutions.py) · Run `python solutions.py` with Python 3. No dependencies.

| Pattern | Key idea | Time | Extra space |
| --- | --- | --- | --- |
| Two sum | Look up the complement before inserting the current index | O(n) expected | O(n) |
| Balanced brackets | The latest opener must close first | O(n) | O(n) |
| Lower bound | Discard values strictly below the key in a sorted array | O(log n) | O(1) |
| Shortest path | Mark vertices on enqueue and reconstruct from parents | O(V + E) | O(V) |

**Why mark on enqueue?** In a graph with cycles, two neighbors might discover the same vertex. Recording its parent immediately prevents a second visit and preserves the first shortest route. This assumes unweighted edges.

The checks cover duplicate values, missing pairs, mismatched brackets, empty input, cycles, unreachable destinations and identical endpoints.


