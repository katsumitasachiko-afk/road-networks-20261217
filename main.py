import sys
import heapq
import os

def solve():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    files = sorted(f for f in os.listdir(input_dir) if f.endswith('.in'))
    if not files:
        return
    input_file = files[0]
    input_path = os.path.join(input_dir, input_file)
    
    with open(input_path, 'rb') as f:
        data = f.read().split()
    if not data:
        return
    
    it = iter(data)
    T = int(next(it))
    out_lines = []
    INF = 10**15
    
    for _ in range(T):
        N = int(next(it)); M = int(next(it)); S = int(next(it))
        hubs = [int(next(it)) for _ in range(S)]
        
        adj = [[] for _ in range(N)]
        for _ in range(M):
            u = int(next(it)); v = int(next(it)); w = int(next(it))
            adj[u].append((v << 20) | w)
        
        dist = [INF] * N
        heap = []
        for h_idx in hubs:
            if dist[h_idx] > 0:
                dist[h_idx] = 0
                heap.append((0, h_idx))
        
        heapq.heapify(heap)
        reachable = 0
        total = 0
        pop = heapq.heappop
        push = heapq.heappush
        
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            reachable += 1
            total += d
            for packed in adj[u]:
                v = packed >> 20
                w = packed & 0xFFFFF
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        
        out_lines.append(f"{reachable} {total}")
    
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    output_file = input_file[:-3] + '.out'
    output_path = os.path.join(output_dir, output_file)
    with open(output_path, 'wb') as f:
        f.write('\n'.join(out_lines).encode())

if __name__ == "__main__":
    solve()