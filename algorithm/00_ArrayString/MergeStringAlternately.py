class Solution: 
    def mergeAlternately(self, word1:str, word2:str) -> str : 
        answer = []
        n, m = len(word1), len(word2)
        for i in range(max(n,m)) : 
            if len(word1) > i : 
                answer.append(word1[i])
            if len(word2) > i : 
                answer.append(word2[i])
                
        return ''.join(answer)