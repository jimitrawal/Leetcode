class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = dict()
        for i in range(len(strs)):              
            lis = 26*[0]            
            for j in range(len(strs[i])):
                lis[ord(strs[i][j].lower()) - 97] += 1
            if str(lis) in dic:
                dic[str(lis)].append(strs[i])
            else:
                dic[str(lis)] = [strs[i]] 
        anagram_set=[]
        for anagram in dic.values():
            anagram_set.append(anagram)
        return anagram_set