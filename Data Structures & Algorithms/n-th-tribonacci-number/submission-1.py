class Solution:
    def tribonacci(self, n: int) -> int:
        dp = {}
        
        def do(n: int) -> int:
            match n:
                case 0: return 0
                case 1 | 2: return 1
            if not n in dp: dp[n] = do(n-1) + do(n-2) + do(n-3)
            return dp[n]
        
        return do(n)
