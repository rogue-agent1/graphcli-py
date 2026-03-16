#!/usr/bin/env python3
"""Graph algorithms — BFS, DFS, shortest path, connected components."""
import json, argparse, collections
class Graph:
    def __init__(self, directed=False): self.adj=collections.defaultdict(list); self.directed=directed
    def add_edge(self, u, v, w=1):
        self.adj[u].append((v,w))
        if not self.directed: self.adj[v].append((u,w))
    def bfs(self, start):
        visited=set(); q=collections.deque([start]); visited.add(start); order=[]
        while q:
            n=q.popleft(); order.append(n)
            for v,_ in self.adj[n]:
                if v not in visited: visited.add(v); q.append(v)
        return order
    def dfs(self, start):
        visited=set(); order=[]
        def _dfs(n):
            visited.add(n); order.append(n)
            for v,_ in self.adj[n]:
                if v not in visited: _dfs(v)
        _dfs(start); return order
    def dijkstra(self, start):
        import heapq; dist={start:0}; pq=[(0,start)]
        while pq:
            d,u=heapq.heappop(pq)
            if d>dist.get(u,float('inf')): continue
            for v,w in self.adj[u]:
                nd=d+w
                if nd<dist.get(v,float('inf')): dist[v]=nd; heapq.heappush(pq,(nd,v))
        return dist
    def components(self):
        visited=set(); comps=[]
        for n in self.adj:
            if n not in visited:
                c=self.bfs(n); visited.update(c); comps.append(c)
        return comps
def load_graph(f, directed=False):
    g=Graph(directed)
    for line in open(f):
        parts=line.strip().split()
        if len(parts)>=2: g.add_edge(parts[0],parts[1],float(parts[2]) if len(parts)>2 else 1)
    return g
def main():
    p=argparse.ArgumentParser(); p.add_argument("file"); p.add_argument("--directed",action="store_true")
    sub=p.add_subparsers(dest="cmd")
    for c in ["bfs","dfs","dijkstra","components"]:
        s=sub.add_parser(c)
        if c in ("bfs","dfs","dijkstra"): s.add_argument("start")
    args=p.parse_args(); g=load_graph(args.file,args.directed)
    if args.cmd=="bfs": print(" -> ".join(g.bfs(args.start)))
    elif args.cmd=="dfs": print(" -> ".join(g.dfs(args.start)))
    elif args.cmd=="dijkstra":
        for n,d in sorted(g.dijkstra(args.start).items()): print(f"{n}: {d}")
    elif args.cmd=="components":
        for i,c in enumerate(g.components()): print(f"Component {i}: {', '.join(c)}")
if __name__ == "__main__": main()
