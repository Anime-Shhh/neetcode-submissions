
func minWindow(s string, t string) string {
	need := make(map[byte]int)
	for i := range t {
		need[t[i]]++
	}
	needlen := len(need)
	seenlen := 0
	r, l := 0, 0
	best := math.MaxInt
	bl, br := 0, len(s)

	seen := make(map[byte]int)

	for r < len(s) {
		c := s[r]
		if need[c] > 0 {
			seen[c]++
			if seen[c] == need[c] {
				seenlen++
			}
		}

		for seenlen == needlen {

			currlen := r - l + 1
			if currlen < best {
				best = currlen
				bl, br = l, r+1
			}
			lcurr := s[l]
			if need[lcurr] > 0 {
				seen[lcurr]--
				if seen[lcurr] < need[lcurr] {
					seenlen--
				}
			}
			l++
		}
		r++
	}
	if best < math.MaxInt {
		return s[bl:br]
	} else {
		return ""
	}
}
