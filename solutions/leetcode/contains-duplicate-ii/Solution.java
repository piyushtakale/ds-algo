// ----- Local compile/run support (not part of LeetCode submission) -----

import java.util.*;

class Solution {
    public boolean containsNearbyDuplicate(int[] nums, int k) {
        HashSet<Integer> set = new HashSet<>();
        int n = nums.length;
        for(int i = 0; i<= k && i <n; i++){
            if(set.contains(nums[i])) return true;
            set.add(nums[i]);
        }
        for(int i = k+1; i < n; i++){
            set.remove(nums[i-k-1]);
            if(set.contains(nums[i])) return true;
            set.add(nums[i]);
        }
        return false;
    }
}

