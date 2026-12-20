class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        next_greater = {}
        stack = []

        for num in nums2:
            while stack and num > stack[-1]:
                smaller = stack.pop()
                next_greater[smaller] = num
            stack.append(num)

        nums3 = []
        for num in nums1:
            if num in next_greater:
                nums3.append(next_greater[num])
            else:
                nums3.append(-1)
        return nums3


        return [next_greater.get(num, -1) for num in nums1]