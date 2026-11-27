func lengthOfLongestSubstring(s string) int {
	seen := make(map[byte]int)
	longest := 0
	curr_len := 0
	earliest := 0

	for i := 0; i < len(s); i++ {
		ch := s[i]
		idx, ok := seen[ch]

		if ok && idx >= earliest {
			earliest = idx + 1
		}
		curr_len = i - earliest + 1

		if curr_len > longest {
			longest = curr_len
		}
		seen[ch] = i
	}

	return longest
}
