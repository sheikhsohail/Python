"""Topic 27: collections and itertools"""

from collections import Counter, defaultdict, deque
from itertools import chain, combinations, permutations

# Counter counts items
print(Counter("banana").most_common(2))

# defaultdict creates missing values automatically
groups = defaultdict(list)
for word in ["apple", "avocado", "banana"]:
    groups[word[0]].append(word)
print(dict(groups))

# deque is fast at both ends, useful for queues
queue = deque(["first", "second"])
queue.append("third")
print(queue.popleft(), list(queue))

print(list(chain([1, 2], [3, 4])))
print(list(combinations("ABC", 2)))     # order does not matter
print(list(permutations("AB", 2)))      # order matters

# PRACTICE
# 1. Find the most common word in a sentence.
# 2. List all pairs from four team names.
