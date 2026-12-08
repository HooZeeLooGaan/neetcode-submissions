class Solution:
    def minSwaps(self, s: str) -> int:
        opening_brackets = 0
        unbalanced_brackets = 0

        for char in s:
            if char == '[':
                opening_brackets += 1
            else:
                if opening_brackets > 0:
                    opening_brackets -= 1
                else:
                    unbalanced_brackets += 1

        return (unbalanced_brackets + 1) // 2


        # left = 0
        # right = len(s) - 1
        # chars = list(s)
        # swaps = 0
        
        # while left < right:
        #     if chars[left] == ']' and chars[right] == '[':
        #         if (right + 1 >= len(chars) or chars[right + 1] != ']') and (left - 1 < 0 or chars[left - 1] != '['):
        #             chars[left], chars[right] = chars[right], chars[left]
        #             swaps += 1
        #         else:
        #             if right + 1 <= len(chars) and chars[right + 1] == ']':
        #                 right -= 1
        #             if left - 1 >= 0 and chars[left - 1] == '[':
        #                 left += 1

        #     elif chars[left] == ']':
        #         right -= 1

        #     elif chars[right] == '[':
        #         left += 1

        #     else:
        #         left += 1
        #         right -= 1

        # return swaps