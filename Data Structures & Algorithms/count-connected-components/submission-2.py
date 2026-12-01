class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj_list = defaultdict(list)

        for v1, v2 in edges:
            adj_list[v1].append(v2)
            adj_list[v2].append(v1)

        visited = set()
        def dfs(node, prev):
            if node in visited:
                return
            visited.add(node)
            for neighbor in adj_list[node]:
                if neighbor == prev:
                    continue
                dfs(neighbor, node)
            return
            
        res = 0
        for node in range(n):
            if node in visited:
                continue
            dfs(node, None)
            res += 1

        return res