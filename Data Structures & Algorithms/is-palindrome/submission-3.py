class Solution:
    def isPalindrome(self, s: str) -> bool:
        f = 0
        b = len(s)-1
        
        while f < b:
            print(s[f])
            print(s[b])
            if s[f].isalnum() and s[b].isalnum():
                if s[f].lower() != s[b].lower():
                    return False
                f += 1
                b -= 1
            elif s[f].isalnum():
                b -= 1
            else:
                f += 1

        return True