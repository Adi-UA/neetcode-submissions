class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        mp=defaultdict(list)
        for course, prereq in prerequisites:
            mp[course].append(prereq)
        visited=set()

        def dfs(course):
            if mp[course]==[]:
                return True
            if course in visited:
                return False
            visited.add(course)
            for prereq in mp[course]:
                if not dfs(prereq):
                    return False
            
            visited.remove(course)
            mp[course]=[]
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False
        return True