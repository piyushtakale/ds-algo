// ----- Local compile/run support (not part of LeetCode submission) -----

import java.util.*;

class Solution {
    public boolean isIsomorphic(String s, String t) {
        HashMap<Character,Character> map = new HashMap<>();
        HashMap<Character,Character> amap = new HashMap<>();
        Character a;
        Character b;
        for(int i = 0; i< s.length(); i++){
            a = Character.valueOf(s.charAt(i));
            b = Character.valueOf(t.charAt(i));

            if(map.containsKey(a)){
                if(map.get(a) != b) return false;
            } else if (amap.containsKey(b)) {
                if (amap.get(b) != a) return false;
            } else{
                map.put(a, b);
                amap.put(b, a);
            }
        }
        return true;
    }
}

