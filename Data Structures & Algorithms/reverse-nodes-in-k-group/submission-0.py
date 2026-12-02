# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def reverse_list(node: Optional[ListNode]) -> Optional[ListNode]:
            dummy_head = ListNode()
            current = node
            while current:
                temp_next = current.next
                current.next = dummy_head.next
                dummy_head.next = current
                current = temp_next
            return dummy_head.next

        dummy = ListNode(next=head) # at end we return dummy.next
        prev_group_tail = dummy
        
        while prev_group_tail:
            current = prev_group_tail
            for _ in range(k):
                # skip forward k nodes, or finish and return if < k nodes
                current = current.next
                if current is None: return dummy.next
            group_head = prev_group_tail.next
            next_group_head = current.next

            current.next = None
            prev_group_tail.next = reverse_list(group_head)
            group_head.next = next_group_head # group_head is now the tail, so reconnect
            prev_group_tail = group_head # prepare for the next iteration
        
        return dummy.next