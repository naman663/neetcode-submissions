# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # create starter node that connects to head
        starter_node = ListNode()
        starter_node.next = head

        # left pointer starts at starter node
        lp = starter_node
    
        # right pointer starts n nodes after head
        rp = head
        n_iter = 0
        while n_iter < n:
            rp = rp.next
            n_iter += 1
        
        # when right pointer reaches null, detach lp 
        while rp:
            lp = lp.next
            rp = rp.next
        
        lp.next = lp.next.next

        # return starter_node.next
        return starter_node.next

        
        