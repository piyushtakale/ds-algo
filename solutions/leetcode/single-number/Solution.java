// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public int singleNumber(int[] nums) {
        int op = 0;

        for(int n: nums){
            op = op ^ n;
        }
        return op;
    }
    // Local smoke test (not part of LeetCode submission)
    public static void main(String[] args) {
        Solution s = new Solution();
        System.out.println(s.singleNumber(new int[] {4, 1, 2, 1, 2})); // expected 4
    }
}
