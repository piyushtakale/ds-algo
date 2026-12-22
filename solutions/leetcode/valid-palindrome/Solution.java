// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public boolean isPalindrome(String s) {
char arr[] = s.toLowerCase().replaceAll("[^a-z0-9]", "").toCharArray();
        int i = 0;
        int j = arr.length - 1;
        System.out.println(arr);
        while(i < j){

            if(arr[i] == arr[j]) {
                i++;
                j--;
                continue;}
            else return false;

        }
        return true;
    }
}

