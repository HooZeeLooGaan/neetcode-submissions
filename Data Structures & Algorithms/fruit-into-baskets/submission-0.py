from collections import Counter

class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        max_len = left = 0
        fruit_index = {}
        
        for right in range(len(fruits)):
            if fruits[right] not in fruit_index and len(fruit_index) == 2:
                older_fruit, older_index = min(fruit_index.items(), key = lambda x:x[1])
                del fruit_index[older_fruit]
                left = older_index + 1
            fruit_index[fruits[right]] = right
            max_len = max(max_len, right - left + 1)

        return max_len