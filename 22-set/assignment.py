# # Create a set from the given numbers and print it. Duplicate values should appear only once.
# nums = [4, 2, 4, 7]
# s = set(nums)
# print(s)

# # Given a set and a value, print True if the value is in the set; otherwise print False.
# s = {1, 3, 5, 7}
# val = 5
# print(val in s)

# # Given a set and a value, add the value to the set and print the resulting set.
# s = {2, 4, 6}
# val = 8
# s.add(val)
# print(s)

# # Given a set and a value, remove the value if it is present. Print the resulting set. The value is guaranteed to be present.
# s = {10, 20, 30, 40}
# val = 20
# s.remove(val)
# print(s)

# # Given a set, print the number of unique values in it.
# colors = ["red", "blue", "red", "green", "blue"]
# s = set(colors)
# print(len(s))

# # Given two sets, print their union: all values that appear in either set.
# s1 = {1, 2, 3}
# s2 = {3, 4, 5}
# print(s1 | s2)

# # Given two sets, print their intersection: values that appear in both sets.
# s1 = {2, 4, 6, 8}
# s2 = {1, 2, 3, 4}
# print(s1 & s2)

# # Given two sets, print the difference of the first set minus the second set.
# s1 = {1, 2, 3, 4}
# s2 = {3, 4, 5}
# print(s1 - s2)

# # Given two sets, print their symmetric difference: values that appear in exactly one of the sets.
# s1 = {1, 2, 3, 4}
# s2 = {3, 4, 5, 6}
# print(s1 ^ s2)

# # Given a set and a list of values to remove, discard each value if present. Print the remaining set. Missing values must not cause an error.
# s = {5, 10, 15, 20}
# to_remove = [10, 25]
# for val in to_remove:
#     s.discard(val)
# print(s)

# # Given two sets of student IDs, print the number of IDs that are in both sets.
# ids1 = {101, 102, 103, 104, 105}
# ids2 = {103, 104, 105, 106}
# print(len(ids1 & ids2))

# # Given two sets, print the values that are in the first set but not the second, followed by the values in the second set but not the first. Print each set on its own line.
# s1 = {1, 2, 3, 4}
# s2 = {3, 4, 5, 6}
# print(s1 - s2)
# print(s2 - s1)

# # Given two groups of participants, print the number of unique participants who appear in either group.
# group1 = {"Asha", "Ben", "Dev"}
# group2 = {"Ben", "Cara", "Dev", "Eli"}
# print(len(group1 | group2))

# # Given a set of required skills and a set of a candidate's skills, print the missing required skills. Print an empty set if none are missing.
# required = {"Python", "SQL", "Git"}
# candidate = {"Python", "Git", "HTML"}
# print(required - candidate)

# # Given three sets, print the values that appear in exactly two of the sets. Each input set contains unique values.
# s1 = {1, 2, 3, 4}
# s2 = {2, 3, 5}
# s3 = {3, 4, 6}
# in_two = ((s1 & s2) | (s2 & s3) | (s1 & s3)) - (s1 & s2 & s3)
# print(in_two)
