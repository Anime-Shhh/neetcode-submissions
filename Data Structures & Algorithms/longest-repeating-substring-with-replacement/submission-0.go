func characterReplacement(s string, k int) int {
	l := 0
	seen := make(map[byte]int)
	most := 0
	longest := 0

	for r := 0; r < len(s); r++ {
		seen[s[r]]++

		if seen[s[r]] > most {
			most = seen[s[r]]
		}

		if r-l+1-most <= k {
			longest = r - l + 1
		} else {
			for r-l+1-most > k {
				seen[s[l]]--
				l++
			}
			longest = r - l + 1
		}
	}

	return longest
}
