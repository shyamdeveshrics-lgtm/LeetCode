class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        if n == 0:
            return

        k = k % n

        i = 0
        j = n - 1
        for _ in range(n // 2):
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1

        i = 0
        j = k - 1
        for _ in range(k // 2):
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1

        i = k
        j = n - 1
        for _ in range((n-k) // 2):
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1