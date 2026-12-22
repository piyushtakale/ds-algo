// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public boolean isSubsequence(String s, String t) {
        int i = 0;
        int j = 0;
        for( j = 0 ;j < t.length() && i < s.length(); j++){
            if(t.charAt(j) == s.charAt(i)) i++;
        }

        if(i == s.length()) return true;
        else return false;
    }
}

