// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public long zeroFilledSubarray(int[] nums) {
        long total = 0;
        long local = 0;
        long t = 0;
        for(int i = 0; i < nums.length; i++){
            if(nums[i] == 0){
                t++;
                local += t;
            } else {
                total += local;
                local = 0;
                t = 0;
            }
        }

        total += local;
        return total;
    }
}

