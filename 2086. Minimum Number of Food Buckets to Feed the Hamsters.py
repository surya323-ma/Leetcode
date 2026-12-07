You are given a 0-indexed string hamsters where hamsters[i] is either:

'H' indicating that there is a hamster at index i, or
'.' indicating that index i is empty.
You will add some number of food buckets at the empty indices in order to feed the hamsters. A hamster can be fed if there is at least one food bucket to its left or to its right. More formally, a hamster at index i can be fed if you place a food bucket at index i - 1 and/or at index i + 1.

Return the minimum number of food buckets you should place at empty indices to feed all the hamsters or -1 if it is impossible to feed all of them.
'''
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        placed = set()

        for i in range(n):
            if hamsters[i] != 'H':
                continue

            # Already served by a bucket on the left
            if i - 1 in placed:
                continue

            # Prefer placing bucket on right
            if i + 1 < n and hamsters[i + 1] == '.':
                placed.add(i + 1)
                buckets += 1

            # Otherwise place on left
            elif i - 1 >= 0 and hamsters[i - 1] == '.':
                placed.add(i - 1)
                buckets += 1

            # No place for bucket
            else:
                return -1

        return buckets
