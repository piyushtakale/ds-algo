// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public String convert(String s, int numRows) {
        int n = s.length();
        if (numRows > 1 && numRows < n) {
            char ans[] = new char[n];
            char og[] = s.toCharArray();

            int j = getJumpPoint(0, n, numRows);
            int jumper = j;
            int jumpera = j;
            int jumperb = j;
            int row = 0;
            ans[0] = og[0];
            for (int c = 1; c < n; c++) {
                if (j >= n) {
                    j = ++row;
                    jumpera = jumpera - 2;
                    jumper = jumpera;
                    jumperb = getJumpPoint(0, n, numRows) - jumpera;
                    if (jumper < 1) {
                        jumper = getJumpPoint(0, n, numRows);
                        jumpera = jumper;
                        jumperb = jumper;
                    }

                }
                ans[c] = og[j];
                j += jumper;

                if (jumper == jumpera)
                    jumper = jumperb;
                else
                    jumper = jumpera;

            }
            return new String(ans);
        }

        return s;
    }

    public int getJumpPoint(int i, int l, int row) {
        return (row - 1) * 2;

    }
}

