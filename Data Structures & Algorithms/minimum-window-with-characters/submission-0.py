class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = {}
        have = {}

        for c in t:
            need[c] = need.get(c, 0) + 1

        l = 0
        r = 0
        res = ""
        haveCount = 0

        while r < len(s):

            if s[r] in need:
                have[s[r]] = have.get(s[r], 0) + 1

                if have[s[r]] <= need[s[r]]:
                    haveCount += 1

                while haveCount == len(t):
                    if res == "" or len(res) > (r - l + 1):
                        res = s[l:r+1]

                    if s[l] in need:
                        have[s[l]] -= 1

                        if have[s[l]] < need[s[l]]:
                            haveCount -= 1

                    l += 1

                r += 1

            else:
                r += 1

        return res