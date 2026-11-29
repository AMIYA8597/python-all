2076. Process Restricted Friend Requests
Hard
Topics
premium lock icon
Companies
Hint
You are given an integer n indicating the number of people in a network. Each person is labeled from 0 to n - 1.

You are also given a 0-indexed 2D integer array restrictions, where restrictions[i] = [xi, yi] means that person xi and person yi cannot become friends, either directly or indirectly through other people.

Initially, no one is friends with each other. You are given a list of friend requests as a 0-indexed 2D integer array requests, where requests[j] = [uj, vj] is a friend request between person uj and person vj.

A friend request is successful if uj and vj can be friends. Each friend request is processed in the given order (i.e., requests[j] occurs before requests[j + 1]), and upon a successful request, uj and vj become direct friends for all future friend requests.

Return a boolean array result, where each result[j] is true if the jth friend request is successful or false if it is not.

Note: If uj and vj are already direct friends, the request is still successful.

 

Example 1:

Input: n = 3, restrictions = [[0,1]], requests = [[0,2],[2,1]]
Output: [true,false]
Explanation:
Request 0: Person 0 and person 2 can be friends, so they become direct friends. 
Request 1: Person 2 and person 1 cannot be friends since person 0 and person 1 would be indirect friends (1--2--0).
Example 2:

Input: n = 3, restrictions = [[0,1]], requests = [[1,2],[0,2]]
Output: [true,false]
Explanation:
Request 0: Person 1 and person 2 can be friends, so they become direct friends.
Request 1: Person 0 and person 2 cannot be friends since person 0 and person 1 would be indirect friends (0--2--1).
Example 3:

Input: n = 5, restrictions = [[0,1],[1,2],[2,3]], requests = [[0,4],[1,2],[3,1],[3,4]]
Output: [true,false,true,false]
Explanation:
Request 0: Person 0 and person 4 can be friends, so they become direct friends.
Request 1: Person 1 and person 2 cannot be friends since they are directly restricted.
Request 2: Person 3 and person 1 can be friends, so they become direct friends.
Request 3: Person 3 and person 4 cannot be friends since person 0 and person 1 would be indirect friends (0--4--3--1).
 

Constraints:

2 <= n <= 1000
0 <= restrictions.length <= 1000
restrictions[i].length == 2
0 <= xi, yi <= n - 1
xi != yi
1 <= requests.length <= 1000
requests[j].length == 2
0 <= uj, vj <= n - 1
uj != vj































class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:

        # Step 1: Initialize DSU
        parent = list(range(n))
        rank = [0] * n

        # Step 2: Find function with path compression
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        # Step 3: Union function with union by rank
        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x == root_y:
                return

            if rank[root_x] < rank[root_y]:
                parent[root_x] = root_y

            elif rank[root_x] > rank[root_y]:
                parent[root_y] = root_x

            else:
                parent[root_y] = root_x
                rank[root_x] += 1

        # Step 4: Process every friend request
        result = []

        for u, v in requests:

            root_u = find(u)
            root_v = find(v)

            # Already in the same group
            if root_u == root_v:
                result.append(True)
                continue

            # Step 5: Check all restrictions
            can_be_friends = True

            for x, y in restrictions:

                root_x = find(x)
                root_y = find(y)

                # Would merging u and v violate a restriction?
                if ((root_u == root_x and root_v == root_y) or
                    (root_u == root_y and root_v == root_x)):

                    can_be_friends = False
                    break

            # Step 6: Accept or reject the request
            if can_be_friends:
                union(root_u, root_v)
                result.append(True)
            else:
                result.append(False)

        return result





















