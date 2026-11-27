class Solution:
    def encode(self, strs: List[str]) -> str:
        coded = ""
        for word in strs:
            coded += f"{len(word)}#{word}"
        return coded

    def decode(self, s: str) -> List[str]:
        if not s:
            return []

        num = 0
        i = 0
        while s[i] != "#":
            num = num * 10 + int(s[i])
            i += 1

        start = i + 1
        max = start + num

        word = s[start:max]
        return [word] + self.decode(s[max:])
