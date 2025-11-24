#
# @lc app=leetcode.cn id=4 lang=python
# @lcpr version=30204
#
# [4] 寻找两个正序数组的中位数
#


# @lcpr-template-start

# @lcpr-template-end
# @lc code=start
class Solution(object):
    # [1,2,3,4,5]
    # [6,7,8,9,10]
    # [1,4,32,36]
    # [3,6,7,33,55,66]
    # [3,6,7,30,33,55,66]
    def findMedianSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        # 确保nums1是较短的数组，这样我们可以减少二分查找的范围
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        len1, len2 = len(nums1), len(nums2)
        total_len = len1 + len2
        half = (total_len + 1) // 2  # 中位数的位置
        
        # 在较短的数组nums1上进行二分查找
        left, right = 0, len1
        
        while left <= right:
            # 在nums1中选择分割点 从中间开始查找
            partition1 = (left + right) // 2
            # 在nums2中相应的分割点，使得左右两部分元素数量相等
            partition2 = half - partition1
            
            # 处理边界情况，当分割点在数组边界时 float('+-inf') 表示的正负无穷
            max_left1 = float('-inf') if partition1 == 0 else nums1[partition1 - 1]
            min_right1 = float('inf') if partition1 == len1 else nums1[partition1]
            
            max_left2 = float('-inf') if partition2 == 0 else nums2[partition2 - 1]
            min_right2 = float('inf') if partition2 == len2 else nums2[partition2]
            
            # 检查是否找到了正确的分割点
            if max_left1 <= min_right2 and max_left2 <= min_right1:
                # 找到了正确的分割点
                if total_len % 2 == 1:
                    # 总长度为奇数，中位数是左边部分的最大值
                    return max(max_left1, max_left2)
                else:
                    # 总长度为偶数，中位数是左边最大值和右边最小值的平均
                    return (max(max_left1, max_left2) + min(min_right1, min_right2)) / 2.0
            elif max_left1 > min_right2:
                # nums1的分割点太靠右了，需要向左移动
                right = partition1 - 1
            else:
                # nums1的分割点太靠左了，需要向右移动
                left = partition1 + 1
        
        # 理论上不会执行到这里
        return 0.0
        


# @lc code=end



#
# @lcpr case=start
# [1,3]\n[2]\n
# @lcpr case=end

# @lcpr case=start
# [1,2]\n[3,4]\n
# @lcpr case=end

#

