class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj_list = defaultdict(list)

        for course, prereq in prerequisites:
            adj_list[course].append(prereq)

        visited = set()
        cycle = set()
        def dfs(course):
            if course in cycle:
                return True
            if course in visited:
                return False
            cycle.add(course)
            for prereq in adj_list[course]:
                if prereq in visited:
                    continue
                if dfs(prereq):
                    return True
            cycle.remove(course)
            visited.add(course)
            return False

        for course in range(numCourses):
            if dfs(course):
                return False

        return True