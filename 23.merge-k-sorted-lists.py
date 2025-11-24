#
# @lc app=leetcode.cn id=23 lang=python
# @lcpr version=30204
#
# [23] 合并 K 个升序链表
#


# @lcpr-template-start

# @lcpr-template-end
# @lc code=start
# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def mergeKLists(self, lists):
        """
        :type lists: List[Optional[ListNode]]
        :rtype: Optional[ListNode]
        """
        # 两个两个处理
        x = None
        for y in lists:
            x = self.mergetwolists(x,y)
        return x
        
    def mergetwolists(self,list1,list2):
        
        dummy = ListNode(0)
        new_list = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                new_list.next = list1
                list1 = list1.next
            else :
                new_list.next = list2
                list2 = list2.next
            new_list = new_list.next
        if list1:
            new_list.next = list1
        if list2:
            new_list.next = list2
        return dummy.next


# @lc code=end



#
# @lcpr case=start
# [[1,4,5],[1,3,4],[2,6]]\n
# @lcpr case=end

# @lcpr case=start
# []\n
# @lcpr case=end

# @lcpr case=start
# [[]]\n
# @lcpr case=end

#

