// ----- Local compile/run support (not part of LeetCode submission) -----

class NumArray {
    int [] sums;
    public NumArray(int[] nums) {
        int sum = 0; 
        sums = new int[nums.length];
        for(int i = 0; i< nums.length; i++){
            sum += nums[i];
            sums[i] = sum;
        }

    }
    
    public int sumRange(int left, int right) {
        if(left >= 1){
            return sums[right] - (sums[left-1]);
        }
        return sums[right];
    }
}

// Local smoke test wrapper (not part of LeetCode submission)
class Solution {
    public static void main(String[] args) {
        NumArray arr = new NumArray(new int[] {-2, 0, 3, -5, 2, -1});
        System.out.println(arr.sumRange(0, 2)); // expected 1
        System.out.println(arr.sumRange(2, 5)); // expected -1
    }
}

