2097. Valid Arrangement of Pairs


You are given a 0-indexed 2D integer array pairs where pairs[i] = [starti, endi]. An arrangement of pairs is valid if for every index i where 1 <= i < pairs.length, we have endi-1 == starti.

Return any valid arrangement of pairs.

Note: The inputs will be generated such that there exists a valid arrangement of pairs.

 

Example 1:

Input: pairs = [[5,1],[4,5],[11,9],[9,4]]
Output: [[11,9],[9,4],[4,5],[5,1]]
Explanation:
This is a valid arrangement since endi-1 always equals starti.
end0 = 9 == 9 = start1 
end1 = 4 == 4 = start2
end2 = 5 == 5 = start3
Example 2:

Input: pairs = [[1,3],[3,2],[2,1]]
Output: [[1,3],[3,2],[2,1]]
Explanation:
This is a valid arrangement since endi-1 always equals starti.
end0 = 3 == 3 = start1
end1 = 2 == 2 = start2
The arrangements [[2,1],[1,3],[3,2]] and [[3,2],[2,1],[1,3]] are also valid.
Example 3:

Input: pairs = [[1,2],[1,3],[2,1]]
Output: [[1,2],[2,1],[1,3]]
Explanation:
This is a valid arrangement since endi-1 always equals starti.
end0 = 2 == 2 = start1
end1 = 1 == 1 = start2
 

Constraints:

1 <= pairs.length <= 105
pairs[i].length == 2
0 <= starti, endi <= 109
starti != endi
No two pairs are exactly the same.
There exists a valid arrangement of pairs.


























from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        # Build the directed graph
        for start, end in pairs:
            graph[start].append(end)
            outdegree[start] += 1
            indegree[end] += 1

        # Find the starting node
        start_node = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start_node = node
                break

        # Hierholzer's algorithm (iterative DFS)
        stack = [start_node]
        path = []

        while stack:
            node = stack[-1]

            if graph[node]:
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        path.reverse()

        # Convert consecutive vertices into pairs
        result = []

        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])

        return result
























class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        deg = defaultdict(int)
        for u, v in pairs:
            adj[v].append(u)
            deg[v] += 1
            deg[u] -= 1
        for v, d in deg.items():
            if d == 1:
                break
        ans = []
        stack = [v]
        prev = None
        while stack:
            v = stack[-1]
            us = adj[v]
            if us:
                stack.append(us.pop())
            elif prev is None:
                prev = stack.pop()
            else:
                ans.append((prev, prev := stack.pop()))
        return ans






















class _reference_ordinal_base:

    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = {}
        degree = {}
        for a, b in pairs:
            graph.setdefault(a, []).append(b)
            degree[a] = degree.get(a, 0) + 1
            degree[b] = degree.get(b, 0) - 1
        start = next((node for node, balance in degree.items() if balance == 1), pairs[0][0])
        stack = [start]
        route = []
        while stack:
            node = stack[-1]
            if graph.get(node):
                stack.append(graph[node].pop())
            else:
                route.append(stack.pop())
        route.reverse()
        return [[a, b] for a, b in zip(route, route[1:])]
_reference_ordinal_count = 0
_reference_ordinal_depth = 0
class Solution(_reference_ordinal_base):
    def validArrangement(self, pairs):
        global _reference_ordinal_count, _reference_ordinal_depth
        _reference_ordinal_outer = _reference_ordinal_depth == 0
        _reference_ordinal_depth += 1
        try:
            _reference_ordinal_answer = super().validArrangement(pairs)
        finally:
            _reference_ordinal_depth -= 1
        if _reference_ordinal_outer:
            _reference_ordinal_count += 1
        return _reference_ordinal_answer
























from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        deg = defaultdict(int)
        for u, v in pairs:
            adj[u].append(v)
            deg[u] += 1
            deg[v] -= 1
        
        start = pairs[0][0]
        for node in deg:
            if deg[node] == 1:
                start = node
                break

        route = []
        def hierholzer(u):
            st = [u]
            while st:
                curr = st[-1]
                if adj[curr]:
                    st.append(adj[curr].pop())
                else:
                    route.append(st.pop())

        hierholzer(start)
        route.reverse()
        return [[route[i], route[i+1]] for i in range(len(route) - 1)]























from collections import defaultdict
class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        g = defaultdict(list)
        deg = defaultdict(int)
        for a, b in pairs:
            g[a].append(b)
            deg[a] += 1
            deg[b] -= 1
        start = pairs[0][0]
        for k, v in deg.items():
            if v == 1:
                start = k
                break
        path = []
        st = [start]
        while st:
            u = st[-1]
            if g[u]:
                st.append(g[u].pop())
            else:
                path.append(st.pop())
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
























class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        # graph represents adjacency list, inOutDeg tracks in/out degree difference
        graph = defaultdict(list)
        inOutDeg = defaultdict(int)

        # Build graph and count in/out degrees
        for start, end in pairs:
            graph[start].append(end)
            inOutDeg[start] += 1  # out-degree
            inOutDeg[end] -= 1    # in-degree

        # Find starting node 
        startNode = pairs[0][0] 
        for node in inOutDeg:
            if inOutDeg[node] == 1:
                startNode = node
                break

        path = []
        def dfs(curr):
            while graph[curr]:
                nextNode = graph[curr].pop()
                dfs(nextNode)
                path.append((curr, nextNode))

        dfs(startNode)
        return path[::-1]
























from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)

        # Step 1: 建立有向圖並計算度數差
        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        # Step 2: 尋找歐拉路徑起點
        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        # Step 3: Hierholzer's Algorithm
        stack = [start]
        path = []

        while stack:
            u = stack[-1]

            if graph[u]:
                stack.append(graph[u].pop())
            else:
                path.append(stack.pop())

        
        path.reverse()

        
        return [[path[i], path[i + 1]]
                for i in range(len(path) - 1)]





