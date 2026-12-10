class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if sorted(s) == sorted(t):
        #     return True
        # else:
        #     return False

        # return sorted(s) == sorted(t)

        return Counter(s) == Counter(t)
        