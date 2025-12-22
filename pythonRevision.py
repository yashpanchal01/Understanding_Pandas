# # Standard loop
# for i in range(0, 10): # 0, 2, 4, 6, 8
#     print(i)

# Loop with index
# fruits = ["apple", "banana"]
# for index, value in enumerate(fruits):
#     print(f"{index}: {value}")

# from collections import defaultdict

# # Counting occurrences
# word_list = ['apple', 'banana', 'apple', 'apple', 'banana']
# count_dict = defaultdict(int)

# for word in word_list:
#     count_dict[word] += 1

# print(count_dict)
# # Output: defaultdict(<class 'int'>, {'apple': 3, 'banana': 2})















# 1. Grouping Anagrams
# Goal: Group words that are anagrams (contain the same characters) together.

# Input: words = ["eat", "tea", "tan", "ate", "nat", "bat"]

# Expected Output: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']] (Order inside lists doesn't matter)

# Hint: Use defaultdict(list). For the key, try sorting the letters of the word (e.g., both "eat" and "tea" become the key "aet").

grades = {'Alice': 'A', 'Bob': 'B', 'Charlie': 'A', 'David': 'C', 'Eve': 'B'}
# print(grades[])

from collections import defaultdict

dicti = defaultdict(list)

# for grade in grades:
    
#     signature = grades[grade]
#     dicti[signature].append(grade)
# result = list(dicti.values)
# print(result)


print(dicti)
