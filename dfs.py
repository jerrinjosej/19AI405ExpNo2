from collections import defaultdict, deque
import sys

def traverse(graph, start):
    visited, path = set(), []

    def dfs(node):
        visited.add(node)
        path.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                dfs(neighbour)
    dfs(start)
    return path

def main():
    vertex_count, edge_count = map(int, input().split())
    graph = defaultdict(list)
    for _ in range(edge_count):
        u, v = input().split()
        graph[u].append(v)
        graph[v].append(u)
    # Pass a start vertex as an optional command-line argument.
    # Otherwise use the first vertex appearing in the input.
    start = sys.argv[1] if len(sys.argv) > 1 else next(iter(graph), '0')
    print(traverse(graph, start))

if __name__ == '__main__':
    main()
