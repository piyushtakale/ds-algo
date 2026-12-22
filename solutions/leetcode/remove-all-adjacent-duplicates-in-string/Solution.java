// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public String removeDuplicates(String s) {
        char stack[] = new char[s.length()];
        char c;
        int pointer = -1;
        for(int i = 0; i< s.length(); i++){
            c = s.charAt(i);
            if(pointer == -1){
                stack[++pointer] = c;
            } else if(c == stack[pointer]) pointer--;
            else {
                stack[++pointer] = c;
            }
        }

        return pointer >-1 ? new String(stack, 0, pointer + 1): "";
    }
}

