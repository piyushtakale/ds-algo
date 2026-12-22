class Solution {
    public int singleNumber(int[] nums) {
        int op = 0;

        for(int n: nums){
            op = op ^ n;
        }
        return op;
    }
}
