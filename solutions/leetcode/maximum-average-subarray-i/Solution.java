// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public double findMaxAverage(int[] nums, int k) {
        double max = Double.NEGATIVE_INFINITY;
        double sum = 0;
        for(int i = 0; i<k; i++){
            sum += nums[i];
        }
        max = sum / k;
        for(int i = k; i< nums.length; i++) {
            sum = sum - (nums[i-k]);
            sum = sum + nums[i];
            if(sum / k > max) max = sum / k;
        }
        return max;
    }
}

