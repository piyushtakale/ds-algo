// ----- Local compile/run support (not part of LeetCode submission) -----

import java.util.*;

class Solution {
    public int numIdenticalPairs(int[] nums) {
        HashMap<Integer, Integer> map = new HashMap<>();

        Integer i;
        for(int num: nums) {
            i = Integer.valueOf(num);
            if(map.containsKey(i)){
                map.put(i, map.get(i) + 1);
            } else {map.put(i, 1);}
        }

        int pairs = 0;
        for(Integer n: map.values()){
            pairs += ((n-1) * n / 2);
        }
        return pairs;
    }
}

