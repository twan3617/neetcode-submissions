class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums_sorted = sorted(nums) # O(nlogn)

        output = []

        for i, num in enumerate(nums_sorted):
            if i > 0 and num == nums_sorted[i - 1]:
                continue

            found = two_sum_sorted(nums_sorted, -num, i + 1)
            output.extend([num] + pair for pair in found)

        return output
        
def two_sum_sorted(numbers: List[int], target: int, start_i: int) -> List[int]: 
    end_index = len(numbers)
    i = start_i
    j = end_index - 1

    found = []
    while i < j: 
        n_i = numbers[i]
        n_j = numbers[j]
        output = n_i + n_j

        if output == target:
            found.append([n_i, n_j])

            while i < j and n_i == numbers[i]:
                i += 1

            while i < j and n_j == numbers[j]:
                j -= 1
        
        elif output > target:
            j -= 1
        else:
            i += 1
    return found