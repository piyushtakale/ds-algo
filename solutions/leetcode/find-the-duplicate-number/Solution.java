// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public int findDuplicate(int[] arr) {
        int dupli = -1;
        int n = arr.length;
        for(int i = 0 ; i < n ; i++){
            int index = arr[i] % n;
            if(arr[index] < n * 2){
                arr[index] += n;
            }
        }

        for(int i = 0 ;i < n ;i++) {
            if (arr[i] / n == 2) {
                dupli = i;
            }
        }

        for(int i = 0 ;i < n ;i++) {
            arr[i] = arr[i] % n;
        }

        return dupli;
    }
}

