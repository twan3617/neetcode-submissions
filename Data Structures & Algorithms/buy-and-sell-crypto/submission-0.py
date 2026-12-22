class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # just do the stupid first
        highest = [float("-inf")] * len(prices)
        for i, p in enumerate(prices): 
            for p2 in prices[i+1:]:
                diff = p2 - p
                if diff > highest[i]:
                    highest[i] = diff

        return max(0, max(highest))


        