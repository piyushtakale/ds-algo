// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public String countAndSay(int n) {
        if (n == 1) {
            return "1";
        }
        String s = countAndSay(n - 1);
        int count = 1;
        char letter = s.charAt(0);
        String res = "";
        for (int i = 1; i < s.length(); i++) {
            if (s.charAt(i) == letter) {
                count++;
            } else {
                res = res + String.valueOf(count) + letter;
                count = 1;
                letter = s.charAt(i);
            }
        }
        res = res + String.valueOf(count) + letter;
        return res;
    }
}

