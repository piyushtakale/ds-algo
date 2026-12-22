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
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        ListNode temp1 = l1, temp2 = l2;
        ListNode head = new ListNode();
        ListNode temp = head;
        int prevsum = 0;
        while(temp1 != null && temp2 != null){
            int num = temp1.val + temp2.val + prevsum;
            temp1 = temp1.next;
            temp2 = temp2.next;
            temp.next = new ListNode();
            temp.next.val = num % 10; 
            prevsum = num / 10;
            temp = temp.next;
        }
        
        while(temp1 != null){
            int num = temp1.val + prevsum;
            temp1 = temp1.next;
            temp.next = new ListNode();
            temp.next.val = num % 10; 
            prevsum = num / 10;
            temp = temp.next;
        }
        
        while(temp2 != null){
            int num = temp2.val + prevsum;
            temp2 = temp2.next;
            temp.next = new ListNode();
            temp.next.val = num % 10; 
            prevsum = num / 10;
            temp = temp.next;
        }
        
        if(prevsum != 0){
            temp.next = new ListNode();
            temp.next.val = prevsum;
        }
        return head.next;
        
    }
    // Local smoke test (not part of LeetCode submission)
    public static void main(String[] args) {
        ListNode a = new ListNode(2, new ListNode(4, new ListNode(3)));
        ListNode b = new ListNode(5, new ListNode(6, new ListNode(4)));
        ListNode sum = new Solution().addTwoNumbers(a, b);
        StringBuilder sb = new StringBuilder();
        for (ListNode n = sum; n != null; n = n.next) {
            if (sb.length() > 0) sb.append(',');
            sb.append(n.val);
        }
        System.out.println(sb); // expected 7,0,8
    }
}
