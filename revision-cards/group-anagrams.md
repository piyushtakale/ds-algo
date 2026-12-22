# Group Anagrams (`group-anagrams`)

**Difficulty:** Medium · **Pattern:** Frequency signature hashing · **Last revised:** 2026-12-22

## What the problem is asking

Group strings that are anagrams of each other. Return the groups in any order, with words inside a group in any order.

## How your solution works

1. Maintain `anagramMap` from signature string to list of words.
2. For each `str`, count letters in `charCount[26]`.
3. Build a key by appending `letter:count,` pairs for every nonzero count into a `StringBuilder`.
4. Use `putIfAbsent` on the key, then add `str` to that list.
5. Return `new ArrayList<>(anagramMap.values())`.

## Why this approach is correct

Anagrams produce identical frequency signatures, and your colon-separated encoding uniquely represents the multiset of letters for lowercase inputs. Distinct signatures never collide, so each list in the map is a correct anagram class.

## Edge cases and common mistakes

Empty strings share the empty signature. Single-letter words map to their own keys. Non-lowercase inputs would break the 26-bucket assumption—this solution targets lowercase words as on typical tests.

## Time and space

For n strings of average length k, building keys costs roughly linear in total characters. Hash map storage is linear in the number of words plus key material.

## If you forget the code in an interview

Turn each word into a letter-count recipe string; words with the same recipe belong in the same bucket.

## Links

- [LeetCode problem](https://leetcode.com/problems/group-anagrams/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/group-anagrams?list=am-300)
- [Your submission in this repo](../solutions/leetcode/group-anagrams/Solution.java)

