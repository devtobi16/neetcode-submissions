import heapq
class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        total = 0
        visited = set()
        minHeap = []
        heapq.heapify(minHeap)
        graph = [[]for i in range(n)]
        for src, dst, length in edges:
            graph[src].append((dst, length))
            graph[dst].append((src,length))
        visited.add(0)
        for neighbor in graph[0]:
            dst, length = neighbor
            heapq.heappush(minHeap, (length, dst))
        while minHeap and len(visited)!= n:
            length, dst = heapq.heappop(minHeap)
            if dst in visited:
                continue
            else:
                total += length
                visited.add(dst)
                for dst,length in graph[dst]:
                    heapq.heappush(minHeap, (length,dst))
        if len(visited) == n:
            return total
        return -1
    



