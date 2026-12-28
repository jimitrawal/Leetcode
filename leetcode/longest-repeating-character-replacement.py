class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if len(s) < 2:
            return len(s)
        l = 0 
        r = 1
        max_len = 1
        replaceOption = k
        used = dict()
        used[s[l]] = 1
        while r < len(s):
            used[s[r]] = 1 + used.get(s[r],0)
            replaceOption = r-l+1 - max(used.values())
            if replaceOption > k:
                used[s[l]] = used.get(s[l],0) - 1
                l += 1
            if r-l+1 > max_len:
                max_len = r-l+1
            r += 1
        return max_len