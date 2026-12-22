class LinkedList:
    
    def __init__(self):
        self.linked_list = None
        self.head = None
        self.tail = None
        self.tail_i = 0

    
    def get(self, index: int) -> int:
        if index >= self.tail_i: 
            return -1

        curr_node = self.head

        for _ in range(index):
            curr_node = curr_node.next

        return curr_node.val        



    def insertHead(self, val: int) -> None:
        new_node = Node(val, next = self.head)
        self.head = new_node

        if self.tail is None: 
            self.tail = self.head
        self.tail_i += 1


    def insertTail(self, val: int) -> None:
        new_node = Node(val)

        if self.tail is not None: 
            self.tail.next = new_node
        if self.head is None: 
            self.head = new_node
        self.tail = new_node
        self.tail_i += 1

    def remove(self, index: int) -> bool:

        if index >= self.tail_i: 
            return False
        if index == 0: 
            self.head = self.head.next
            self.tail_i += -1
            return True

        curr_pos: int = 0
        curr_node: Node = self.head

        while curr_pos < index: 
            curr_pos += 1
            prev_node = curr_node

            if curr_node.next is not None: 
                curr_node = curr_node.next
            
        prev_node.next = curr_node.next
        if curr_node.next is None: 
            self.tail = prev_node

        self.tail_i += -1
        
        return True

    def getValues(self) -> List[int]:
        return_list = []
        curr_node = self.head
        while curr_node is not None: 
            return_list.append(curr_node.val)
            curr_node = curr_node.next
        
        return return_list

class Node: 
    def __init__(self, val: int, next: "Node | None" = None):
        self.val = val 
        self.next = next