class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        mapS = defaultdict(int)
        mapT = defaultdict(int)

        if len(s) != len(t):
            return False


        for ch in s:
            mapS[ch] += 1

        for ch in t:
            mapT[ch] += 1


        for ch in mapS:
            if mapS[ch] != mapT[ch]:
                return False
        
        return True

        