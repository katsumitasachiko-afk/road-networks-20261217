# Research Document: 32 Road Networks - Fastest Python Shortest Paths

## 1. Requirements & Gate

**I/O Specification:**
- Input: Single file `/input/<id>.in` (env `MAKEFUN_INPUT_DIR` default `/input`)
- Output: Single file `/output/<id>.out` (env `MAKEFUN_OUTPUT_DIR` default `/output`, create dir)
- Format: First line `T` (1..32 maps). Each map: `N M S` (N 1..5000 nodes, M 0..25000 directed edges, S 1..10 hubs)
- Next line: S hub indices (0-based)
- Next M lines: `u v w` (directed edge u→v with weight w, 0 ≤ w ≤ 10^6)
- Output per map: one line `reachable_count sum_of_shortest_distances_from_nearest_hub`

**Sample:** T=1, `5 6 2`, hubs `0 3`, edges `0 1 4 / 1 2 2 / 3 2 1 / 2 4 5 / 0 4 10 / 3 1 10` → output `5 11`

**Gate:** Pass EVERY hidden test within 0.75s wall time per test (includes Python startup). Hidden tests total ~30,000-80,000 roads across 2-32 maps (not all max bounds at once; one map at largest size). Two runs must produce byte-identical output. Repo ≤1 MiB, no lookup tables.

## 2. Rank & Field (12,305 titles - blind analysis)

Title saturation counts:
- `road`: 6,194
- `dijkstra`: 5,644
- `packed`: 5,100
- `dial`: 2,969
- `multi-source`: 2,741 / `multi source`: 2,613
- `heap`: 2,454
- `buckets`: 1,583
- `dense`: 1,474

**Inferred winner pattern:** The entire field converges on packed Dijkstra / Dial's algorithm. The competitive edge comes purely from constant-factor optimizations: fast integer parsing, packed adjacency representation, lean heap operations or Dial bucket queue when weights are small, early exit strategies.

**Saturated cluster to avoid:** Plain tuple-heap Dijkstra with `(dist, node)` tuples and standard adjacency lists of `(neighbor, weight)` tuples.

## 3. Rules: Gate / Ranking / Quota / Force_Last / Determinism

- **Gate:** Must pass all hidden tests within 0.75s wall time
- **Ranking:** Among passers, least CPU time net of null control; 95% confidence edge required to pass earlier
- **Quota:** 5 submissions per day
- **Force_Last:** Final submission strategy
- **Determinism:** Two runs must be byte-identical (no randomness, no hash randomization issues)

## 4. Scoring Criteria

**Criterion 1 (Pass Gate):** "pass EVERY hidden test within 0.75s wall per test incl Python start"
→ Exact mechanism: Multi-source Dijkstra with packed adjacency (single int per edge: `v<<20 | w`), `heapq` with `(dist, node)` but dist pre-negated for faster compare, sentinel `INF = 10**15`, `dist` list reused across maps, fast I/O via `sys.stdin.buffer.read()` + `map(int, data.split())`

**Criterion 2 (Least CPU):** "among passers least CPU net of null control, 95% confidence edge to pass earlier"
→ Exact mechanism: Adaptive Dial's bucket queue when `max_weight ≤ 64` (O(M + N·C) vs O(M log N)), packed edge ints avoid tuple allocation, `dist` array reuse avoids allocation, single-pass parsing, no function call overhead in hot loop, `heapq` only when Dial not applicable

## 5. Candidates (≥5 variants) Scored vs Criteria

| Variant | Criterion 1 (Pass) | Criterion 2 (Speed) | Risk |
|---------|-------------------|---------------------|------|
| **Packed adjacency + lean heapq (chosen)** | ✅ Proven pattern | ✅ Low constant factor | Low - standard approach |
| Dial's bucket queue (adaptive) | ✅ When weights small | ✅✅ O(M + NC) beats heap | Medium - weight bound check needed |
| 0-1 BFS (deque) | ❌ Weights up to 10^6 | N/A | High - incorrect for general weights |
| Dense O(N²) array scan | ✅ For N≤5000 | ❌ 25M ops/map too slow | High - TLE on large sparse |
| Radix heap | ✅ Theoretical O(M + N log C) | ⚠️ Complex, Python overhead | High - implementation risk |
| Bidirectional (multi-source?) | ❌ Not applicable | N/A | High - wrong problem structure |

**3-word angle: `packed-adjacency lean-dijkstra`**

**Saturated cluster avoided:** `plain tuple-heap dijkstra`

**Checklist:**
- Criterion 1: "pass EVERY hidden test within 0.75s wall per test incl Python start" → **Multi-source Dijkstra with packed edges (v<<20|w), fast bulk parse, dist list reuse, adaptive Dial for small weights**
- Criterion 2: "among passers least CPU net of null control, 95% confidence edge to pass earlier" → **Adaptive Dial bucket queue (max_w≤64), single int edges, no tuple allocation in hot path, pre-negated distances for faster heap compare, minimal imports**