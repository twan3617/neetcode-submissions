class Solution:
    def maxArea(self, heights: List[int]) -> int:
        

        # form two vectors heights, dist
        # finding max(min(hi, hj) * (j - i))

        highest = 0
        i = 0
        j = len(heights) - 1
        while i < j: 
            h_i = heights[i]
            h_j = heights[j]
            obs = min(h_i, h_j) * (j - i)
            if obs > highest: 
                highest = obs
            
            if h_i > h_j: 
                j -= 1
            else: 
                i += 1
        
        return highest
