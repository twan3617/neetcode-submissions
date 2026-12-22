class DynamicArray:
    
    def __init__(self, capacity: int):
        assert capacity > 0, "capacity 0 or lower"
        self.capacity = capacity
        self.array = [None] * capacity
        self.end = 0 # end starts at none

    def get(self, i: int) -> int:
        return self.array[i]


    def set(self, i: int, n: int) -> None:
        self.array[i] = n
        if self.end < i: 
            self.end = i
        return None

    def pushback(self, n: int) -> None:
        end_index = self.end + 1
        if end_index > self.capacity: 
            self.resize()

        self.array[self.end] = n
        self.end = end_index
        return None

    def popback(self) -> int:
        popped_value = self.array[self.end - 1]
        self.array[self.end - 1] = None
        self.end += -1
        return popped_value
 

    def resize(self) -> None:
        new_capacity = self.capacity * 2
        new_array = [None] * new_capacity

        new_array[:self.capacity] = self.array

        self.capacity = new_capacity 
        self.array = new_array
    
        return None


    def getSize(self) -> int:
        return self.end
    
    def getCapacity(self) -> int:
        return self.capacity
