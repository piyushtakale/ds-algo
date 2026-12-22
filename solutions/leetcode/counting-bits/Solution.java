// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public int[] countBits(int n) {
        int counts[] = new int[n+1];

        for(int i = 1; i <= n;i++){
            if(i % 2!=0) counts[i]= 1;
            counts[i] += counts[i >> 1];
        }
        return counts;
    }
}

