// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public boolean isValid(String s) {
        char arr[] = s.toCharArray();
        char stack[] = new char[s.length()];
        int pointer = -1;
        for(char c: arr) {
            if(c == '{' || c == '[' || c == '('){
                stack[++pointer] = c;
            }
            else if(pointer == -1) return false;
            else if(c == '}'){
                if(stack[pointer] != '{') return false;
                else pointer--;
            }
            else if(c == ']'){
                if(stack[pointer] != '[') return false;
                else pointer--;
            }
            else{
                if(stack[pointer] != '(') return false;
                else pointer--;
            }
        }

        return pointer == -1;
    }
}

