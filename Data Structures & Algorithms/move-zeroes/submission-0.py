class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        slow = 0
        fast = 1
        while fast < len(nums):
            if nums[slow] == 0 and nums[fast] != 0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
            elif nums[slow] == 0:
                fast += 1
            else:
                slow += 1
                fast += 1

        