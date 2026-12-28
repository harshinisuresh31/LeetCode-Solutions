class Solution(object):
    def maxProfit(self, prices):
        min_price = prices[0]
        box = [0]
        for i in range (len(prices)):
            if prices[i] < min_price:
                min_price = prices[i]
            else:
                fun = prices[i] - min_price
                box.append(fun)
        return max(box);