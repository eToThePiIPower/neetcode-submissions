class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 1
        left = 0
        right = 1
        while right < len(nums):
            if nums[right] != nums[left]:
                nums[k] = nums[right]
                k += 1
                left = right
            right += 1
        
        return k
