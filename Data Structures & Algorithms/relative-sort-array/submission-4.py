from collections import Counter

class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        arr_dict = Counter(arr1)
        arr3 = []
        for arr in arr2:
            arr3.extend([arr] * arr_dict[arr])
            arr_dict.pop(arr)

        arr4 = []        
        for arr in arr_dict:
            arr4.extend([arr] * arr_dict[arr])
        arr3.extend(sorted(arr4))
        
        return arr3
