// ----- Local compile/run support (not part of LeetCode submission) -----

import java.util.*;

class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
                       Map<String, List<String>> anagramMap = new HashMap<>();

        // 2. Iterate through each string in the input array
        for (String str : strs) {
            
            int[] charCount = new int[26];
            for(char c: str.toCharArray()) {
                charCount[c - 'a']++;
            } 

            StringBuilder builder = new StringBuilder();
            for (int i = 0; i< 26; i++){
                if(charCount[i] > 0){
                    char ch = (char) (i + 'a');
                    builder.append(ch).append(":").append(charCount[i]).append(",");
                }
            }

            String key = builder.toString();

            anagramMap.putIfAbsent(key, new ArrayList<>());
            anagramMap.get(key).add(str);

        }
        return new ArrayList<>(anagramMap.values());
    }
}

