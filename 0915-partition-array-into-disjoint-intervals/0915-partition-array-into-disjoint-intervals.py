class Solution:
    def partitionDisjoint(self, nums: list[int]) -> int:
        left_max = nums[0]
        curr_max = nums[0]
        partition = 0

        for i in range(1, len(nums)):
            curr_max = max(curr_max, nums[i])

            if nums[i] < left_max:
                left_max = curr_max
                partition = i

        return partition + 1