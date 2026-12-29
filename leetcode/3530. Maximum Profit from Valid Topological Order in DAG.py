3530. Maximum Profit from Valid Topological Order in DAG




You are given a Directed Acyclic Graph (DAG) with n nodes labeled from 0 to n - 1, represented by a 2D array edges, where edges[i] = [ui, vi] indicates a directed edge from node ui to vi. Each node has an associated score given in an array score, where score[i] represents the score of node i.

You must process the nodes in a valid topological order. Each node is assigned a 1-based position in the processing order.

The profit is calculated by summing up the product of each node's score and its position in the ordering.

Return the maximum possible profit achievable with an optimal topological order.

A topological order of a DAG is a linear ordering of its nodes such that for every directed edge u → v, node u comes before v in the ordering.

 

Example 1:

Input: n = 2, edges = [[0,1]], score = [2,3]

Output: 8

Explanation:



Node 1 depends on node 0, so a valid order is [0, 1].

Node	Processing Order	Score	Multiplier	Profit Calculation
0	1st	2	1	2 × 1 = 2
1	2nd	3	2	3 × 2 = 6
The maximum total profit achievable over all valid topological orders is 2 + 6 = 8.

Example 2:

Input: n = 3, edges = [[0,1],[0,2]], score = [1,6,3]

Output: 25

Explanation:



Nodes 1 and 2 depend on node 0, so the most optimal valid order is [0, 2, 1].

Node	Processing Order	Score	Multiplier	Profit Calculation
0	1st	1	1	1 × 1 = 1
2	2nd	3	2	3 × 2 = 6
1	3rd	6	3	6 × 3 = 18
The maximum total profit achievable over all valid topological orders is 1 + 6 + 18 = 25.

 

Constraints:

1 <= n == score.length <= 22
1 <= score[i] <= 105
0 <= edges.length <= n * (n - 1) / 2
edges[i] == [ui, vi] denotes a directed edge from ui to vi.
0 <= ui, vi < n
ui != vi
The input graph is guaranteed to be a DAG.
There are no duplicate edges.




















class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        N = 1 << n
        dp = [-1] * N
        dp[0] = 0

        for mask in range(N):
            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1

            for i in range(n):
                bit = 1 << i

                if mask & bit:
                    continue

                if (pre[i] & mask) == pre[i]:
                    new_mask = mask | bit
                    val = dp[mask] + score[i] * pos

                    dp[new_mask] = max(dp[new_mask], val)

        return dp[N - 1]





















# I_A_W
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        order_by_score = sorted(range(n), key=lambda i: score[i])
        reorder = [0] * n
        for new_idx, old_idx in enumerate(order_by_score):
            reorder[old_idx] = new_idx
        sorted_score = [score[i] for i in order_by_score]

        above = [0] * n
        below = [0] * n
        above_list: List[List[int]] = [[] for _ in range(n)]
        below_list: List[List[int]] = [[] for _ in range(n)]
        in_deg = [0] * n

        for u, v in edges:
            a, b = reorder[u], reorder[v]
            above[b] |= 1 << a
            below[a] |= 1 << b
            above_list[b].append(a)
            below_list[a].append(b)
            in_deg[b] += 1

        topo: List[int] = []
        ready = [i for i, d in enumerate(in_deg) if d == 0]
        while ready:
            a = ready.pop()
            topo.append(a)
            for b in below_list[a]:
                above[b] |= above[a]
                in_deg[b] -= 1
                if in_deg[b] == 0:
                    ready.append(b)

        for b in reversed(topo):
            for a in above_list[b]:
                below[a] |= below[b]

        for a, b in combinations(range(n), 2):
            if above[a] == above[b] and below[a] == below[b]:
                above[b] |= 1 << a

        full_mask = (1 << n) - 1
        dp = {full_mask: 0}

        for rem_count in range(n, 0, -1):
            pos = n - rem_count + 1
            next_dp: dict[int, int] = {}

            for rem_mask, cur_profit in dp.items():
                if rem_mask.bit_count() != rem_count:
                    continue

                for i in range(n):
                    bit = 1 << i
                    if (rem_mask & bit) and (rem_mask & above[i]) == 0:
                        nxt_mask = rem_mask ^ bit
                        cand = cur_profit + sorted_score[i] * pos
                        if nxt_mask not in next_dp or cand > next_dp[nxt_mask]:
                            next_dp[nxt_mask] = cand

            dp = next_dp

        return dp.get(0, 0)























