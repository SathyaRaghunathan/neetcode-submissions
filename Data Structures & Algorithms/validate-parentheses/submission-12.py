class Solution:
    def isValid(self, s: str) -> bool:
        hm = {"]":"[",
        ")":"(",
        "}":"{"
        }
        s1 =[]
        for char in s:
            if char in hm and s1:
                if hm[char] == s1[-1]:
                    s1.pop()
                else:
                    return False
            else:
                s1.append(char)
        if not s1:
            return True
        else:
            return False