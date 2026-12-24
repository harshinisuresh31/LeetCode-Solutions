class Solution(object):
    def maximumWealth(self, accounts):
        box= []
        for i in range(len(accounts)):
            total = sum(accounts[i])
            box.append(total)
        return max(box)