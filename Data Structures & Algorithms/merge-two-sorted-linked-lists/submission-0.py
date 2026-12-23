class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()       # placeholder at the start
        merge = dummy            # merge always points to the LAST node built

        while list1 and list2:
            if list1.val < list2.val:
                merge.next = ListNode(list1.val)   # attach after the last node
                list1 = list1.next                 # move forward in list1
            else:
                merge.next = ListNode(list2.val)
                list2 = list2.next
            merge = merge.next                     # move merge to the new last node

        merge.next = list1 or list2    # attach whatever is left over (already sorted)
        return dummy.next              # skip the placeholder