class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        # Initialize the Union-Find
        fa = list(range(n))  # fa[i] = i
        size = [1] * n

        def find(x: int) -> int:
            if fa[x] != x:
                fa[x] = find(fa[x])
            return fa[x]

        # ban[i][x] indicates that the component with representative i
        # cannot be merged with the component with representative x
        ban = [set() for _ in range(n)]
        # Initialize the pairs of components that cannot be merged
        for x, y in restrictions:
            ban[x].add(y)
            ban[y].add(x)  # Bidirectional

        ans = [False] * len(requests)
        for i, (u, v) in enumerate(requests):
            # Merge the component with representative u
            # with the component with representative v
            u, v = find(u), find(v)
            if u == v:  # Already merged
                ans[i] = True
                continue
            if v in ban[u]:  # Cannot be merged
                continue

            # Union by size: always merge the smaller component into the larger one
            if size[u] > size[v]:
                u, v = v, u

            # After merging u into v, any component that cannot be merged with u
            # also cannot be merged with v
            for x in ban[u]:
                ban[v].add(x)
                ban[x].discard(u)  # Remove the old representative
                ban[x].add(v)  # Add the new representative

            fa[u] = v  # Merge the components in the Union-Find
            size[v] += size[u]
            ans[i] = True

        return ans
























from collections import defaultdict

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        restrict = defaultdict(set)
        for a, b in restrictions:
            restrict[a].add(b)
            restrict[b].add(a)

        parent = [i for i in range(n)]
        rank = [0 for _ in range(n)]

        def get_ancestor(person):
            while parent[person] != person:
                parent[person] = parent[parent[person]]  # path compression
                person = parent[person]
            return person

        def can_make_friends(root_p, root_o):
            # resolve stored ids to their current roots
            for non_friend in restrict[root_p]:
                if get_ancestor(non_friend) == root_o:
                    return False
            return True

        def union_friends(person, other):
            root_p = get_ancestor(person)
            root_o = get_ancestor(other)

            if root_p == root_o:          # already friends
                return True

            if not can_make_friends(root_p, root_o):
                return False

            # union by rank
            if rank[root_p] < rank[root_o]:
                root_p, root_o = root_o, root_p
            parent[root_o] = root_p
            if rank[root_p] == rank[root_o]:
                rank[root_p] += 1

            # merge restrictions into the new root (use roots, not person/other)
            restrict[root_p] |= restrict[root_o]
            restrict[root_o].clear()
            return True

        return [union_friends(a, b) for a, b in requests]

























class Solution:
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))
        size = [1] * n
        blocked = [set() for _ in range(n)]

        for u, v in restrictions:
            blocked[u].add(v)
            blocked[v].add(u)

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def conflicts(a: int, b: int) -> bool:
            # Resolve roots lazily and check if `b` is in `a`'s conflict set
            resolved = {find(w) for w in blocked[a]}
            resolved.discard(a)
            blocked[a] = resolved
            return b in resolved

        ans: List[bool] = []
        for a, b in requests:
            ra, rb = find(a), find(b)
            if ra == rb:
                ans.append(True)
                continue
            if conflicts(ra, rb) or conflicts(rb, ra):
                ans.append(False)
                continue

            # Union by size: attach smaller component under larger one
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]

            # Small-to-large merge on conflict sets
            if len(blocked[ra]) < len(blocked[rb]):
                blocked[ra], blocked[rb] = blocked[rb], blocked[ra]

            for w in blocked[rb]:
                rw = find(w)
                if rw != ra:
                    blocked[ra].add(rw)
                    blocked[rw].discard(rb)
                    blocked[rw].add(ra)

            blocked[rb].clear()
            ans.append(True)

        return ans





















class Solution:
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))
        size = [1] * n
        blocked = [bytearray(n) for _ in range(n)]

        for u, v in restrictions:
            if u != v:
                blocked[u][v] = 1
                blocked[v][u] = 1

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        ans = []
        append = ans.append

        for a, b in requests:
            ra = find(a)
            rb = find(b)

            if ra == rb:
                append(True)
                continue

            if blocked[ra][rb]:
                append(False)
                continue

            append(True)

            if size[ra] < size[rb]:
                ra, rb = rb, ra

            parent[rb] = ra
            size[ra] += size[rb]

            row_a = blocked[ra]
            row_b = blocked[rb]
            for x in range(n):
                if row_b[x]:
                    row_b[x] = 0
                    blocked[x][rb] = 0
                    if x != ra:
                        row_a[x] = 1
                        blocked[x][ra] = 1
            row_a[ra] = 0
            row_a[rb] = 0

        return ans
