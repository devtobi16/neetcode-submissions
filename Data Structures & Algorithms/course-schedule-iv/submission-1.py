class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: list[list[int]], queries: list[list[int]]) -> list[bool]:

        parents = [set() for j in range(numCourses)]
        graph = [set() for i in range(numCourses)]
        indegree = [0] * numCourses
        output = []
        for req, course in prerequisites:
            graph[req].add(course)
            indegree[course] += 1
        queue = [el for el in range(len(indegree)) if indegree[el] == 0]
        
        while queue:
            node = queue.pop(0)
            for neighbor in graph[node]:
                if indegree[neighbor] > 0:
                    indegree[neighbor] -= 1
                    parents[neighbor].add(node)
                    parents[neighbor].update(parents[node])
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)
        print(parents)
        for req, course in queries:
            if req in parents[course]:
                output.append(True)
            else:
                output.append(False)
        return output

