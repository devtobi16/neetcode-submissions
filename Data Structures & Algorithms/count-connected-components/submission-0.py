class Solution:
    from collections import deque
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count = 0
        graph = {}
        queue = deque()
        visited = set()
        for i in range(n):
            graph[i] = []
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)
        for key in graph:
            if key in visited:
                continue
            queue.append(key)
            while queue:
                node = queue.popleft()
                visited.add(node)
                for neighbor in graph[node]:
                    if neighbor in visited:
                        continue
                    queue.append(neighbor)
            count += 1
        return count

        
        
                
        