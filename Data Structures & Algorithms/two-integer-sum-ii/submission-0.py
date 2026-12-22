class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        end_index = len(numbers)
        i = 0
        j = end_index - 1
        while i < j: 
            n_i = numbers[i]
            n_j = numbers[j]
            output = n_i + n_j

            if output == target: 
                return [i + 1, j + 1]
            
            if output > target: 
                j += -1
            else: 
                i += 1


