from collections import deque

class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        q = deque((val, i == k) for i, val in enumerate(tickets))
        time = 0

        while q:
            rem, is_target = q.popleft()
            rem -= 1
            time += 1

            if is_target and rem == 0:
                return time

            if rem > 0:
                q.append((rem, is_target))
        return time