class Solution:
    def longestMountain(self, arr: List[int]) -> int:
        # Edge cases
        if not arr or len(arr) < 3:
            return 0
        max_len = 0
        for i in range(len(arr) - 1):
            if i > 0 and arr[i - 1] < arr[i] > arr[i + 1]:
                # Peak found
                # Expand left and right 
                left, right = i, i
                while left > 0 and arr[left - 1] < arr[left]:
                    left -= 1
                while right < len(arr) - 1 and arr[right] > arr[right + 1]:
                    right += 1
                max_len = max(max_len, right - left + 1)
        return max_len
