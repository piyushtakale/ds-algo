#!/usr/bin/env python3
"""Write tracking/revision-hints.json with deep hints for all imported AM-300 solutions."""

from __future__ import annotations

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "tracking" / "revision-hints.json"
SOLUTIONS = REPO / "solutions" / "leetcode"

SLUGS: tuple[str, ...] = (
    "two-sum",
    "add-two-numbers",
    "longest-substring-without-repeating-characters",
    "zigzag-conversion",
    "reverse-integer",
    "palindrome-number",
    "container-with-most-water",
    "longest-common-prefix",
    "valid-parentheses",
    "remove-duplicates-from-sorted-array",
    "search-in-rotated-sorted-array",
    "count-and-say",
    "first-missing-positive",
    "group-anagrams",
    "merge-intervals",
    "search-a-2d-matrix",
    "merge-sorted-array",
    "best-time-to-buy-and-sell-stock",
    "best-time-to-buy-and-sell-stock-ii",
    "valid-palindrome",
    "single-number",
    "reverse-words-in-a-string",
    "intersection-of-two-linked-lists",
    "majority-element",
    "rotate-array",
    "reverse-bits",
    "number-of-1-bits",
    "isomorphic-strings",
    "kth-largest-element-in-an-array",
    "contains-duplicate-ii",
    "product-of-array-except-self",
    "move-zeroes",
    "find-the-duplicate-number",
    "range-sum-query-immutable",
    "increasing-triplet-subsequence",
    "counting-bits",
    "reverse-string",
    "ransom-note",
    "is-subsequence",
    "maximum-average-subarray-i",
    "design-hashmap",
    "middle-of-the-linked-list",
    "remove-all-adjacent-duplicates-in-string",
    "maximum-number-of-balloons",
    "number-of-good-pairs",
    "number-of-zero-filled-subarrays",
)


def deep_hints() -> dict[str, dict[str, str]]:
    return _HINTS


def main() -> int:
    hints = deep_hints()
    missing = [s for s in SLUGS if s not in hints]
    if missing:
        raise SystemExit(f"missing hint entries: {missing}")
    extra = set(hints) - set(SLUGS)
    if extra:
        raise SystemExit(f"unexpected hint keys: {sorted(extra)}")
    for slug in SLUGS:
        sol = SOLUTIONS / slug / "Solution.java"
        if not sol.is_file():
            raise SystemExit(f"missing {sol}")
    ordered = {slug: hints[slug] for slug in SLUGS}
    OUT.write_text(json.dumps(ordered, indent=2) + "\n", encoding="utf-8")
    print(len(ordered))
    return 0


