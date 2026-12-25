# Data structures and algorithms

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
