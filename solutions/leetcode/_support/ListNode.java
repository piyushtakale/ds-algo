// Local compile support — not part of LeetCode submission.
// LeetCode provides this type on the platform; we define it here for offline builds.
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