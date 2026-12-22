// ----- Local compile/run support (not part of LeetCode submission) -----

import java.util.*;
import java.util.Map.Entry;

import java.util.Map.Entry;
class Solution {
    public int maxNumberOfBalloons(String text) {
        HashMap<Character, Integer> map = new HashMap<>();
        String balloon = "balloon";
        HashMap<Character, Integer> balloonMap = new HashMap<>();
        Character c;
        for(int i = 0; i< balloon.length(); i++){
            c = Character.valueOf(balloon.charAt(i));
                if (balloonMap.containsKey(c)){
                    balloonMap.put(c, balloonMap.get(c) + 1);
                } else{
                    balloonMap.put(c, 1);
                }

        }

        for(int i = 0; i< text.length(); i++){
            c = Character.valueOf(text.charAt(i));
            if(balloon.indexOf(c) !=-1){
                if (map.containsKey(c)){
                    map.put(c, map.get(c) + 1);
                } else{
                    map.put(c, 1);
                }
            }
        }
        Integer min = Integer.MAX_VALUE;
        for(Entry<Character, Integer> e: balloonMap.entrySet()){

            if(!map.containsKey(e.getKey())) return 0;
            else {
                map.put(e.getKey(), map.get(e.getKey()) / e.getValue());
            }
        }
        for(Entry<Character, Integer> num: map.entrySet()){
            if(num.getValue() < min) min = num.getValue();
        }

        return min;
    }
}

