# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # store in array 
        node_array = []

        while head:
            node_array.append(head)
            head = head.next
        
        # two pointer until lp exceeds rp
        lp = 0
        rp = len(node_array) - 1

        while lp < rp:
            node_array[lp].next = node_array[rp]
            lp += 1
            node_array[rp].next = node_array[lp]
            rp -= 1
        

        node_array[lp].next = None
        
        
