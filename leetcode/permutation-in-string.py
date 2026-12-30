class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        a = 0
        b = a+len(s1)
        s1_dict = dict()
        s2_dict = dict()
        for i in range(len(s1)):
            if s1[i] in s1_dict:
                s1_dict[s1[i]] += 1
            else:
                s1_dict[s1[i]] = 1
        for i in range(len(s1)):
            if s2[i] in s2_dict:
                s2_dict[s2[i]] += 1
            else:
                s2_dict[s2[i]] = 1
        while a < len(s2)-len(s1)+1:
            if s1_dict == s2_dict:
                return True
            else:
                if s2[a] in s2_dict:
                    s2_dict[s2[a]] -= 1
                    if s2_dict[s2[a]] == 0:
                        s2_dict.pop(s2[a])
                if b < len(s2):
                    if s2[b] in s2_dict:
                        s2_dict[s2[b]] += 1
                    else:
                        s2_dict[s2[b]] = 1
                a += 1
                b = a+len(s1)
        return False