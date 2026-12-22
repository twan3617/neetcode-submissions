class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_clean = [c.lower() for c in s if c.isalnum()]
        s_reverse = s_clean[::-1]

        return all(a == b for a, b in zip(s_clean, reversed(s_clean)))


        