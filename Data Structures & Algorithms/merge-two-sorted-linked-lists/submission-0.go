/**
 * Definition for singly-linked list.
 * type ListNode struct {
 *     Val int
 *     Next *ListNode
 * }
 */

func mergeTwoLists(list1 *ListNode, list2 *ListNode) *ListNode {
	p1 := list1
	p2 := list2
	tail := &ListNode{}
	dummy := tail

	for p1 != nil && p2 != nil {
		if p1.Val < p2.Val {
			dummy.Next = p1
			p1 = p1.Next
		} else {
			dummy.Next = p2
			p2 = p2.Next
		}
		dummy = dummy.Next
	}
	if p1 == nil {
		dummy.Next = p2
	} else {
		dummy.Next = p1
	}

	return tail.Next
}
