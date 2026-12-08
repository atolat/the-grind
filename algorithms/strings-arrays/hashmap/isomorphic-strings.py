class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # Edge case
        if len(s) != len(t):
            return False
        s_to_t_map = {}
        t_to_s_map = {}
        for i in range(len(s)):
            s_char = s[i]
            t_char = t[i]
            if s_char in s_to_t_map:
                if s_to_t_map[s_char] != t_char:
                    return False
            s_to_t_map[s_char] = t_char
            if t_char in t_to_s_map:
                if t_to_s_map[t_char] != s_char:
                    return False
            t_to_s_map[t_char] = s_char
        return True