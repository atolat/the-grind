class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def next_valid(i: int, st: str) -> int:
            back = 0
            while i >= 0:
                if st[i] == '#':
                    back += 1
                elif back > 0:
                    back -= 1
                else:
                    return i
                i -= 1
            return -1

        i, j = len(s) - 1, len(t) - 1

        while i >= 0 or j >= 0:
            i = next_valid(i, s)
            j = next_valid(j, t)

            if i < 0 or j < 0:
                return i == j  # both -1 => True, else False

            if s[i] != t[j]:
                return False

            i -= 1
            j -= 1

        return True
