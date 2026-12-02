# ExpNo 2 : Implement Depth First Search Traversal of a Graph

### Name: Jerrin Jose J

### Register Number: 212225040152

## AIM:

To implement Depth First Search traversal of an undirected graph using Python 3.

## Theory

Depth First Search explores one branch as far as possible before backtracking. The recursive call stack stores the active path. A visited set prevents cycles and self-loops from processing a vertex repeatedly. Neighbours are explored in input order, so the traversal matches the supplied examples. Starting from one vertex visits its reachable component. With adjacency lists, time complexity is O(V + E) and auxiliary space is O(V).

## DESIGN STEPS

### STEP 1:

Read the number of vertices and edges; create an undirected adjacency list.

### STEP 2:

Choose the first input vertex as the start, or supply a start vertex on the command line.

### STEP 3:

Mark the current vertex visited and append it to the traversal.

### STEP 4:

Recursively visit each unvisited neighbour in input order.

### STEP 5:

Return the traversal after all reachable neighbours have been explored.

## Program:

```python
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
```

## Output:

### Run 1

```text
$ python dfs.py < input_1.txt
```

Input:

```text
8 9
A B
A C
B E
C D
B D
C G
D F
G F
F H
```

Output:

```text
['A', 'B', 'E', 'D', 'C', 'G', 'F', 'H']
```

### Run 2

```text
$ python dfs.py < input_2.txt
```

Input:

```text
5 5
0 1
0 2
0 3
2 3
2 4
```

Output:

```text
['0', '1', '2', '3', '4']
```

## Result:

Thus, a graph was constructed and Depth First Search traversal was implemented successfully. Both supplied sample traversals were obtained.

## Reference

Lab template: https://github.com/swedha333/depth-first-searchs.git
