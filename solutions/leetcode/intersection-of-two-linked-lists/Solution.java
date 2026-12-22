// ----- Local compile/run support (not part of LeetCode submission) -----

// ListNode definition for local compile (LeetCode provides this on the site).
class ListNode {
    int val;
    ListNode next;

    ListNode() {}

    ListNode(int val) {
        this.val = val;
    }

    ListNode(int val, ListNode next) {
        this.val = val;
        this.next = next;
    }
}

class Solution {
    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {
        ListNode one = headA, two = headB;

        while(one != two){
            one = one == null ? headB : one.next;
            two = two == null ? headA : two.next;
        }
        return one;
    }
}

