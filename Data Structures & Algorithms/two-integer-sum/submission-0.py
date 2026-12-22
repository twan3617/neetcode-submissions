class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        memory = {}
        for ind, val in enumerate(nums):
            pair = target - val 
            potential = memory.get(pair)
            if potential is not None:
                return [potential, ind]
            else: 
                memory[val] = ind
        raise ValueError("broken")