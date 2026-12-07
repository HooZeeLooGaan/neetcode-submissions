class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        cash_stash = defaultdict(int)
        for bill in bills:
            # print(bill, cash_stash)
            match bill:
                case 5:
                    cash_stash[bill] += 1

                case 10:
                    if not cash_stash[5]:
                        return False
                    cash_stash[5] -= 1
                    cash_stash[10] += 1

                case 20:
                    if cash_stash[5] and cash_stash[10]:
                        cash_stash[5] -= 1
                        cash_stash[10] -= 1
                        cash_stash[20] += 1
                    elif cash_stash[5] > 2:
                        cash_stash[5] -= 3
                        cash_stash[20] += 1
                    else:
                        return False
                        
                case _:
                    return False

        return True
                    