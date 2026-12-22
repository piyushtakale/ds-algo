// ----- Local compile/run support (not part of LeetCode submission) -----

import java.util.*;
import java.util.Arrays;

class Solution {
    public int[][] merge(int[][] intervals) {
        Arrays.sort(intervals, (a,b) -> a[0] - b[0]);

        int i = 1;
        int small = intervals[0][0], big = intervals[0][1];

        List<int[]> merges = new ArrayList<>();

        while(i < intervals.length){
            if(intervals[i][0] <= big){
                big = big > intervals[i][1] ? big : intervals[i][1];
            }
            else{
                merges.add(new int[]{small, big});
                small = intervals[i][0];
                big = intervals[i][1];
            }
            i++;
        }
        merges.add(new int[]{small, big});
        int res[][] = new int[merges.size()][2];
        res = merges.toArray(res);
        return res;
    }
}

