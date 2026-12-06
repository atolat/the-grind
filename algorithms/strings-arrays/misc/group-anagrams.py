from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)
        for s in strs:
            key = self.signature(s)
            groups[key].append(s)
        return list(groups.values())

    @staticmethod
    def signature(s: str) -> tuple[int, ...]:
        counts = [0] * 26
        for c in s:
            counts[ord(c) - ord('a')] += 1
        return tuple(counts)
