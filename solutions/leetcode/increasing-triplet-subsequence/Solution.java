// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public boolean increasingTriplet(int[] nums) {
        double max = Double.NEGATIVE_INFINITY;
        double max2 = Double.NEGATIVE_INFINITY;

        for (int i = nums.length - 1; i >= 0; i--) {
            if (nums[i] < max2)
                return true;

            if (nums[i] >= max)
                max = nums[i];
            else if (nums[i] > max2)
                max2 = nums[i];

        }

        return false;
    }
}

