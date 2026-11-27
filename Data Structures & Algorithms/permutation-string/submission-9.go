
func checkInclusion(s1 string, s2 string) bool {
	var need [26]int
	var seen [26]int

	for i := range s1 {
		need[s1[i]-'a']++
	}

	l := 0

	for r := 0; r < len(s2); r++ {
		seen[s2[r]-'a']++

		for r-l+1 > len(s1) {
			seen[s2[l]-'a']--
			l++
		}

		if seen == need {
			return true
		}
	}
	return false
}
