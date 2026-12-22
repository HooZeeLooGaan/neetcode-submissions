from collections import deque

class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        stack = []
        res = prices
        for i, price in enumerate(prices):
            while stack and prices[stack[-1]] >= price:
                top = stack.pop()
                res[top] -= price
            stack.append(i)
        return res


        ans = prices
        stack = []
        for i, price in enumerate(prices):
            while stack and prices[stack[-1]] >= price:
                i = stack.pop()
                ans[i] -= price
            stack.append(i)
        
        return ans
        
        
        # stack = []
        # queue = dequeue()
        # res = []

        # for price in prices:
        #     if price < stack[-1]
        #     while stack[-1] > price:
        #         stack.pop()
                
        #     stack.append(price)
