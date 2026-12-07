You are given a 0-indexed 2D integer array pairs where pairs[i] = [starti, endi]. An arrangement of pairs is valid if for every index i where 1 <= i < pairs.length, we have endi-1 == starti.

Return any valid arrangement of pairs.

Note: The inputs will be generated such that there exists a valid arrangement of pairs.

from collections import defaultdict

class Solution:
    def validArrangement(self, pairs):
        graph = defaultdict(list)
        indeg = defaultdict(int)
        outdeg = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            outdeg[u] += 1
            indeg[v] += 1

        start = pairs[0][0]

        for node in outdeg:
            if outdeg[node] - indeg[node] == 1:
                start = node
                break

        path = []

        def dfs(u):
            while graph[u]:
                v = graph[u].pop()
                dfs(v)
            path.append(u)

        dfs(start)

        path.reverse()

        ans = []
        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])

        return ans
