#Data Structure: Linked List
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def merge_lists(l1, l2):
        dummy = tail = ListNode(0)
        while l1 and l2:
            if l1.val < l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next
        tail.next = l1 or l2
        return dummy.next

    print(merge_lists([1,2,4], [1,3,4]))
#Why: Linked list merging uses pointers, no extra space.
 #Time: O(m+n), Space: O(1)