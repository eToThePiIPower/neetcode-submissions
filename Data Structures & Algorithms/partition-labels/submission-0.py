class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_pos = {char: idx for idx, char in enumerate(s)}

        res = []
        max_last_pos = part_start = 0
        for idx, c in enumerate(s):
            max_last_pos = max(max_last_pos, last_pos[c])
            if max_last_pos == idx:
                part_size = idx - part_start + 1
                res.append(part_size)
                part_start = idx + 1
        return res

