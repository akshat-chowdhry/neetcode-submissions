class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        h = {}
        m = {}
        for i in s:
            if i in h:
                h[i] += 1
            else:
                h[i] = 1

        for j in t:
            if j in m:
                m[j] += 1
            else:
                m[j] = 1

        return (h == m)