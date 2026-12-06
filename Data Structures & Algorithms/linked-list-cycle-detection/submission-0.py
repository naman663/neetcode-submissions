# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        s = set()

        # while true, add each node to hash set
        # if head.next is in s, return true
        while head:
            if head not in s:
                s.add(head)
            else:
                return True
            
            head = head.next
        
        return False
        
        