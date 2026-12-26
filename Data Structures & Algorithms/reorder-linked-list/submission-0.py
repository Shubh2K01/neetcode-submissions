# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return None
        #1 Split list in half by slow fast pointer
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        list2 = slow.next
        slow.next = None
        list1 = head
        
        #2 Reverse List 2
        prev = front = None
        while list2:
            front = list2.next
            list2.next = prev
            prev = list2
            list2 = front
        list2 = prev

        while list1 and list2:
            front1 = list1.next
            list1.next = list2
            list1 = front1
            front2 = list2.next
            list2.next = list1
            list2 = front2
   