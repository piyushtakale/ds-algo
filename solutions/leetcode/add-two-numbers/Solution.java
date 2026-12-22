/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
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
}
