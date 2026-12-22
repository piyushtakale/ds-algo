// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public int maxProfit(int[] prices) {
        int profit = 0;
        int t;
        for(int i = prices.length-1; i > 0; i--) {
            t = prices[i] - prices[i - 1];

            if(t > 0){
                profit += t;
            }
        }

        return profit;
    }
}

