from math import inf
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)

        dists = [[0] * n for _ in range(n)]
        for i, (x1, y1) in enumerate(points):
            for j in range(i + 1, n):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                dists[i][j] = dists[j][i] = dist
        
        min_dist = [inf] * n
        inGraph = [False] * n
        min_dist[0] = 0
        total_cost = 0

        for _ in range(n):
            current_node = -1
            for node in range(n):
                if not inGraph[node] and (current_node == -1 or min_dist[node] < min_dist[current_node]):
                    current_node = node
            inGraph[current_node] = True
            total_cost += min_dist[current_node]

            for neighbor in range(n):
                if not inGraph[neighbor]:
                    min_dist[neighbor] = min(min_dist[neighbor], dists[current_node][neighbor])
        
        return total_cost