# Content below is tailored to each solutions/leetcode/<slug>/Solution.java in this repo.
_HINTS: dict[str, dict[str, str]] = {
    "two-sum": {
        "pattern": "Hash map complement lookup",
        "problem_asks": "Given an integer array and a target sum, return the indices of two distinct elements that add up to the target. You may assume exactly one valid pair exists and you may not reuse the same element twice.",
        "how_your_solution": (
            "1. Create an empty `HashMap` from value to index.\n"
            "2. Walk the array left to right with index `i`.\n"
            "3. Before inserting `nums[i]`, check whether `target - nums[i]` is already a key; if yes, return the stored index and `i`.\n"
            "4. Otherwise put `nums[i] -> i` into the map and continue.\n"
            "5. If the loop finishes without a match, return `{0, 0}` (the problem normally guarantees a pair exists)."
        ),
        "why_it_works": "Each number is seen once. When you are at index `i`, the map holds every earlier value with its index. If a partner for `nums[i]` appeared earlier, its index is returned immediately, so you never need a nested scan. Storing after the check avoids pairing an element with itself at the same index.",
        "edge_cases": "Duplicate values are fine because you only query the map before overwriting that value's index. Negative targets and negative array entries behave like any other integers. If the guarantee of one solution were removed, the final `{0, 0}` would be a weak fallback and should be revisited.",
        "complexity": "One pass over the array: linear time in the number of elements. The map may hold up to linear extra space in the worst case.",
        "memory_hook": "While scanning, ask: 'Have I already seen what I need to reach the target?' Store each value after you look for its complement.",
    },
    "add-two-numbers": {
        "pattern": "Linked list digit-by-digit addition with carry",
        "problem_asks": "Two non-empty linked lists represent non-negative integers in reverse digit order. Add the two numbers and return the sum as a linked list in the same reverse-digit format.",
        "how_your_solution": (
            "1. Use pointers `temp1` and `temp2` on the two lists, a dummy head, and `temp` to build the answer list.\n"
            "2. While both nodes exist, add their values plus `prevsum` (carry), advance both pointers, append a new node with `num % 10`, and set `prevsum = num / 10`.\n"
            "3. Drain whichever list still has nodes, still folding in `prevsum` each step.\n"
            "4. If carry remains after both lists end, append one more node with that carry.\n"
            "5. Return `head.next` to skip the dummy."
        ),
        "why_it_works": "Digits are aligned by position because both lists use least-significant digit first. Adding with a running carry matches grade-school addition. Processing leftover digits on one list handles different lengths. A final carry node covers cases like 99 + 1.",
        "edge_cases": "Lists of different lengths rely on the two tail loops. When one list ends mid-carry, the remaining carry still propagates. Ensure you do not drop a final carry when `prevsum` is non-zero after both lists are null.",
        "complexity": "Time is linear in the total number of digits (nodes) across both lists. Extra space is constant aside from the output nodes you must allocate.",
        "memory_hook": "Walk both lists in parallel; each new digit is sum mod 10, carry is sum divided by 10, then clean up the longer tail and a possible last carry node.",
    },
    "longest-substring-without-repeating-characters": {
        "pattern": "Sliding window with last-seen positions",
        "problem_asks": "Find the length of the longest contiguous substring of a given string that contains no repeated character.",
        "how_your_solution": (
            "1. Return 0 for an empty string; your code also treats an all-whitespace string as length 1 via `trim`.\n"
            "2. Keep `arr[128]` initialized to -1, storing the last index of each character code.\n"
            "3. Scan with index `i` and window start `start`; for character `c`, if `arr[c]` is inside the current window (`>= start`), move `start` to `arr[c] + 1`.\n"
            "4. Record `arr[c] = i` and update `len` with `max(len, i - start + 1)`.\n"
            "5. Return `len` after the scan."
        ),
        "why_it_works": "The window `[start, i]` always excludes prior occurrences of the current character by jumping `start` just past the old index. Updating the maximum window length at every step captures the best valid substring ending at each position. The array of last indices gives constant-time duplicate detection.",
        "edge_cases": "Your whitespace shortcut returns 1 for strings that trim to empty even when the raw string has characters—know that quirk if inputs are only spaces. Repeated characters far apart should not shrink the window incorrectly because you only react when the old index lies inside the window.",
        "complexity": "A single left-to-right scan: linear time in string length. The auxiliary array of 128 integers is constant extra space.",
        "memory_hook": "Last-seen index per character; if that index is still inside the window, jump the left border to one past it.",
    },
    "zigzag-conversion": {
        "pattern": "Index jumping simulation on zigzag read order",
        "problem_asks": "Arrange the characters of a string into a zigzag pattern with a given number of rows, then read line by line and return that concatenation.",
        "how_your_solution": (
            "1. If `numRows` is not strictly between 1 and `n`, return the original string unchanged.\n"
            "2. Allocate `ans` and copy source characters from `og` using a walking index `j` and alternating jump sizes.\n"
            "3. Start `j` at `getJumpPoint(0, n, numRows)` which returns `(numRows - 1) * 2`, and place `og[0]` at `ans[0]`.\n"
            "4. For each output position, when `j` goes past the end, reset to the next starting row and adjust `jumpera` / `jumperb` for the down-then-up stride pattern.\n"
            "5. Toggle between the two jump distances after each step until the output array is filled, then return `new String(ans)`."
        ),
        "why_it_works": "Zigzag traversal visits indices in a periodic pattern: a long vertical step followed by a shorter diagonal step. Your loop mimics that walk by alternating jump lengths derived from row count, filling the output in row-major read order without explicitly building row buckets.",
        "edge_cases": "When `numRows == 1` or `numRows >= n`, you correctly skip transformation. Off-by-one on jump tuning is easy—your `getJumpPoint` encodes the vertical span `(rows - 1) * 2`. Very short strings should still return unchanged.",
        "complexity": "You touch each output position once: linear time in string length. The answer buffer uses linear extra space.",
        "memory_hook": "Simulate the cursor that reads the zigzag: alternate two step sizes based on row count instead of materializing every row.",
    },
    "reverse-integer": {
        "pattern": "Digit peeling with overflow guard",
        "problem_asks": "Reverse the digits of a signed 32-bit integer. Return zero if the reversed value does not fit in 32-bit signed range.",
        "how_your_solution": (
            "1. Use a `long` accumulator `y` initialized to zero.\n"
            "2. While `x` is non-zero, set `y = y * 10 + (x % 10)` and integer-divide `x` by 10.\n"
            "3. After the loop, compare `y` against `Integer.MAX_VALUE` and `Integer.MIN_VALUE`.\n"
            "4. Return 0 when out of range; otherwise cast `y` to `int`."
        ),
        "why_it_works": "Peeling digits from the right builds the reversed number in one pass. Using `long` for `y` lets you detect overflow after the fact without tricky per-step checks. Trailing zeros in the input become leading zeros in the math and naturally disappear in the reconstructed integer.",
        "edge_cases": "Input zero ends the loop immediately and returns 0. Values near `Integer.MAX_VALUE` and `MIN_VALUE` must return 0 after reversal (for example 1534236469). Negative inputs work because `%` and `/` preserve sign in Java.",
        "complexity": "The number of iterations is proportional to the digit count of the absolute value—logarithmic in the magnitude of `x`. Only constant extra variables are used.",
        "memory_hook": "Pop digits into a wide buffer; if the buffer no longer fits a 32-bit int, answer zero.",
    },
    "palindrome-number": {
        "pattern": "Full digit reversal comparison",
        "problem_asks": "Decide whether an integer reads the same forward and backward without converting it to a string.",
        "how_your_solution": (
            "1. Immediately return false for negative `x`.\n"
            "2. Copy `x` into `temp` and build `palin` by repeatedly `palin = palin * 10 + temp % 10` with `temp /= 10`.\n"
            "3. Return whether `x == palin` after all digits are reversed."
        ),
        "why_it_works": "Reconstructing the entire reversed number and comparing to the original is a direct test of palindrome property for decimal representation. Negative numbers are excluded because the minus sign breaks symmetry.",
        "edge_cases": "Single-digit numbers reverse to themselves. Numbers ending in zero (except 0 itself) cannot be palindromes when reversed without leading zeros—your full reversal handles that. Zero should return true.",
        "complexity": "Time scales with the number of digits—logarithmic in `x`. Space is constant aside from a few integers.",
        "memory_hook": "Reverse every digit into a second integer; palindrome means original equals reversed.",
    },
    "container-with-most-water": {
        "pattern": "Two pointers with greedy inward move",
        "problem_asks": "Given vertical lines at x-coordinates with heights, pick two lines so the formed container holds as much water as possible. Return that maximum area.",
        "how_your_solution": (
            "1. Set `left` to 0, `right` to last index, and `max` to `Integer.MIN_VALUE`.\n"
            "2. While `left < right`, compute area as `min(height[left], height[right]) * (right - left)` and update `max`.\n"
            "3. If the left height is smaller, increment `left`; otherwise decrement `right`.\n"
            "4. Return `max` when pointers meet."
        ),
        "why_it_works": "Area is limited by the shorter side. Moving the pointer at the shorter line inward is the only move that might uncover a taller limiting height; moving the taller side would only shrink width without increasing the minimum height. Tracking the maximum along this walk considers every viable improvement.",
        "edge_cases": "Two elements are the minimum nontrivial case—compute once and move. All equal heights still benefit from scanning inward. Very skewed arrays work because the shorter side always drives the pointer that moves.",
        "complexity": "Each pointer moves at most n times: linear time. Only a constant number of index variables are stored.",
        "memory_hook": "Wide window first; always discard the shorter wall because keeping it cannot beat a narrower but possibly taller partner.",
    },
    "longest-common-prefix": {
        "pattern": "Sort strings then compare ends",
        "problem_asks": "Given an array of strings, return the longest prefix string shared by all of them. Return an empty string if none exists.",
        "how_your_solution": (
            "1. Sort the input array `strs` lexicographically.\n"
            "2. Take `first = strs[0]` and `last = strs[strs.length - 1]` after sorting.\n"
            "3. Walk index `i` through characters of `first`, comparing `first.charAt(i)` to `last.charAt(i)`.\n"
            "4. On mismatch, return the prefix collected so far in `answer`.\n"
            "5. If all characters of `first` match up to its length, return the full `answer`."
        ),
        "why_it_works": "After sorting, any common prefix of the entire set must appear at the start of both the smallest and largest strings in sorted order. Comparing only those two strings character by character is enough; the middle strings cannot introduce a longer shared prefix than what those extremes share.",
        "edge_cases": "A single-string array compares `first` and `last` as the same word—returns the whole word. Empty string in the array causes early mismatch at index 0. When `first` is shorter than mismatch point on `last`, the loop bound is `first.length()` which is correct.",
        "complexity": "Sorting dominates: roughly n log n string comparisons times average length. The scan afterward is linear in the shortest of the two extreme strings. Extra space is linear in the prefix builder in the worst case.",
        "memory_hook": "Sort, then only fight the first and last strings character by character—the extremes squeeze the common prefix.",
    },
    "valid-parentheses": {
        "pattern": "Stack-like array for bracket matching",
        "problem_asks": "Given a string containing only brackets `()[]{}`, determine whether it is valid: every opener has a matching closer in the correct order.",
        "how_your_solution": (
            "1. Convert the string to a char array and use a manual stack array with index `pointer` starting at -1.\n"
            "2. On an opening bracket, push it with `stack[++pointer] = c`.\n"
            "3. On a closing bracket, if the stack is empty (`pointer == -1`), return false.\n"
            "4. For `}`, `]`, or `)`, verify the top matches the expected opener; if not, return false; else decrement `pointer`.\n"
            "5. After the scan, return true only if `pointer == -1` (all openers matched)."
        ),
        "why_it_works": "The most recent unmatched opener must close next—last-in-first-out order. Checking the stack top against each closer enforces correct nesting and type. Ending with an empty stack means every opener was paired.",
        "edge_cases": "A string starting with a closer fails immediately. Strings with only openers leave a nonempty stack. Interleaved types like `([)]` fail when the top type does not match.",
        "complexity": "Each character is pushed or popped once: linear time. The stack array is at most the string length in the worst case.",
        "memory_hook": "Open pushes, close must cancel the latest open—empty stack at the end wins.",
    },
    "remove-duplicates-from-sorted-array": {
        "pattern": "Slow writer for unique sorted values",
        "problem_asks": "Remove duplicates in-place from a sorted integer array so each value appears at most once. Return k, the count of unique elements, with the first k slots holding those values in order.",
        "how_your_solution": (
            "1. If length is 0, the loops still work; otherwise start with `k = 1` and `num = nums[0]` as the last written unique.\n"
            "2. Scan from index 1 while comparing `nums[i]` to `num`.\n"
            "3. When `nums[i]` differs, write it at `nums[k++]` and set `num` to that new value.\n"
            "4. Return `k` as the unique count."
        ),
        "why_it_works": "Sorted input groups equal values together, so a single comparison against the last kept value detects a new unique. The write pointer `k` always marks the next slot for a new distinct element, preserving order among uniques.",
        "edge_cases": "Length 0 or 1 returns k unchanged. All identical elements leave k = 1. No extra clearing is required beyond the first k positions for grading on typical platforms.",
        "complexity": "One pass: linear time in array length. In-place with only two index variables—constant extra space.",
        "memory_hook": "Sorted means duplicates are neighbors—slow pointer writes only when the neighbor differs from the last kept value.",
    },
    "search-in-rotated-sorted-array": {
        "pattern": "Binary search on a rotated sorted array",
        "problem_asks": "Search a target value in an array that was sorted ascending and then rotated at an unknown pivot. Return the index or -1 if absent.",
        "how_your_solution": (
            "1. Initialize `left`, `right`, and a flag `saral` that becomes true when `nums[left] < nums[right]` (fully sorted segment).\n"
            "2. Each iteration checks `left` and `right` endpoints for the target, then computes `mid`.\n"
            "3. When `saral` is false (rotation visible), decide which half is sorted by comparing `nums[mid]` to `nums[left]`, and narrow search to the half that can still contain the target.\n"
            "4. When `saral` is true, run standard binary search: go right if target is greater than `nums[mid]`, else go left.\n"
            "5. Return -1 if the loop ends without a hit."
        ),
        "why_it_works": "In a rotated array, at least one of the halves `[left,mid]` or `[mid,right]` is sorted. Knowing which side is sorted lets you test whether the target lies inside that contiguous sorted range and discard the other side. When endpoints already show global sorted order, ordinary binary search is safe.",
        "edge_cases": "Check endpoints before mid to catch targets on borders. The `saral` flag assumes once `nums[left] < nums[right]` the segment is sorted—valid while your shrink logic keeps that property. Duplicate values are not in the base problem but would complicate sorted-half detection.",
        "complexity": "Each step halves the search range: logarithmic time in array length. Constant extra variables only.",
        "memory_hook": "Find the sorted half each step; throw away the side that cannot still hold the target, or switch to plain binary search when both ends look ordered.",
    },
    "count-and-say": {
        "pattern": "Recursive run-length encoding rows",
        "problem_asks": "Generate the nth term of the count-and-say sequence: each term describes the previous term as repetitions followed by the digit being repeated, starting from \"1\".",
        "how_your_solution": (
            "1. Base case: if `n == 1`, return the string `\"1\"`.\n"
            "2. Recursively obtain the previous row `s = countAndSay(n - 1)`.\n"
            "3. Scan `s` with running `count` and current `letter`, extending `count` while characters match.\n"
            "4. On change, append `count` then `letter` to `res`, reset count and letter.\n"
            "5. After the loop, append the final run and return `res`."
        ),
        "why_it_works": "Each row is a deterministic length-encoding of the prior row, so recursion reaches the base and builds upward. The local run-length scan groups identical consecutive digits exactly as the rule specifies.",
        "edge_cases": "Large `n` can make strings grow quickly—recursion depth is n so very large n risks stack limits. Single-character previous rows still emit one count-digit pair at the end. Ensure the final run after the loop is appended—your code does this with `res = res + count + letter`.",
        "complexity": "Time grows with the total length of generated strings across levels—much larger than linear in n alone. Recursion uses stack space linear in n.",
        "memory_hook": "Build row n by reading row n-1 aloud: compress equal neighbors into count-then-digit chunks.",
    },
    "first-missing-positive": {
        "pattern": "Presence marking in a boolean table",
        "problem_asks": "Find the smallest positive integer that does not appear in the given unsorted array. Aim for linear time and constant extra space beyond what you allocate.",
        "how_your_solution": (
            "1. Allocate boolean array `arr` of length `n = nums.length`.\n"
            "2. For each value in `nums`, if it is between 1 and n inclusive, set `arr[nums[i] - 1] = true`.\n"
            "3. Scan indices `i` from 0; return `i + 1` for the first index where `arr[i]` is still false.\n"
            "4. If every slot 1..n is marked present, return `n + 1`."
        ),
        "why_it_works": "Only positives up to n matter for the answer inside `[1,n]`; larger numbers can be ignored for marking. Index `i` in the boolean table represents whether integer `i+1` occurred. The first gap in that table is the smallest missing positive.",
        "edge_cases": "All numbers out of range force returning 1 when index 0 stays unmarked, or `n+1` when 1..n all appear. Zeros and negatives are skipped by the guard. Duplicates only need one mark.",
        "complexity": "Two linear passes over the input plus one over the boolean table: linear time in n. The boolean table is linear extra space (the problem allows this style of auxiliary array).",
        "memory_hook": "Only care about 1 through n—stamp index value-minus-one when you see a valid number, then walk for the first unstamped slot.",
    },
    "group-anagrams": {
        "pattern": "Frequency signature hashing",
        "problem_asks": "Group strings that are anagrams of each other. Return the groups in any order, with words inside a group in any order.",
        "how_your_solution": (
            "1. Maintain `anagramMap` from signature string to list of words.\n"
            "2. For each `str`, count letters in `charCount[26]`.\n"
            "3. Build a key by appending `letter:count,` pairs for every nonzero count into a `StringBuilder`.\n"
            "4. Use `putIfAbsent` on the key, then add `str` to that list.\n"
            "5. Return `new ArrayList<>(anagramMap.values())`."
        ),
        "why_it_works": "Anagrams produce identical frequency signatures, and your colon-separated encoding uniquely represents the multiset of letters for lowercase inputs. Distinct signatures never collide, so each list in the map is a correct anagram class.",
        "edge_cases": "Empty strings share the empty signature. Single-letter words map to their own keys. Non-lowercase inputs would break the 26-bucket assumption—this solution targets lowercase words as on typical tests.",
        "complexity": "For n strings of average length k, building keys costs roughly linear in total characters. Hash map storage is linear in the number of words plus key material.",
        "memory_hook": "Turn each word into a letter-count recipe string; words with the same recipe belong in the same bucket.",
    },
    "merge-intervals": {
        "pattern": "Sort by start then sweep merge",
        "problem_asks": "Merge all overlapping intervals and return a list of disjoint intervals covering the same union.",
        "how_your_solution": (
            "1. Sort `intervals` by ascending start `a[0]`.\n"
            "2. Track current merged bounds `small` (start) and `big` (end) from the first interval.\n"
            "3. Walk `i` from 1; if `intervals[i][0] <= big`, extend `big` to the larger of `big` and `intervals[i][1]`.\n"
            "4. Otherwise push `[small, big]` to `merges`, then reset `small` and `big` to the new interval.\n"
            "5. After the loop, append the final interval and convert `merges` to a `int[][]` with `toArray`."
        ),
        "why_it_works": "Sorted starts ensure you only need to compare against the latest active interval. Overlap is exactly `next.start <= current.end`; extending `big` absorbs chained overlaps. Flushing when a gap appears preserves disjoint merged pieces in order.",
        "edge_cases": "Empty input would throw on `intervals[0]`—not in typical tests. Touching intervals like `[1,2]` and `[2,3]` merge because start equals end. Single interval returns one pair.",
        "complexity": "Sorting dominates: n log n intervals; the sweep is linear. Output list is linear in the number of merged intervals.",
        "memory_hook": "Sort starts, keep a live `[small,big]`; when the next start slips inside, stretch the end—otherwise ship the live interval and start fresh.",
    },
    "search-a-2d-matrix": {
        "pattern": "Binary search on last column then row",
        "problem_asks": "In a matrix where each row is sorted left to right and the first element of a row is greater than the last element of the previous row, decide if a target exists.",
        "how_your_solution": (
            "1. Handle empty row or column early with false.\n"
            "2. Binary search rows using the value in the last column `mat[mid][j]` with `j = c-1`: if last column value is less than target, move down; else move up.\n"
            "3. Pin `row = left` after row search; check `mat[row][left]` and endpoints as you go.\n"
            "4. Binary search within that row on indices `[0, c-1]` comparing `mat[row][mid]` to target.\n"
            "5. Return true if `mat[row][left]` equals target after search; otherwise false."
        ),
        "why_it_works": "The last column is strictly increasing down the rows under the problem constraints, so binary search on it finds a row whose last entry is at least as large as earlier rows' ends, landing on the only row that might contain the target. A second binary search on that row exploits sorted rows.",
        "edge_cases": "You check `mat[left][j]` before row binary search catches targets sitting on corner cells. When `left == right` in row search, ensure you still verify the final cell in the column search path. Empty matrix returns false immediately.",
        "complexity": "Two binary searches: logarithmic in row count plus logarithmic in column count. Constant extra aside from indices.",
        "memory_hook": "Hunt the row using the right-edge staircase, then ordinary binary search across that single row.",
    },
    "merge-sorted-array": {
        "pattern": "Merge from the rear to avoid overwrite",
        "problem_asks": "Merge two sorted arrays where the first array has room at the end for the second. The first m elements are data; the rest is buffer. Do this in place.",
        "how_your_solution": (
            "1. Set `i = m - 1`, `j = n - 1`, and write index `k = m + n - 1`.\n"
            "2. While `j >= 0`, compare `nums1[i]` and `nums2[j]` when `i >= 0`.\n"
            "3. Place the larger at `nums1[k--]` and decrement the pointer it came from.\n"
            "4. When `i` is exhausted, your loop still copies remaining `nums2` elements because the branch always takes from `nums2` when `nums1[i]` is unavailable.\n"
            "5. Stop when `j` is negative—leftover `nums1` pieces are already in place."
        ),
        "why_it_works": "Filling from the back never destroys an unmerged value in the original m slots because you only write into positions not yet finalized. This is the standard safe in-place merge for inputs with trailing space.",
        "edge_cases": "When all elements of `nums2` are smaller, you still copy them all from the back. When `n == 0`, the loop never runs. If `m == 0`, only `nums2` copies—ensure `i >= 0` guard behaves.",
        "complexity": "Each element moves at most once: linear in m plus n. In-place aside from pointers.",
        "memory_hook": "Largest tail first at index k—walk backward so you never stomp an unmoved value in the front array.",
    },
    "best-time-to-buy-and-sell-stock": {
        "pattern": "One transaction minimum buy tracking",
        "problem_asks": "With one purchase and one sale on different days, maximize profit from an array of daily prices.",
        "how_your_solution": (
            "1. Initialize `profit` to 0 and `min` to `prices[0]`.\n"
            "2. Loop `i` from 1 while updating profit when `prices[i] - min` beats `profit`.\n"
            "3. If `prices[i]` is below `min`, lower `min` to that price.\n"
            "4. Return `profit` after scanning all days."
        ),
        "why_it_works": "Any optimal sale on day i pairs with the cheapest buy on or before that day, which is exactly `min` at i. Tracking the best difference while updating the running minimum evaluates every profitable pair in one pass.",
        "edge_cases": "Decreasing-only prices leave profit at 0. A single day cannot trade. Large spreads pick the global minimum before the maximum that follows it.",
        "complexity": "One pass: linear time. Constant extra variables.",
        "memory_hook": "Cheapest buy so far on the left, best spread seen when today sells high.",
    },
    "best-time-to-buy-and-sell-stock-ii": {
        "pattern": "Greedy capture positive daily deltas",
        "problem_asks": "Maximize profit when you may complete as many transactions as you like (no overlapping holdings), still one share at a time.",
        "how_your_solution": (
            "1. Set `profit` to 0.\n"
            "2. Walk backward from the last day: compute `t = prices[i] - prices[i - 1]`.\n"
            "3. Whenever `t > 0`, add `t` to `profit`.\n"
            "4. Return total `profit`."
        ),
        "why_it_works": "Any ascent from one day to the next can be captured as its own buy-sell pair, and summing positive day-to-day gains equals the maximum achievable with unlimited trades because holding across rises aggregates the same profit.",
        "edge_cases": "Flat or declining stretches contribute zero. Large single jumps still count once via that day’s delta. Only adjacent differences are used—no explicit transaction list is built.",
        "complexity": "Single backward scan: linear time. Constant space.",
        "memory_hook": "Add every uphill step between neighbors—mountains become a pile of unit profits.",
    },
    "valid-palindrome": {
        "pattern": "Sanitize string then two-pointer compare",
        "problem_asks": "Given a string, check whether it is a palindrome after keeping only alphanumeric characters and ignoring case.",
        "how_your_solution": (
            "1. Lowercase the string, strip non-alphanumeric characters with `replaceAll`, and copy to `arr`.\n"
            "2. Set `i = 0`, `j = arr.length - 1`.\n"
            "3. While `i < j`, if `arr[i] != arr[j]` return false; otherwise move both pointers inward.\n"
            "4. Return true if the loop finishes."
        ),
        "why_it_works": "Preprocessing leaves only characters that matter for the palindrome test in a uniform case. Two pointers compare symmetric positions; any mismatch proves non-palindrome, and surviving to the center means symmetry holds throughout.",
        "edge_cases": "Empty or all-punctuation strings become empty arrays and return true. Your `System.out.println` on the char array is debug noise on LeetCode but harmless to logic. Mixed case is handled by lowercasing first.",
        "complexity": "Sanitization scans the string once; comparison is linear in cleaned length. Extra space holds the cleaned char array.",
        "memory_hook": "Clean to letters and digits, then meet in the middle—any mismatch breaks the palindrome.",
    },
    "single-number": {
        "pattern": "Bitwise exclusive-or cancellation",
        "problem_asks": "Every element appears twice except one. Find that single element using linear time and constant extra space.",
        "how_your_solution": (
            "1. Initialize `op` to 0.\n"
            "2. For each `n` in `nums`, update `op = op ^ n` (exclusive or on bits).\n"
            "3. Return `op` after all values are folded in."
        ),
        "why_it_works": "Exclusive or of a number with itself is zero, and zero is the identity for exclusive or. Pairs cancel completely, leaving only the bits of the unpaired value in `op`.",
        "edge_cases": "A single-element array returns that element. Order of values does not matter because exclusive or is commutative. Negative numbers work through two's-complement bit patterns in Java.",
        "complexity": "One pass over the array: linear time. Only one accumulator variable: constant extra space.",
        "memory_hook": "Fold every number with exclusive or—doubles vanish, the loner remains.",
    },
    "reverse-words-in-a-string": {
        "pattern": "Trim, compact tokens, reverse in place",
        "problem_asks": "Return a string with words separated by single spaces in reverse order, with no leading or trailing spaces.",
        "how_your_solution": (
            "1. `trim` the input and `split` on spaces with limit -1 to keep empty tokens from consecutive spaces.\n"
            "2. Compact non-empty trimmed tokens into the front of `arr`, counting valid words as `c`.\n"
            "3. Swap pairs in the first `c` slots to reverse word order in the array.\n"
            "4. Return `String.join(\" \", Arrays.copyOfRange(arr, 0, c))`."
        ),
        "why_it_works": "Splitting breaks on space boundaries; compaction removes gaps from multiple spaces. Reversing the token array reverses word order without building a stack. Joining with a single space produces normalized spacing.",
        "edge_cases": "Strings with many consecutive spaces shrink to one space between words after compaction. All-empty after trim yields `c == 0` and an empty join. Leading or trailing spaces are trimmed away before split.",
        "complexity": "Linear in string length for split, compaction, and join. The token array uses linear extra space.",
        "memory_hook": "Split, squeeze blanks out of the token list, swap tokens from both ends inward, join once.",
    },
    "intersection-of-two-linked-lists": {
        "pattern": "Two-pointer head swap after exhausting a list",
        "problem_asks": "Given heads of two singly linked lists that may intersect later, return the node where they merge, or null if they never share nodes.",
        "how_your_solution": (
            "1. Start pointers `one` at `headA` and `two` at `headB`.\n"
            "2. While `one != two`, advance each pointer; when a pointer hits null, jump it to the other list's head.\n"
            "3. Return `one` when they coincide (either at the intersection or both null)."
        ),
        "why_it_works": "After swapping heads at the end of a list, each pointer has walked the same total length: length A plus length B. That alignment synchronizes them at the intersection if one exists, or both become null if not.",
        "edge_cases": "Lists that never meet end with both pointers null—return null. Intersection at the first node is found immediately once aligned. Unequal list lengths are handled by the swap trick without measuring lengths explicitly.",
        "complexity": "Each pointer traverses at most twice the combined length: linear in total nodes. Constant extra pointers.",
        "memory_hook": "Walk both lists; when you fall off one, restart on the other—equal total steps meet at the merge or at null.",
    },
    "majority-element": {
        "pattern": "Boyer-Moore majority voting",
        "problem_asks": "Find the element that appears more than half the time in the array. You may assume it always exists.",
        "how_your_solution": (
            "1. Initialize candidate `a = nums[0]` and `count = 1`.\n"
            "2. For each later value, increment count when it matches `a`, otherwise decrement.\n"
            "3. When count hits zero, switch candidate to the current value and reset count to 1.\n"
            "4. Return `a` after the scan."
        ),
        "why_it_works": "The true majority outvotes all others combined; pairing different values cancels votes without eliminating the majority candidate in the end. The final surviving candidate is the majority when one is guaranteed.",
        "edge_cases": "Without the majority guarantee you would need a verification pass—here you skip that. All-same array never resets candidate. The algorithm uses constant memory regardless of distinct values.",
        "complexity": "One linear scan. Constant extra space.",
        "memory_hook": "Hold a champion and a balance—different numbers cancel; empty balance picks a new champion.",
    },
    "rotate-array": {
        "pattern": "Cyclic swaps by jump steps",
        "problem_asks": "Rotate an integer array to the right by k steps in place, where k may be larger than the length.",
        "how_your_solution": (
            "1. Set `n = nums.length` and `k = k % n`; return early if `k == 0`.\n"
            "2. If `k * 2 == n`, swap mirrored pairs in a simple loop for the half-rotation special case.\n"
            "3. Otherwise perform `n - 1` swaps following positions: start index `s`, repeatedly swap `nums[s]` with `nums[r]` where `r = (i + k) % n`.\n"
            "4. When `r` returns to `s`, increment `s` and continue the cycle from the next start.\n"
            "5. Stop after `n - 1` swaps, which rotates all elements."
        ),
        "why_it_works": "Each swap moves an element toward its final rotated position along a cycle of step size k modulo n. Handling the `k == n/2` case separately avoids broken cycles when two swaps would exchange only two elements repeatedly.",
        "edge_cases": "Reducing k modulo n prevents useless full spins. When k is half of n, your dedicated pairwise loop finishes the rotation. Starting new cycles from `s++` covers multiple disjoint cycles in the array.",
        "complexity": "Each index participates in constant swaps overall: linear time. In-place with a few indices.",
        "memory_hook": "Jump k slots mod n swapping into place; when a cycle closes, start the next untouched index—special-case half-turn.",
    },
    "reverse-bits": {
        "pattern": "Bit-by-bit reversal loop",
        "problem_asks": "Reverse the bits of a given 32-bit unsigned integer and return the result as a signed 32-bit integer with leading zeros in the input ignored in representation.",
        "how_your_solution": (
            "1. Initialize `reverse` to 0 and `m` to `Integer.MAX_VALUE`.\n"
            "2. While `m > 0`, left-shift `reverse`, copy the least significant bit of `n` into `reverse` when `n % 2 != 0`, then right-shift both `n` and `m`.\n"
            "3. After the loop, return `reverse << 1`."
        ),
        "why_it_works": "Each iteration pulls one bit off the right of `n` and appends it to the left of `reverse`, gradually mirroring the bit order. The loop bound tied to `Integer.MAX_VALUE` attempts to process a fixed number of bit positions before the final left shift.",
        "edge_cases": "Inputs with many leading zeros still depend on how many iterations run—compare against expected 32-bit reversal on samples. The trailing `<< 1` is specific to your implementation; mentally test against known examples like reversing 43261596.",
        "complexity": "Bounded bit iterations: constant time for fixed 32-bit width. Constant extra variables.",
        "memory_hook": "Shift answer left, steal n's last bit, shift n right—your version finishes with one extra left shift.",
    },
    "number-of-1-bits": {
        "pattern": "Count bits by repeated right shift",
        "problem_asks": "Count how many bits are set to one in the binary representation of a signed integer (hamming weight).",
        "how_your_solution": (
            "1. Initialize `count` to 0.\n"
            "2. While `n > 0`, increment `count` when `n % 2 != 0`, then unsigned-shift style divide by 2 via `n = n >> 1`.\n"
            "3. Return `count`."
        ),
        "why_it_works": "Examining the least significant bit each step counts ones; shifting right moves the next bit into that position. The loop stops once all meaningful bits are processed for nonnegative values.",
        "edge_cases": "Negative inputs in Java use sign extension on right shift—the loop condition `n > 0` may not terminate as expected for negatives; typical LeetCode tests often use nonnegative interpretations or unsigned APIs. Zero returns 0 immediately.",
        "complexity": "Up to one step per bit of the value: constant for 32-bit bounded integers. Constant space.",
        "memory_hook": "Peel the last bit; add one when it is set; chop the number in half until nothing remains.",
    },
    "isomorphic-strings": {
        "pattern": "Bidirectional character mapping",
        "problem_asks": "Determine whether two strings can map characters to each other one-to-one in order (isomorphic).",
        "how_your_solution": (
            "1. Maintain `map` from s-character to t-character and `amap` from t-character back to s-character.\n"
            "2. Walk index `i`; let `a` and `b` be the paired characters at `i`.\n"
            "3. If `a` is mapped, require the mapped value equals `b`; else if `b` is already mapped to a different s-character, return false.\n"
            "4. Otherwise insert both directions `a -> b` and `b -> a`.\n"
            "5. Return true if no conflict appears."
        ),
        "why_it_works": "Isomorphism needs both directions consistent: one s-character cannot map to two t-characters, and one t-character cannot receive two s-characters. Checking existing mappings before inserting new pairs enforces that bijection on the fly.",
        "edge_cases": "Different lengths would eventually index out of bounds—problem usually gives equal lengths. Characters repeating must repeat identically on the other side. Distinct characters mapping to the same target are caught by `amap`.",
        "complexity": "Single pass linear in string length. Two hash maps bounded by alphabet size.",
        "memory_hook": "Lock pairs in both directions—if either side already promised something else, it is not isomorphic.",
    },
    "kth-largest-element-in-an-array": {
        "pattern": "Size-k minimum priority heap",
        "problem_asks": "Return the kth largest element in an unsorted array (not the kth distinct, but kth in sorted descending order).",
        "how_your_solution": (
            "1. In `findKthLargest`, build array `heap` holding the first k elements from `arr`.\n"
            "2. Heapify upward after each insert by swapping while parent is greater than child (so the root holds the smallest among the k stored values).\n"
            "3. For each remaining element, if it exceeds `heap[0]`, replace the root and `adjustDown` to restore heap order.\n"
            "4. `adjustDown` compares children of a parent and swaps with the smaller child when needed, recursing while children exist.\n"
            "5. Return `heap[0]`—the smallest in the top-k set, which is the kth largest overall.\n"
            "(Your file exposes this logic as static methods inside `Solution`.)"
        ),
        "why_it_works": "Keeping only k elements in a min-ordered heap means the root is always the weakest among the current k largest seen. Any larger newcomer evicts that weakest. After processing all numbers, the root is exactly the kth largest.",
        "edge_cases": "k equals array length leaves the minimum of the whole array at the root. Duplicate values are allowed—heap compares raw integers. Ensure k is at most n when building the initial heap.",
        "complexity": "Roughly n times logarithmic k for heap maintenance. The heap array uses linear-in-k extra space.",
        "memory_hook": "Guard the k biggest with a min-at-top heap—anything bigger kicks out the heap's smallest guardian.",
    },
    "contains-duplicate-ii": {
        "pattern": "Sliding hash set window of size k",
        "problem_asks": "Return whether there are two distinct indices i and j such that `nums[i] == nums[j]` and `abs(i - j) <= k`.",
        "how_your_solution": (
            "1. Create `HashSet` and scan the first `min(k+1, n)` elements; return true immediately if a value is already in the set; add each value.\n"
            "2. For each index `i` from `k+1` to `n-1`, remove `nums[i - k - 1]` (the element leaving the window).\n"
            "3. If `nums[i]` is already in the set, return true; otherwise add it.\n"
            "4. Return false if no duplicate within distance is found."
        ),
        "why_it_works": "The set always holds values whose indices lie in the last k positions ending at the current index. Duplicate detection inside the set means two equal values appeared within window size k. Removing the sliding left border maintains that invariant.",
        "edge_cases": "When `k` is 0 the initial window is just index 0—no pair is allowed unless you treat distance zero specially (problem usually requires distinct indices). If `k` exceeds n, the first loop still caps at n. Removing before checking keeps window width correct.",
        "complexity": "Each index added and removed once: linear time. Set holds at most k plus one values: linear extra space in k.",
        "memory_hook": "Rolling set of the last k indices—duplicate inside means close enough neighbors.",
    },
    "product-of-array-except-self": {
        "pattern": "Prefix and suffix products without division",
        "problem_asks": "Return an array where each position holds the product of all input numbers except the number at that index. Do it without division and in linear time.",
        "how_your_solution": (
            "1. Allocate `arr` and walk left to right, storing running product of everything left of `i` into `arr[i]` while updating `product`.\n"
            "2. Reset `product` to 1 and walk right to left, multiplying `arr[i]` by the running product of everything to the right while updating `product`.\n"
            "3. Return `arr`."
        ),
        "why_it_works": "After the left pass, each slot holds the product of all earlier elements. The right pass folds in products of later elements, so each index ends with product of all values except itself—no division needed.",
        "edge_cases": "Zeros cause partial products to become zero where expected. Single-element array returns one slot with product 1 (empty product). Multiple zeros zero out many positions simultaneously via the sweeps.",
        "complexity": "Two linear passes: linear time in array length. Output array is required; aside from that, only one running product variable.",
        "memory_hook": "Left pass loads left-side product; right pass multiplies right-side product—division never appears.",
    },
    "move-zeroes": {
        "pattern": "Compact nonzeros forward preserving order",
        "problem_asks": "Move all zeros in an integer array to the end while keeping the relative order of non-zero elements in place.",
        "how_your_solution": (
            "1. Keep write index `j` starting at 0.\n"
            "2. Scan `i` across the array; when `nums[i] != 0`, if `i != j` copy value to `nums[j]` and set `nums[i] = 0`, then increment `j`.\n"
            "3. Finish when `i` reaches the end—zeros are implicitly shifted backward by swaps/copies."
        ),
        "why_it_works": "`j` marks the next slot that should hold the next nonzero in order. Writing nonzeros there and clearing old positions pushes zeros toward the tail without reordering nonzero values.",
        "edge_cases": "Already-zero-heavy arrays still progress because `j` only advances on nonzero hits. All-nonzero array may skip writes when `i == j`. Trailing zeros need no extra work after compaction.",
        "complexity": "Single scan: linear time. In-place constant extra indices.",
        "memory_hook": "Sweep with a write finger—every nonzero hops forward, zeros bubble to the tail.",
    },
    "find-the-duplicate-number": {
        "pattern": "Index marking by adding array length",
        "problem_asks": "An array of n plus one integers with values in [1, n] contains exactly one duplicated value (possibly more than once). Find that duplicate without modifying the sequence in a way that breaks the problem constraints—your code marks in place then restores.",
        "how_your_solution": (
            "1. First loop: for each index `i`, compute `index = arr[i] % n` and, if `arr[index] < n * 2`, add `n` to `arr[index]` to mark a visit.\n"
            "2. Second loop: if `arr[i] / n == 2`, record `dupli = i` as the answer index pattern your code uses.\n"
            "3. Third loop: restore each entry with `arr[i] % n`.\n"
            "4. Return `dupli`."
        ),
        "why_it_works": "Using values as pointers to indices turns the array into a frequency tally: adding n once tags that index as seen twice. Dividing by n after marking distinguishes unvisited, once-visited, and multiple-visit states while keeping values recoverable with modulo.",
        "edge_cases": "The returned value is an index `i` where the marking detected the duplicate slot—not always the duplicate number itself; verify against problem expectation on samples. Restoration pass is required so callers see the original array. Works because values stay bounded after modulo.",
        "complexity": "Three linear passes: linear time in n. In-place marking uses constant extra aside from a few variables.",
        "memory_hook": "Use the array as scratch paper—add length once when an index gets a second pointer visit, then peel marks off with modulo.",
    },
    "range-sum-query-immutable": {
        "pattern": "Prefix sums for constant-time range queries",
        "problem_asks": "Design a structure on an integer array that can return the sum of elements between indices left and right inclusive, many times quickly.",
        "how_your_solution": (
            "1. In the constructor, allocate `sums` and walk the input accumulating `sum`.\n"
            "2. After adding each `nums[i]`, store the running total into `sums[i]`.\n"
            "3. In `sumRange(left, right)`, if `left >= 1`, return `sums[right] - sums[left - 1]`.\n"
            "4. Otherwise return `sums[right]` directly (range starts at zero)."
        ),
        "why_it_works": "`sums[i]` holds sum from index 0 through i inclusive, so subtracting the prefix before `left` removes everything left of the range. Storing prefix totals once makes every query a subtraction.",
        "edge_cases": "Single-element arrays set `sums[0]` to that element. Query with `left == right` returns that element via either branch. Left zero branch avoids subtracting a nonexistent `left-1`.",
        "complexity": "Constructor is linear in array size; each query is constant time. The prefix array uses linear extra space.",
        "memory_hook": "Precompute running totals—answer a range by subtracting the prefix just before the left index.",
    },
    "increasing-triplet-subsequence": {
        "pattern": "Greedy scan from the right with two thresholds",
        "problem_asks": "Return whether the array has three indices i < j < k with strictly increasing values.",
        "how_your_solution": (
            "1. Track `max` and `max2` as doubles, both starting at negative infinity.\n"
            "2. Scan from the last index down to 0.\n"
            "3. If `nums[i] < max2`, return true immediately (found a third smaller element on the left).\n"
            "4. Else if `nums[i] >= max`, set `max = nums[i]`; else if `nums[i] > max2`, set `max2 = nums[i]`.\n"
            "5. If the scan finishes, return false."
        ),
        "why_it_works": "From the right, `max` is the largest seen and `max2` is the best candidate for a middle element smaller than `max` but large among remaining rights. Any value left of both that is smaller than `max2` completes a triple with something between it and `max`.",
        "edge_cases": "Duplicates can block strict increase—your comparisons use strict `<` at success and careful updates otherwise. Very short arrays fail naturally. Using doubles avoids integer sentinel edge cases on extreme values.",
        "complexity": "One backward pass: linear time. Constant extra variables.",
        "memory_hook": "Walk from the right keeping the best big pair—anything smaller than the middle partner on the left wins.",
    },
    "counting-bits": {
        "pattern": "Dynamic buildup of popcounts",
        "problem_asks": "For every number from 0 through n inclusive, return how many ones appear in its binary representation.",
        "how_your_solution": (
            "1. Allocate `counts` of size `n + 1`.\n"
            "2. For `i` from 1 to n, if `i` is odd set `counts[i] = 1`.\n"
            "3. Always add `counts[i >> 1]` (the count for i with last bit removed).\n"
            "4. Return `counts`."
        ),
        "why_it_works": "Removing the least significant bit (`i >> 1`) leaves a smaller number whose count is already known. Adding one when `i` is odd accounts for the trailing one bit. This builds all answers from prior answers.",
        "edge_cases": "`counts[0]` stays 0 by default. Powers of two pick up counts from their half. Large n still fills iteratively without recomputing bits from scratch each time.",
        "complexity": "Single loop to n: linear time in n. Output array is linear space.",
        "memory_hook": "Bits in i equals bits in i-without-last-bit plus whether i is odd.",
    },
    "reverse-string": {
        "pattern": "In-place two-pointer swap",
        "problem_asks": "Reverse a character array in place.",
        "how_your_solution": (
            "1. Let `n` be `s.length`.\n"
            "2. For `i` from 0 while `i < n / 2`, swap `s[i]` with `s[n - i - 1]` using temp char.\n"
            "3. Stop at the midpoint."
        ),
        "why_it_works": "Mirroring swaps from both ends progressively places every character in its mirrored final position without extra arrays.",
        "edge_cases": "Odd length leaves the middle character untouched. Length 0 or 1 loops zero times. Works on any char values including spaces.",
        "complexity": "Half the array is swapped: linear time. In-place constant extra.",
        "memory_hook": "Swap ends and walk inward until pointers meet.",
    },
    "ransom-note": {
        "pattern": "Letter frequency with hash map",
        "problem_asks": "Decide whether a ransom note string can be built using letters from a magazine string, consuming one magazine letter per note letter.",
        "how_your_solution": (
            "1. Count every character in `magazine` into `map`.\n"
            "2. Walk each character of `ransomNote`; if the map lacks it or its count is zero, return false.\n"
            "3. Otherwise decrement that character's count in the map.\n"
            "4. Return true if every note character succeeds."
        ),
        "why_it_works": "Counts encode available supply; each note letter reduces supply if available. Failure at any step means insufficient letters. Success after full scan means a multiset embedding exists.",
        "edge_cases": "Note longer than magazine fails when counts hit zero. Duplicate letters in the note require sufficient duplicate inventory. Characters absent from the magazine never enter the map and fail on lookup.",
        "complexity": "Linear in combined string lengths. Map size bounded by alphabet—linear extra in distinct letters.",
        "memory_hook": "Stock the magazine in a map—spend one coin per ransom letter or bail early.",
    },
    "is-subsequence": {
        "pattern": "Greedy match scan through t",
        "problem_asks": "Given strings s and t, check whether s is a subsequence of t (characters of s appear in t in order, not necessarily contiguous).",
        "how_your_solution": (
            "1. Set `i` for s at 0, loop `j` across t while `j < t.length()` and `i < s.length()`.\n"
            "2. When `t.charAt(j) == s.charAt(i)`, increment `i`.\n"
            "3. After the loop, return whether `i == s.length()` (all of s matched)."
        ),
        "why_it_works": "Greedy earliest matching of each s character preserves feasibility for later characters—skipping a match never helps. Reaching the end of s proves an ordered embedding in t.",
        "edge_cases": "Empty s should return true immediately—`i` starts at 0 and length 0 passes. s longer than t fails. Duplicate letters must match in order across t.",
        "complexity": "Single scan of t: linear time in t length. Constant extra indices.",
        "memory_hook": "March through t; whenever it equals the next needed letter of s, advance s's cursor—success means s ran out.",
    },
    "maximum-average-subarray-i": {
        "pattern": "Fixed-size sliding window sum",
        "problem_asks": "Find the maximum average value among all contiguous subarrays of length k in an integer array.",
        "how_your_solution": (
            "1. Sum the first k elements into `sum` and set `max` to `sum / k`.\n"
            "2. For each index `i` starting at k, subtract `nums[i - k]` and add `nums[i]` to slide the window.\n"
            "3. Update `max` when `sum / k` is larger.\n"
            "4. Return `max` after processing all windows."
        ),
        "why_it_works": "Every length-k window differs by removing one trailing element and adding one new element; tracking the running sum evaluates each window in constant time. Maximum average equals maximum sum divided by fixed k.",
        "edge_cases": "When array length equals k, only one window is checked. Floating division avoids integer truncation in averages. Negative numbers still compare correctly in double.",
        "complexity": "One pass after initial window: linear time in n. Constant extra aside from a few doubles.",
        "memory_hook": "Keep a k-wide sum sliding—drop the left end, add the right end, track the best average.",
    },
    "design-hashmap": {
        "pattern": "Direct-address table keyed by integer",
        "problem_asks": "Implement a hash map supporting put, get, and remove for integer keys and values with constraints suitable for LeetCode's simplified version.",
        "how_your_solution": (
            "1. `MyHashMap` allocates parallel `keys` and `values` arrays of length 10_000_000, initialized to -1.\n"
            "2. `put` writes `keys[key] = key` and `values[key] = value`, using the key itself as the array index.\n"
            "3. `get` returns `values[key]`.\n"
            "4. `remove` sets both `keys[key]` and `values[key]` back to -1."
        ),
        "why_it_works": "Keys are nonnegative and bounded in the puzzle, so direct indexing simulates a perfect hash with constant-time operations. Separating keys array is redundant but mirrors storage of occupancy via -1 sentinel in your fields.",
        "edge_cases": "Getting a missing key returns -1—which is also a valid stored value in some tests; this matches LeetCode's simplified contract. Removes must reset both arrays to mark emptiness. Memory is huge due to fixed array size—acceptable for the exercise size limits.",
        "complexity": "Each operation touches one array slot: constant time. Space is linear in the chosen maximum key span (very large fixed allocation).",
        "memory_hook": "When keys are small integers, the array index is the bucket—put writes there, get reads there, remove paints -1.",
    },
    "middle-of-the-linked-list": {
        "pattern": "Slow and fast pointer walk",
        "problem_asks": "Return the middle node of a singly linked list. If two middles exist, return the second one.",
        "how_your_solution": (
            "1. Start `slow` and `fast` at `head`.\n"
            "2. Loop forever: if `fast.next` is null, return `slow` (even length case first middle check).\n"
            "3. Advance `slow` one step and `fast` two steps via `fast = fast.next` then another next when continuing.\n"
            "4. If after advancing `fast.next` becomes null, return `slow` (second middle for even length).\n"
            "5. Otherwise continue the loop."
        ),
        "why_it_works": "Fast moves twice as fast, so when fast hits the end slow sits at the midpoint. Your double end-check returns the later middle when length is even by examining `fast.next` before and after micro-advances.",
        "edge_cases": "Single-node list returns that node when fast.next is null immediately. Two-node list should return the second node per problem tie rule—your checks target that. Null head is not handled explicitly.",
        "complexity": "Linear in list length—fast reaches end in about n over 2 steps. Constant extra pointers.",
        "memory_hook": "Tortoise and hare—when hare cannot take two steps, tortoise is at the middle (second middle if even).",
    },
    "remove-all-adjacent-duplicates-in-string": {
        "pattern": "Character stack for pair cancellation",
        "problem_asks": "Repeatedly remove adjacent duplicate characters until none remain, returning the final string.",
        "how_your_solution": (
            "1. Use char array `stack` with index `pointer` starting at -1.\n"
            "2. For each character `c`, if stack empty push it.\n"
            "3. If `c` equals `stack[pointer]`, pop by decrementing `pointer` (remove duplicate pair).\n"
            "4. Else push `c`.\n"
            "5. Build string from stack contents if any remain, otherwise return empty string."
        ),
        "why_it_works": "The stack holds the fully reduced prefix; identical neighbors collapse immediately, mimicking repeated scans in one pass. Order of survivors matches left-to-right processing.",
        "edge_cases": "All characters cancelling yields empty string. Single character survives on stack. Cascading removals like `abbaca` are handled as new neighbors meet after pop.",
        "complexity": "Each character pushed and popped at most once: linear time. Stack array linear in string length.",
        "memory_hook": "Stack the string—if the top matches the newcomer, erase both; else keep going.",
    },
    "maximum-number-of-balloons": {
        "pattern": "Frequency compare against word template",
        "problem_asks": "Given text, count how many times you can spell the word balloon using available letters (each use consumes one of each required letter).",
        "how_your_solution": (
            "1. Build `balloonMap` with frequency needed for each letter in `balloon`.\n"
            "2. Scan `text`, increment counts in `map` only for letters that appear in balloon.\n"
            "3. For each letter required by balloon, if text lacks it return 0; else divide text count by needed count per balloon.\n"
            "4. Take the minimum of those division results across letters and return it."
        ),
        "why_it_works": "Each balloon instance consumes a fixed multiset of letters; dividing available counts by per-word requirements yields how many instances that letter allows. The minimum across letters is the bottleneck count.",
        "edge_cases": "Letter `o` appears twice in balloon—your template map encodes that, so division uses the correct denominator. Missing any required letter forces immediate 0. Ignore letters outside balloon when counting text.",
        "complexity": "Linear scan of text plus constant work over five letters. Hash maps bounded by small alphabet.",
        "memory_hook": "Count usable letters, scale by how many each balloon needs, answer is the smallest quota.",
    },
    "number-of-good-pairs": {
        "pattern": "Frequency then combinations per value",
        "problem_asks": "Count pairs of indices (i, j) with i < j and `nums[i] == nums[j]`.",
        "how_your_solution": (
            "1. Count occurrences of each integer in `nums` using `HashMap`.\n"
            "2. Initialize `pairs` to 0.\n"
            "3. For each frequency `n` in the map values, add `(n - 1) * n / 2` to `pairs`.\n"
            "4. Return `pairs`."
        ),
        "why_it_works": "For a value appearing n times, any two distinct indices form a good pair; there are n choose 2 such pairs. Summing across values counts all index pairs with matching values exactly once.",
        "edge_cases": "All distinct numbers contribute zero pairs. One value repeated n times contributes the full combination count. Large frequencies need integer arithmetic within 32-bit limits on typical tests.",
        "complexity": "One pass to count plus one over distinct keys: linear time in array length. Map space linear in distinct values.",
        "memory_hook": "How many ways to pick two from a pile? Add that for every equal-value pile.",
    },
    "number-of-zero-filled-subarrays": {
        "pattern": "Running extension of zero-ending segments",
        "problem_asks": "Count how many contiguous subarrays contain only the value zero.",
        "how_your_solution": (
            "1. Initialize `total`, `local`, and `t` to 0.\n"
            "2. Walk the array; when `nums[i] == 0`, increment `t` and add `t` to `local`.\n"
            "3. When a nonzero appears, add `local` to `total`, reset `local` and `t` to 0.\n"
            "4. After the loop, add remaining `local` to `total` and return `total`."
        ),
        "why_it_works": "Inside a zero run of length t at position i, there are t subarrays ending at i (one for each start in the run). `local` accumulates those per-run contributions; flushing to `total` on breaks sums disjoint runs.",
        "edge_cases": "No zeros yields 0. A single zero adds 1. Long zero blocks add triangular numbers 1+2+...+length via the incremental `t` and `local` update.",
        "complexity": "Single pass: linear time. Constant extra counters.",
        "memory_hook": "In a zero streak, each new zero starts new subarrays equal to streak length—sum triangle numbers per block.",
    },
}


if __name__ == "__main__":
    raise SystemExit(main())