class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = {chr(i): 0 for i in range(ord("A"), ord("Z") + 1)}
        for task in tasks: counts[task] += 1
        max_freq = max(counts.values())
        num_max = sum(1 for count in counts.values() if count == max_freq)
        min_time = max(len(tasks), (max_freq - 1) * (n + 1) + num_max)
        return min_time