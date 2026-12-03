1203. Sort Items by Groups Respecting Dependencies


There are n items each belonging to zero or one of m groups where group[i] is the group that the i-th item belongs to and it's equal to -1 if the i-th item belongs to no group. The items and the groups are zero indexed. A group can have no item belonging to it.

Return a sorted list of the items such that:

The items that belong to the same group are next to each other in the sorted list.
There are some relations between these items where beforeItems[i] is a list containing all the items that should come before the i-th item in the sorted array (to the left of the i-th item).
Return any solution if there is more than one solution and return an empty list if there is no solution.

 

Example 1:



Input: n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3,6],[],[],[]]
Output: [6,3,4,1,5,2,0,7]
Example 2:

Input: n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3],[],[4],[]]
Output: []
Explanation: This is the same as example 1 except that 4 needs to be before 6 in the sorted list.
 

Constraints:

1 <= m <= n <= 3 * 104
group.length == beforeItems.length == n
-1 <= group[i] <= m - 1
0 <= beforeItems[i].length <= n - 1
0 <= beforeItems[i][j] <= n - 1
i != beforeItems[i][j]
beforeItems[i] does not contain duplicates elements.




























from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        itemGraph = [[] for _ in range(n)]
        itemIndegree = [0] * n

        groupGraph = [[] for _ in range(m)]
        groupIndegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:

                itemGraph[prev].append(i)
                itemIndegree[i] += 1

                if group[prev] != group[i]:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        def topoSort(graph, indegree, size):

            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(result) == size:
                return result

            return []

        sortedItems = topoSort(
            itemGraph, itemIndegree, n
        )

        if not sortedItems:
            return []

        sortedGroups = topoSort(
            groupGraph, groupIndegree, m
        )

        if not sortedGroups:
            return []

        groupItems = [[] for _ in range(m)]

        for item in sortedItems:
            groupItems[group[item]].append(item)

        answer = []

        for g in sortedGroups:
            answer.extend(groupItems[g])

        return answer

























class Solution:
    def sortItems(self, n, m, group, beforeItems):
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]
        item_degree = [0] * n
        group_degree = [0] * m
        for item, requirements in enumerate(beforeItems):
            current = group[item]
            for previous in requirements:
                other = group[previous]
                if other == current:
                    item_graph[previous].append(item)
                    item_degree[item] += 1
                else:
                    group_graph[other].append(current)
                    group_degree[current] += 1
        def order(graph, degree):
            queue = [i for i, count in enumerate(degree) if count == 0]
            for node in queue:
                for other in graph[node]:
                    degree[other] -= 1
                    if degree[other] == 0:
                        queue.append(other)
            return queue if len(queue) == len(graph) else []
        groups = order(group_graph, group_degree)
        items = order(item_graph, item_degree)
        if not groups or not items:
            return []
        buckets = [[] for _ in range(m)]
        for item in items:
            buckets[group[item]].append(item)
        return [item for identifier in groups for item in buckets[identifier]]

























from collections import deque

class Solution:
    def sortItems(
        self,
        n: int,
        m: int,
        group: list[int],
        beforeItems: list[list[int]]
    ) -> list[int]:

        for i in range(n):

            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        for item in range(n):

            for prev in beforeItems[item]:

                if group[item] == group[prev]:

                    item_graph[prev].append(item)
                    item_indegree[item] += 1

                else:

                    group_graph[group[prev]].append(
                        group[item]
                    )

                    group_indegree[group[item]] += 1

        def topological_sort(graph, indegree):

            queue = deque(
                i for i in range(len(indegree))
                if indegree[i] == 0
            )

            order = []

            while queue:

                node = queue.popleft()
                order.append(node)

                for nei in graph[node]:

                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        queue.append(nei)

            return order

        item_order = topological_sort(
            item_graph,
            item_indegree
        )

        if len(item_order) != n:
            return []

        group_order = topological_sort(
            group_graph,
            group_indegree
        )

        if len(group_order) != m:
            return []

        items_by_group = [[] for _ in range(m)]

        for item in item_order:
            items_by_group[group[item]].append(item)

        answer = []

        for g in group_order:
            answer.extend(items_by_group[g])

        return answer

























from collections import deque
class Solution:
    def topoSort(self,successors:list[list[int]],predecessor_count:list[int],num_nodes:int)->list[int]:
        order = []
        nodes_with_no_predecessor = deque(node for node in range(num_nodes) if not predecessor_count[node])

        while nodes_with_no_predecessor:
            node = nodes_with_no_predecessor.popleft()
            order.append(node)
            for successor in successors[node]:
                predecessor_count[successor]-=1
                if predecessor_count[successor]==0:
                    nodes_with_no_predecessor.append(successor)
        
        return order if len(order)==num_nodes else []

    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for item in range(n):
            if group[item] ==-1:
                group[item] = m
                m+=1
        successors_group,successors_item = [[] for _ in range(m)], [[] for _ in range(n) ]
        predecessors_count_group,predecessors_count_item = [0]*m , [0]*n

        for item in range(n):
            current_group = group[item]
            for before in beforeItems[item]:
                before_group = group[before]
                if current_group==before_group:
                    successors_item[before].append(item)
                    predecessors_count_item[item]+=1
                else:
                    successors_group[before_group].append(current_group)
                    predecessors_count_group[current_group]+=1
        
        groups_order = self.topoSort(successors_group,predecessors_count_group,m)
        items_order = self.topoSort(successors_item,predecessors_count_item,n)

        if not groups_order or not items_order:
            return []
        
        items_grouped = [[] for _ in range(m)]
        for item in items_order:
            items_grouped[group[item]].append(item)
        
        result = []
        for grp in groups_order:
            result.extend(items_grouped[grp])
        
        return result


























class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        result =[]
        # invidualize ungrouped tasks
        next_group = m
        for i in range(len(group)):
            if group[i] == -1:
                group[i] = next_group
                next_group+=1
        
        m = next_group

        # create group graph
        group_graph = [set() for i in range(m)]
        for i in range(n):
            task_group = group[i]
            for j in beforeItems[i]:
                if task_group != group[j]:
                    group_graph[task_group].add(group[j])

        
        # search for cicles
        white = 1
        gray = 2
        black = 3

        def dfs(node, graph,topo):
            colors[node] = gray

            for i in graph[node]:
                if colors[i] == gray:
                    return False
                if colors[i] == white:
                    if not dfs(i, graph, topo):
                        return False
            colors[node] = black
            topo.append(node)
            return True

        # tasks
        colors =[white] * n
        tasks_topological = []
        for i in range(n):
            if colors[i] != white:
                continue
            
            if not dfs(i, beforeItems, tasks_topological):
                return []
        
        # groups
        colors =[white] * m
        groups_topological = []
        for i in range(m):
            if colors[i] != white:
                continue
            
            if not dfs(i, group_graph,groups_topological):
                return []
        
        dic = {}
        for i in tasks_topological:
            if not dic.get(group[i]):
                dic[group[i]] = [i]
                continue
            dic[group[i]].append(i)

        
        for i in groups_topological:
            if dic.get(i):
                result.extend(dic[i])
        return result
        
        

                
