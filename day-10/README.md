# Day 10: Sliding Window

Find the maximum sum of any contiguous subarray of fixed length `k`.

Approach: sum the first window, then slide it one step at a time by
adding the incoming element and subtracting the outgoing one, tracking
the best sum seen. This runs in O(n) time and O(1) extra space.

Run:

```bash
python3 day-10/sliding_window.py
```
