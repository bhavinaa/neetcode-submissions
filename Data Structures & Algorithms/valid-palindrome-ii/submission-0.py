class Solution:
    def validPalindrome(self, s: str) -> bool:
        if (s == s[:: -1]):
            return True
        else:
            total = len(s)
            curr = 0
            while curr < total:
               
                temp2 = s
                var = temp2[:curr] + temp2[curr + 1: ]
                if (var == var[:: -1]):
                    return True
                curr = curr + 1
            return False

        