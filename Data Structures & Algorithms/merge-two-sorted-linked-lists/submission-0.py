# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Get starting node and node 
        default = ListNode()
        init = default

        # Make sure lists are non empty
        while list1 and list2:
            # get list1 if smaller value
            if list1.val < list2.val:
                init.next = list1
                list1 = list1.next
            # get list2 if smaller value
            else:
                init.next = list2
                list2 = list2.next
            init = init.next

        # list1 empty, append all of list2
        if list2:
            init.next = list2
        # list2 empty, append all of list1
        if list1:
            init.next = list1
        # done with both lists, return head
        return default.next

            

        