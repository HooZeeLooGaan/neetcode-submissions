class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        true_satisfaction = 0
        fake_satisfaction = 0
        extra_satisfaction = 0
        for i in range(len(customers)):
            if grumpy[i] == 0:
                true_satisfaction += customers[i]
            else:
                extra_satisfaction += customers[i]
            
            if i >= minutes and grumpy[i - minutes] == 1:
                extra_satisfaction -= customers[i - minutes]

            fake_satisfaction = max(fake_satisfaction, extra_satisfaction)

        return true_satisfaction + fake_satisfaction