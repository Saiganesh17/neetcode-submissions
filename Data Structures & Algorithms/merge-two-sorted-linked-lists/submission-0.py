
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        dummy = ListNode()
        curr = dummy

        l1 = list1
        l2 = list2

        while l1 and l2:
            if l1.val <= l2.val:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next

            curr = curr.next

        # Attach remaining nodes
        if l1:
            curr.next = l1
        else:
            curr.next = l2

        return dummy.next
        #time and space is O(n+m) and O(1) respectively