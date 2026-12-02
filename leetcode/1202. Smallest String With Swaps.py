1202. Smallest String With Swaps


You are given a string s, and an array of pairs of indices in the string pairs where pairs[i] = [a, b] indicates 2 indices(0-indexed) of the string.

You can swap the characters at any pair of indices in the given pairs any number of times.

Return the lexicographically smallest string that s can be changed to after using the swaps.

 

Example 1:

Input: s = "dcab", pairs = [[0,3],[1,2]]
Output: "bacd"
Explaination: 
Swap s[0] and s[3], s = "bcad"
Swap s[1] and s[2], s = "bacd"
Example 2:

Input: s = "dcab", pairs = [[0,3],[1,2],[0,2]]
Output: "abcd"
Explaination: 
Swap s[0] and s[3], s = "bcad"
Swap s[0] and s[2], s = "acbd"
Swap s[1] and s[2], s = "abcd"
Example 3:

Input: s = "cba", pairs = [[0,1],[1,2]]
Output: "abc"
Explaination: 
Swap s[0] and s[1], s = "bca"
Swap s[1] and s[2], s = "bac"
Swap s[0] and s[1], s = "abc"
 

Constraints:

1 <= s.length <= 10^5
0 <= pairs.length <= 10^5
0 <= pairs[i][0], pairs[i][1] < s.length
s only contains lower case English letters.


























class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        n = len(s)

        # Step 1: Initialize DSU
        parent = list(range(n))

        # Step 2: Find function with path compression
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        # Step 3: Union function
        def union(a, b):
            rootA = find(a)
            rootB = find(b)

            if rootA != rootB:
                parent[rootB] = rootA

        # Step 4: Connect all indices
        for a, b in pairs:
            union(a, b)

        # Step 5: Group characters by component
        from collections import defaultdict

        groups = defaultdict(list)

        for i in range(n):
            root = find(i)
            groups[root].append(s[i])

        # Step 6: Sort characters in every group
        for root in groups:
            groups[root].sort(reverse=True)

        # Step 7: Construct the smallest string
        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return ''.join(result)

























import collections


class Solution:
    """Solves LeetCode 1202: Smallest String With Swaps."""

    __slots__ = ()

    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        """Finds the lexicographically smallest string reachable via swap pairs.

        Swapping characters at arbitrary pairs of indices defines an equivalence
        relation. Any set of indices belonging to the same connected component
        can be permuted into any arbitrary order. Thus, for each connected
        component, sorting its characters in ascending order and placing them
        back into the component's sorted index positions produces the optimal
        lexicographical configuration.

        Implements Disjoint Set Union (DSU) with inlined path halving and union
        by rank to group indices without function-call overhead. Isolated
        indices (components of size 1) are skipped entirely, retaining their
        original characters in-place.

        Args:
            s: The source string consisting of lowercase English letters.
            pairs: A list of index pairs [a, b] that may be swapped.

        Returns:
            The lexicographically smallest string obtainable.
        """
        # Fast path: if no swaps are available or string is trivial, return s.
        if not pairs or len(s) <= 1:
            return s

        n: int = len(s)
        parent: list[int] = list(range(n))
        rank: list[int] = [0] * n

        # Inlined Disjoint Set Union with path halving and union by rank.
        for u, v in pairs:
            while u != parent[u]:
                parent[u] = parent[parent[u]]
                u = parent[u]
            while v != parent[v]:
                parent[v] = parent[parent[v]]
                v = parent[v]

            if u != v:
                ru = rank[u]
                rv = rank[v]
                if ru < rv:
                    parent[u] = v
                elif ru > rv:
                    parent[v] = u
                else:
                    parent[v] = u
                    rank[u] = ru + 1

        # Group indices by root component. An index where parent[i] == i and
        # rank[i] == 0 was never involved in any successful union, guaranteeing
        # component size 1 (the character never moves).
        groups: collections.defaultdict[int, list[int]] = (
            collections.defaultdict(list)
        )
        for i in range(n):
            if parent[i] == i and rank[i] == 0:
                continue

            root = i
            while root != parent[root]:
                parent[root] = parent[parent[root]]
                root = parent[root]

            groups[root].append(i)

        # Fast path: if no multi-element components formed, no swaps occurred.
        if not groups:
            return s

        res: list[str] = list(s)

        # For each component, indices in groups[root] are already strictly
        # ascending because range(n) was iterated monotonically. Sort the
        # constituent characters in C and write back to res.
        for idx_list in groups.values():
            chars = [s[idx] for idx in idx_list]
            chars.sort()
            for idx, ch in zip(idx_list, chars):
                res[idx] = ch

        return "".join(res)






















class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        parents = list(range(len(s)))
        rank = [1] * len(s)

        def find(node):
            cur = node

            while cur != parents[cur]:
                parents[cur] = parents[parents[cur]]
                cur = parents[cur]
            
            return cur

        def union(n1, n2):
            p1, p2 = find(n1), find(n2)

            if p1 == p2:
                return 0

            if rank[p1] > rank[p2]:
                parents[p2] = p1
                rank[p1] += rank[p2]
            else:
                parents[p1] = p2
                rank[p2] += rank[p1]

            return 1

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)
        for i in range(len(s)):
            groups[find(i)].append(i)

        res = list(s)
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for i, c in zip(indices, chars):
                res[i] = c

        return "".join(res)























class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a,b in pairs:
            parent[find(a)] = find(b)
        
        groups = defaultdict(list)

        for i in range(len(s)):
            groups[find(i)].append(i)
        
        out = list(s)
        for idx in groups.values():
            for i, ch in zip(idx, sorted(s[i] for i in idx)):
                out[i] = ch
        return "".join(out)
    
