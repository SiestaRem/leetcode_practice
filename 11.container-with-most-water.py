#
# @lc app=leetcode.cn id=11 lang=python
# @lcpr version=30204
#
# [11] 盛最多水的容器
#


# @lcpr-template-start

# @lcpr-template-end
# @lc code=start
class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        # 时间太长了
        # water = 0
        # for i in range(len(height)):
        #     # print(i)
        #     for j in range(i+1,len(height)):
        #         # print(j)
        #         water = max((min(height[i],height[j]))*(j-i),water)
        #         # print(water)
        # return water

        left = 0
        right = len(height)-1
        water = 0
        while left < right:
            water = max((min(height[left],height[right])*(right-left)),water)
            if height[left]<=height[right]:
                left += 1
            else:
                right -= 1
        return water



# aa = Solution()
# aa.maxArea([1,8,6,2,5,4,8,3,7])
# print(aa.maxArea([1,8,6,2,5,4,8,3,7]))

# @lc code=end



#
# @lcpr case=start
# [1,8,6,2,5,4,8,3,7]\n
# @lcpr case=end

# @lcpr case=start
# [1,1]\n
# @lcpr case=end

#

