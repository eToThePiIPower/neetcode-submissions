import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjacencies = defaultdict(list)
        for source, dest, time in times:
            adjacencies[source].append((dest, time))
        heap = [(0, k)]
        shortest = {} # shortest path for each node

        # in a min-heap the min distance for each node comes first
        # since there are no negative weights, no smaller distance can
        # be added to the heap later
        while heap:
            dist, node = heapq.heappop(heap)
            if node in shortest: continue # already visited
            shortest[node] = dist
            
            for neighbor, time in adjacencies[node]:
                if neighbor not in shortest:
                    heapq.heappush(heap, (dist + time, neighbor))

        if len(shortest) != n: return -1
        return max(shortest.values())