class Solution(object):
    def runningSum(self, nums):
        box = []
        total = 0
        for i in range (len(nums)):
            total = total + nums[i]
            box.append(total)
        return box