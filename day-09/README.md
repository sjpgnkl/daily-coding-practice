# Day 9: Two-sum

Given a list of integers and a target, find the indices of the two
numbers that add up to the target.

## Approach

Scan the list once while keeping a hash map from each value seen so far
to its index. For the current value, check whether its complement
(`target - value`) is already in the map; if so, those two indices are
the answer. This runs in O(n) time and O(n) extra space, instead of the
O(n^2) brute-force double loop.

## Run

```bash
python3 day-09/two_sum.py
```

The script runs a few `assert` self-tests, including duplicate values,
negative numbers, and the no-solution case.
