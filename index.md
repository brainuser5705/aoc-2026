# Writeups

## Day 1

Brute force solution:
- *Time*: $O(N log N)$
- *Space*: $O(N)$

1. go through each line and incrementing its count
2. sort by the value in reverse order (or not)
3. `math.prod` for the three lowest indexed value