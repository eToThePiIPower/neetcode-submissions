class Solution:
    def myPow(self, x: float, n: int) -> float:
        def fast_pow(base: float, exp: int) -> float:
            res = 1.0
            while exp > 0:
                if exp & 1:
                    res *= base
                base *= base
                exp >>= 1
            return res
        if n >= 0:
            return fast_pow(x, n)
        else:
            return 1.0 / fast_pow(x, -n)