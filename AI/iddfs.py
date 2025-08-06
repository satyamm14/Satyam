from collections import defaultdict

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = defaultdict(list)

    def addEdge(self, u, v):
        self.graph[u].append(v)

    def DLS(self, src, target, maxDepth, path):
        path.append(src)
        if src == target:
            return True, path
        if maxDepth <= 0:
            path.pop()
            return False, []
        for neighbor in self.graph[src]:
            found, result_path = self.DLS(neighbor, target, maxDepth - 1, path)
            if found:
                return True, result_path
        #path.pop()
        return False, []

    def IDDFS(self, src, target, maxDepth):
        maxDepth = 0
        while True:  
            path = []
            found, result_path = self.DLS(src, target, maxDepth, path)
            if found:
                return True, result_path
            if maxDepth > self.V:  
                return False, []
            maxDepth += 1

# Graph setup
g = Graph(7)
g.addEdge(0, 1)
g.addEdge(0, 2)
g.addEdge(1, 3)
g.addEdge(1, 4)
g.addEdge(2, 5)
g.addEdge(2, 6)
g.addEdge(3, 7)
g.addEdge(4, 9)
g.addEdge(7, 8)

target = int(input("Target: "))
maxDepth = int(input("Max Depth: " ))
src = 0

# DLS
dfsPath = []
dlsFound, dfsPath = g.DLS(src, target, maxDepth, dfsPath)

if dlsFound:
    print("DLS: Target is reachable from source")
    print("DLS Path:", dfsPath)
else:
    print("DLS: Target is NOT reachable from source")

# IDDFS
iddfsFound, iddfsPath = g.IDDFS(src, target, maxDepth)

if iddfsFound:
    print("IDDFS: Target is reachable from source")
    print("IDDFS Path:", iddfsPath)
else:
    print("IDDFS: Target is NOT reachable from source")
