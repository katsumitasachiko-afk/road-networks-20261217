# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/katsumitasachiko-afk/road-networks-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/katsumitasachiko-afk/road-networks-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

## Algorithm

**Packed-adjacency lean Dijkstra with adaptive Dial's bucket queue**

- **Multi-source Dijkstra** from all hub nodes simultaneously
- **Packed edges**: Single `int` per edge (`v << 20 | w`) avoids tuple allocation
- **Adaptive queue**: Dial's bucket queue (O(M + N·C)) when max weight ≤ 64, otherwise `heapq`
- **Fast I/O**: `sys.stdin.buffer.read().split()` bulk parsing
- **Memory reuse**: Distance array reused across test cases
- **Stdlib only**: `sys`, `heapq`, `os` — Python 3.13 compatible

## Run

```bash
# Input at /input/<id>.in, output to /output/<id>.out
python main.py
```

Or with custom directories:
```bash
MAKEFUN_INPUT_DIR=/path/to/input MAKEFUN_OUTPUT_DIR=/path/to/output python main.py
```

## Sample

Input:
```
1
5 6 2
0 3
0 1 4
1 2 2
3 2 1
2 4 5
0 4 10
3 1 10
```

Output:
```
5 11
```