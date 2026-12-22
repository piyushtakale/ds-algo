// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public int reverseBits(int n) {
        int reverse = 0;
        int m = Integer.MAX_VALUE;
        while(m > 0){
            reverse = reverse << 1;
            if(n % 2 != 0){
                reverse = reverse | 1;
            }
            n = n >> 1;
            m = m >> 1;
        }
        return reverse << 1;
    }
}

