You are given a string s consisting of lowercase English letters.

You must repeatedly perform the following operation while the string s has at least two consecutive characters:

Remove the leftmost pair of adjacent characters in the string that are consecutive in the alphabet, in either order (e.g., 'a' and 'b', or 'b' and 'a').
Shift the remaining characters to the left to fill the gap.
Return the resulting string after no more operations can be performed.

Note: Consider the alphabet as circular, thus 'a' and 'z' are consecutive.

  class Solution {
    public String resultingString(String s) {
        StringBuilder st = new StringBuilder();

        for (char c : s.toCharArray()) {
            int n = st.length();

            if (n > 0) {
                char t = st.charAt(n - 1);
                int d = Math.abs(t - c);

                if (d == 1 || d == 25) {
                    st.deleteCharAt(n - 1);
                    continue;
                }
            }
            st.append(c);
        }
        return st.toString();
    }
}
