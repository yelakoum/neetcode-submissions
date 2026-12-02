class Solution:
    def encode(self, strs: list[str]) -> str:
        return ''.join([chr(len(s)) + s for s in strs])

    def decode(self, s: str) -> list[str]:
        res, i, n = [], 0, len(s)
        while i < n:
            length = ord(s[i])
            res.append(s[i + 1 : i + 1 + length])
            i += 1 + length
        return res