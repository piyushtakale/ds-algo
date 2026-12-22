// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public int lengthOfLongestSubstring(String s) {
        if(s.equals("")) return 0;
        if(s.trim().length() == 0) return 1;
        
        int arr[] = new int[128];
        for(int i = 0; i < 128 ;i++){
            arr[i] = -1;
        }
        int start= 0;
        int len = 0;
        for(int i=0;i<s.length();i++){
            int c = (int) s.charAt(i);
            if(arr[c] != -1){
                if(arr[c]>=start){
                    
                    start = arr[c] + 1;
                }
            }
            arr[c] = i;
            len = Math.max(len, i - start + 1);
        }
        
        return len;
        
        
    }
}

