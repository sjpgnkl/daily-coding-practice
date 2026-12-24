# Day 11: Merge Intervals

Given a list of intervals, merge all overlapping or touching intervals
and return the result sorted by start.

Approach: sort by start time, then sweep once, extending the last merged
interval whenever the next one starts before it ends. This runs in
O(n log n) time (dominated by the sort) and O(n) extra space.

Run:

```bash
python3 day-11/merge_intervals.py
```

The script runs a few `assert` self-tests, including touching intervals,
the empty list, and one interval fully containing another.
