# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        # a nicer solution without all the checking 
        # apparently - floyd's cycle detection algorithm
        fast = slow = head

        while fast and fast.next: # checks for Nones
            slow = slow.next
            fast = fast.next.next

            if slow is fast: 
                return True
        
        return False

        # if head is None or head.next is None or head.next.next is None: 
        #     return False
        
        # p1 = head
        # p2 = head.next.next

        # if p1 == p2:
        #     return True

        # while p1 != p2:
        #     print(p1.val, p2.val)

        #     p1 = p1.next

        #     if p1 is None:
        #         return False
            
        #     if p2.next is None: 
        #         return False

        #     p2 = p2.next.next

        #     if p2 is None: 
        #         return False
            
        #     if p1 == p2: 
        #         return True

        # this is O(n) i think...
        

