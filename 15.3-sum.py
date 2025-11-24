#
# @lc app=leetcode.cn id=15 lang=python
# @lcpr version=30204
#
# [15] 三数之和
#


# @lcpr-template-start

# @lcpr-template-end
# @lc code=start
class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        n = len(nums)
        nums.sort()
        print(nums)
        res = []
        if  not nums or n<3:
            return res
        for i in range(n):
            # 排查当前的是否为正数
            if nums[i] > 0:
                return res
            # 跳过重复
            if i > 0 and nums[i] == nums[i-1]:
                continue
            # 双指针
            left = i+1
            right = n-1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                # 找到符合的数据
                if total ==0:
                    res.append([nums[i],nums[left],nums[right]])
                    while left < right and nums[left] == nums[left+1]:
                        left += 1
                    while left < right and [right] == nums[right-1]:
                        right -=1 

                    right -= 1
                    left += 1

                elif total > 0:
                    right -= 1
                else:
                    left += 1
        return res
    
        
# @lc code=end



#
# @lcpr case=start
# [-1,0,1,2,-1,-4]\n
# @lcpr case=end

# @lcpr case=start
# [0,1,1]\n
# @lcpr case=end

# @lcpr case=start
# [0,0,0]\n
# @lcpr case=end

#

