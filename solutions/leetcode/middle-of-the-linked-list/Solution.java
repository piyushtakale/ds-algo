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
    public ListNode middleNode(ListNode head) {
        ListNode slow = head;
        ListNode fast = head;

        while(true){
            if(fast.next == null) return slow;
            slow = slow.next;
            fast = fast.next;

            if(fast.next == null) return slow;
            fast = fast.next;
        }
    }
}

