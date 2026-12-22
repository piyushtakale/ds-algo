// ----- Local compile/run support (not part of LeetCode submission) -----

import java.util.*;

class Solution {
    public boolean canConstruct(String ransomNote, String magazine) {
                HashMap<Character, Integer> map = new HashMap<>();
        Character a;
        for(int i = 0 ;i < magazine.length(); i++){
            a = Character.valueOf(magazine.charAt(i));
            if(map.containsKey(a)){
                map.put(a, map.get(a) + 1);
            } else map.put(a, 1);
        }
        Integer num;
        for(int i = 0; i< ransomNote.length(); i++) {
            a = Character.valueOf(ransomNote.charAt(i));
            
            if(map.containsKey(a) && map.get(a) != 0){
                map.put(a, map.get(a) - 1);
            } else return false;
            
        }
        return true;
    }
}

