class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        max_turbulence = left = 0
        right = turbulence = 1
        last_occ = ""

        while right < len(arr):
            if arr[right] > arr[right - 1]:
                curr_occ = ">" 
            elif arr[right] < arr[right - 1]:
                curr_occ = "<"
            else:
                curr_occ = "="
            
            # print(last_occ , curr_occ)
            if curr_occ != "=" and (not last_occ or last_occ != curr_occ):
                # print("yay ", arr[right])
                turbulence += 1
                max_turbulence = max(max_turbulence, turbulence)
            else:                
                # print("nay ", arr[right])
                turbulence = 1 if curr_occ == "=" else 2

            last_occ = curr_occ
            right += 1
            
        return max(max_turbulence, turbulence)