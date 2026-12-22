// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public void rotate(int[] nums, int k) {
        int n = nums.length;
        k = k % n;

        int i = 0;
        int r;
        int t;
        int s = 0;
        if(k != 0) {
        if (k * 2 != n) {
            for (int c = 1; c < n; c++) {
                
                r = (i + k) % n;

                if(r == s){
                    s++;
                    i = s;
                } else {
                t = nums[s];
                nums[s] = nums[r];
                nums[r] = t;
                i = r;
                }
            }
        } else {
            for (int j = 0; j < k; j++) {
                t = nums[j];
                nums[j] = nums[j + k];
                nums[j + k] = t;
            }
        }
        }

    }
}

