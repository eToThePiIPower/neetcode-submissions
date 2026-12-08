class Solution:
    def tribonacci(self, n: int) -> int:
        match n:
            case 0: return 0
            case 1: return 1
        prev2, prev1, curr = 0, 1, 1
        for _ in range(2, n):
            curr, prev1, prev2 = curr + prev1 + prev2, curr, prev1
        return curr
