class Solution:
    def countSeniors(self, details: List[str]) -> int:
        more_than_60 = 0
        for detail in details:
            if detail[11:13] > "60":
                more_than_60 += 1
        return more_than_60