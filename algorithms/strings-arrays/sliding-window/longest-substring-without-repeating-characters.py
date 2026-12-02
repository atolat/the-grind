class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Edge
        if not s:
            return 0
        # Use a map to hold chars and counts, the length of the map is an indicator of unique chars in the string
        hmap = {}
        longest = 1
        start = 0
        for end in range(len(s)):
            # Expand window
            end_char = s[end]
            if end_char in hmap:
                hmap[end_char] += 1
            else:
                hmap[end_char] = 1
            # Invariant for shrinking window
            while len(hmap) < end - start + 1:
                start_char = s[start]
                if start_char in hmap:
                    hmap[start_char] -= 1
                    if hmap[start_char] == 0:
                        del hmap[start_char]
                start += 1
            if len(hmap) == end - start + 1:
                longest = max(longest, end - start + 1)
        return longest
