# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        answer = ListNode(0)
        q = answer
        jinwei = 0

        while l1 or l2 or jinwei:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            total = val1 + val2 + jinwei
            jinwei = total // 10
            dandu_ans = total % 10

            q.next = ListNode(dandu_ans)
            q = q.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return answer.next
