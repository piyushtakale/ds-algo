// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public boolean isPalindrome(int x) {
        if(x < 0) return false;
        int temp = x;
        int palin = 0;
        while(temp > 0){
            palin = palin * 10 + (temp % 10);
            temp = temp / 10;
        }
        return x == palin;
    }
}

