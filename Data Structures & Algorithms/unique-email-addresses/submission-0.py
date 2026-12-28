from typing import List

class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        unique = set()

        for email in emails:
            local, domain = email.split('@')

            local = local.split('+')[0]
            local = local.replace('.', '')

            unique.add(local + '@' + domain)

        return len(unique)
        #time and space is O(n*m) and O(n*m) respectively