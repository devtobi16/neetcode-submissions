class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        parents = list(range(0,len(edges)+1))
        n = len(parents)
        sizes = [1]*n
        results = [True] * n

        def union(x,y):
            rootX = find(x)
            rootY = find(y)
            if rootX == rootY:
                return False
            if sizes[rootX] < sizes[rootY]:
                rootX, rootY = rootY, rootX
            parents[rootY] = parents[rootX]
            sizes[rootX] += sizes[rootY]
        
        def find(x):
            if parents[x] != x:
                parents[x] = find(parents[x])
            return parents[x]

        for i in range(len(edges)):
            x,y = edges[i]
            results[i] = union(x,y)
            if results[i] == False:
                expectedResult = i
        print(results)
        return edges[expectedResult]

        