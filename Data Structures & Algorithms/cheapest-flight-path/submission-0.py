from math import inf

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [inf] * n
        prices[src] = 0

        for i in range(k + 1):
            prices_tmp = prices.copy()
            for f_src, f_dst, price in flights:
                prices[f_dst] = min(prices[f_dst], prices_tmp[f_src] + price)
        
        if prices[dst] == inf:
            return -1
        return prices[dst]
