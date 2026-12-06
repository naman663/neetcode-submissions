# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # Standard way 
        # s = set()
        # # while true, add each node to hash set
        # # if head.next is in s, return true
        # while head:
        #     if head not in s:
        #         s.add(head)
        #     else:
        #         return True
            
        #     head = head.next
        
        # return False

        # Slow fast pointer
        # slow increments one, fast increments two
        # if slow and fast equal each other, return true
        # outside of loop, return false
        slow = head
        fast = head

        # make sure current and next node exist
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            # cycle detected
            if slow is fast:
                return True
        
        return False

        
        