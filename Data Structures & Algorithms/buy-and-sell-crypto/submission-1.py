class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # just do the stupid first
        # highest = [float("-inf")] * len(prices)
        # for i, p in enumerate(prices): 
        #     for p2 in prices[i+1:]:
        #         diff = p2 - p
        #         if diff > highest[i]:
        #             highest[i] = diff

        lowest = float("inf")
        profit = float("-inf")
        # keep trakc of minimum price thus far... rember it starts with pairwise...
        for p in prices: 
            potential_profit = max(0, p - lowest)
            lowest = min(lowest, p)

            if potential_profit > profit: 
                profit = potential_profit
                

        return max(0, profit)


        