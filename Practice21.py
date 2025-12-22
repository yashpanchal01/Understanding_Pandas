"""code = [0] * 26
print (code)"""

from collections import defaultdict

# Creates an integer (0) automatically if key is missing
count_map = defaultdict(str)

count_map[1] += 1

print(count_map)