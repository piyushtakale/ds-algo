// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public int firstMissingPositive(int[] nums) {
        boolean arr[] = new boolean[nums.length];
        int n = nums.length;

        for(int i = 0 ; i < n;i++){
            if(nums[i] > 0 && nums[i] <= n) arr[nums[i]-1] = true;
        }

        for(int i = 0; i< n; i++){
            if(!arr[i]) return i+1;
        }
        return n+1;
    }
}

