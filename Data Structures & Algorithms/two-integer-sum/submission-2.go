func twoSum(nums []int, target int) []int {
    ns := make(map[int]int)
	for i := 0; i < len(nums); i++ {
		diff := target - nums[i]
		j, exists := ns[diff]
		if exists {
			return []int{j, i}
		}
		ns[nums[i]] = i
	}
	return []int{-1, -1}
}
