func hasCycle(head *ListNode) bool {
	fast := head
	slow := head

	// if there is a loop, fast and slow will meet at some point
	// if not, youll reach the end one way or another
	// fast needs to be checked for fast.Next because if fast == nil
	// then the second fast = fast.next will throw an error
	for fast != nil && fast.Next != nil {
		fast = fast.Next
		fast = fast.Next
		slow = slow.Next
		if fast == slow {
			return true
		}
	}
	return false
}
