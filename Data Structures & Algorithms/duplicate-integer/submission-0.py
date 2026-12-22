class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        visited = {}
        for num in nums:
            if visited.get(num) is None: 
                visited[num] = True
            else: 
                return True
        return False
        
        