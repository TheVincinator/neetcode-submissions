class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj_list = defaultdict(list)
        
        for v1, v2 in edges:
            adj_list[v1].append(v2)
            adj_list[v2].append(v1)

        visited = set()
        cycle = set()
        def dfs(node, prev):
            if node in cycle:
                return True
            if node in visited:
                return False
            cycle.add(node)
            for neighbor in adj_list[node]:
                if neighbor == prev:
                    continue
                if dfs(neighbor, node):
                    return True
            cycle.remove(node)
            visited.add(node)
            return False

        if dfs(0, None):
            return False
        
        if len(visited) != len(adj_list):
            return False

        return True

