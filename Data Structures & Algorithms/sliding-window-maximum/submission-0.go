func maxSlidingWindow(nums []int, k int) []int {
	var ans []int

	for i := range len(nums) - k + 1 {
		ans = append(ans, search(nums[i:i+k]))
		fmt.Print("window: ", nums[i:i+k], "    ans: ", ans[i], "\n")
	}
	return ans
}

func search(nums []int) int {
	if len(nums) == 1 {
		return nums[0]
	} else {
		mid := len(nums) / 2
		return max(search(nums[0:mid]), search(nums[mid:]))
	}
}
