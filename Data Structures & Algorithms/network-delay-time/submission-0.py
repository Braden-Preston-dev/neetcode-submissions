class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        graph = defaultdict(list)
        # build the graph
        for source, target, time in times:
            graph[source].append([target, time])

        distances = {node: float('inf') for node in range(1, n + 1)}
        distances[k] = 0

        min_heap = [(k, 0)]

        while min_heap:
            node, dist = heapq.heappop(min_heap)

            if dist > distances[node]:
                continue
            
            for neighbor, time in graph[node]:
                new_dist = dist + time

                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    heapq.heappush(min_heap, (neighbor, new_dist))
        
        print(distances)
        res = max(distances.values())
        return res if not math.isinf(res) else -1

