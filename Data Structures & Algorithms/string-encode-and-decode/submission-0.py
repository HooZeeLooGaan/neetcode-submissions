class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for strr in strs:
            encoded_str += str(len(strr)) + "#" + strr
        return encoded_str

    def decode(self, s: str) -> List[str]:
        strs = []
        segment_len = 0
        i = 0
        while i < len(s):
            if s[i] == "#":
                strs.append(s[i+1: i+segment_len + 1])
                i += segment_len + 1
                segment_len = 0
            else:
                segment_len = segment_len*10 + int(s[i])
                i += 1
        return strs
