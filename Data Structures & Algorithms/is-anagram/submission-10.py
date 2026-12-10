class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        mapS = defaultdict(int)

        mapT = defaultdict(int)


        for ch in s:
            mapS[ch] += 1

        for ch in t:
            mapT[ch] += 1


        return mapS == mapT

        