class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        ppl_zip = dict(sorted(dict(zip(heights, names)).items(), reverse = True))
        return(list(ppl_zip.values()))
