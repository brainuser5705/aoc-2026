# Writeups

## Day 1

Brute force solution:
- *Time*: O(N log N)
- *Space*: O(N)

1. go through each line and incrementing its count
2. sort by the value in reverse order (or not)
3. `math.prod` for the three lowest indexed value

## Day 2

### Part 1

- The formulat to get the distance from A to B is:
`(mapping[tgt_letter] - mapping[curr_letter]) % 6`
- There is an edge case where we are getting the distance to the same number.
- *Time*: O(n)
- *Space*: O(1)

### Part 2
- There is a predetermined ordering, assuming that we start at `r`
- *Time*: O(n log n) for the sorting
- *Space*: O(n), or O(1) if we do in-place sorting