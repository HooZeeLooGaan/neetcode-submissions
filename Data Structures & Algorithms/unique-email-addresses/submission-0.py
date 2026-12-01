from collections import defaultdict

class Solution:
    def _normalize_email(self, email:str) -> str:
        local_name, domain_name = email.split('@', 1)
        local_name = email.split('+', 1)[0]
        local_name = local_name.replace(".", "")
        print(local_name + '@' + domain_name)
        return local_name + '@' + domain_name

    def numUniqueEmails(self, emails: List[str]) -> int:
        email_dict = defaultdict(int)
        for email in emails:
            email_dict[self._normalize_email(email)] += 1

        return len(email_dict)