# I_A_W
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        ord_idx = sorted(range(n), key=score.__getitem__)
        node_id = [0] * n
        s = [0] * n
        for i, orig in enumerate(ord_idx):
            node_id[orig] = i
            s[i] = score[orig]

        above = [0] * n
        below = [0] * n
        deg = [0] * n
        adj: List[List[int]] = [[] for _ in range(n)]
        rev: List[List[int]] = [[] for _ in range(n)]

        for e in edges:
            u, v = node_id[e[0]], node_id[e[1]]
            above[v] |= 1 << u
            below[u] |= 1 << v
            adj[u].append(v)
            rev[v].append(u)
            deg[v] += 1

        topo: List[int] = []
        q = [i for i in range(n) if deg[i] == 0]

        while q:
            u = q.pop()
            topo.append(u)
            for v in adj[u]:
                above[v] |= above[u]
                deg[v] -= 1
                if deg[v] == 0:
                    q.append(v)

        for j in range(n - 1, -1, -1):
            v = topo[j]
            for u in rev[v]:
                below[u] |= below[v]

        for i in range(n):
            for j in range(i + 1, n):
                if above[i] == above[j] and below[i] == below[j]:
                    above[j] |= 1 << i

        dp = {(1 << n) - 1: 0}

        for pos in range(1, n + 1):
            ndp = {}
            for mask, profit in dp.items():
                bits = mask
                while bits:
                    bit = bits & -bits
                    bits ^= bit
                    i = bit.bit_length() - 1

                    if mask & above[i]:
                        continue

                    nxt = mask ^ bit
                    cand = profit + s[i] * pos
                    if nxt not in ndp or cand > ndp[nxt]:
                        ndp[nxt] = cand
            dp = ndp

        return dp.get(0, 0)






















# I_A_W
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        ord_idx = sorted(range(n), key=score.__getitem__)
        node_id = [0] * n
        s = [0] * n
        for i, orig in enumerate(ord_idx):
            node_id[orig] = i
            s[i] = score[orig]

        above = [0] * n
        below = [0] * n
        deg = [0] * n
        adj: List[List[int]] = [[] for _ in range(n)]
        rev: List[List[int]] = [[] for _ in range(n)]

        for e in edges:
            u, v = node_id[e[0]], node_id[e[1]]
            above[v] |= 1 << u
            below[u] |= 1 << v
            adj[u].append(v)
            rev[v].append(u)
            deg[v] += 1

        topo: List[int] = []
        q = [i for i in range(n) if deg[i] == 0]

        while q:
            u = q.pop()
            topo.append(u)
            for v in adj[u]:
                above[v] |= above[u]
                deg[v] -= 1
                if deg[v] == 0:
                    q.append(v)

        for j in range(n - 1, -1, -1):
            v = topo[j]
            for u in rev[v]:
                below[u] |= below[v]

        for i in range(n):
            for j in range(i + 1, n):
                if above[i] == above[j] and below[i] == below[j]:
                    above[j] |= 1 << i

        dp = {(1 << n) - 1: 0}

        for pos in range(1, n + 1):
            ndp = {}
            for mask, profit in dp.items():
                bits = mask
                while bits:
                    bit = bits & -bits
                    bits ^= bit
                    i = bit.bit_length() - 1

                    if mask & above[i]:
                        continue

                    nxt = mask ^ bit
                    cand = profit + s[i] * pos
                    if nxt not in ndp or cand > ndp[nxt]:
                        ndp[nxt] = cand
            dp = ndp

        return dp.get(0, 0)
