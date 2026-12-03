class Solution:
    def search(self, reader: "ArrayReader", target: int) -> int:
        hi = 1
        # An out-of-bounds read returns a sentinel larger than any target.
        while reader.get(hi) < target:
            hi *= 2

        # The previous probe was too small; if there wasn't one, start at 0.
        lo = hi // 2
        while lo <= hi:
            mid = (lo + hi) // 2
            value = reader.get(mid)
            if value == target:
                return mid
            if value < target:
                lo = mid + 1
            else:
                hi = mid - 1

        return -1
