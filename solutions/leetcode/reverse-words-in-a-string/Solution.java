// ----- Local compile/run support (not part of LeetCode submission) -----

import java.util.*;
import java.util.Arrays;

class Solution {
    public String reverseWords(String s) {

        String arr[] = s.trim().split(" ", -1);
        String temp;
        int c = 0;
        for(int i = 0; i < arr.length; i++){
            temp = arr[i].trim();
            if(temp.isEmpty()) continue;
            else {
                arr[c] = temp;
                c++;
            }
        }

        
        for(int i = 0; i< (int)(c / 2); i++){
            int j = c - 1 - i;
            temp = arr[i];
            arr[i] = arr[j];
            arr[j] = temp;
        }
        return String.join(" ", Arrays.copyOfRange(arr, 0, c));
    }
}

