# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:

        if len(pairs) == 0: 
            return []
        sorted = []
        unsorted = pairs.copy()

        output = [unsorted.copy()] # start with everything first

        while len(unsorted) != 0:
            next_unsorted = unsorted.pop(0)
            key_unsorted = next_unsorted.key

            if len(sorted) == 0: 
                sorted.append(next_unsorted)
                continue
            else: 
                index = 0
                key_sorted_at_index = sorted[index].key
                while index < len(sorted) and sorted[index].key <= key_unsorted:
                    index += 1

                sorted.insert(index, next_unsorted)
            output.append(sorted + unsorted) 
        assert len(output) == len(pairs)

        return output