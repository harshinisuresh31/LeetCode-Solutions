class Solution(object):
    def buildArray(self, nums):
        box = []
        for i in range(len(nums)):
            box.append(nums[nums[i]])
        return box