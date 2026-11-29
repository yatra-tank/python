# words = ["apple", "kiwi", "banana", "fig"]
# result = sorted(
#     words,
#     key=lambda word: len(word),
# )
# print(result)

# words = ["apple", "kiwi", "banana", "fig"]
# result = sorted(words, key=lambda word: len(word))
# print(result)

# words = ["apple", "kiwi", "banana", "fig"]
# result = sorted(
#     words,
#     key=lambda word: len(word),
#     reverse=True)
# print(result)

# word = "python"
# result = map(lambda ch: ch.upper(), word)
# print("".join(result))

word = "education"
result = filter(lambda ch: ch in "aeiou", word)
print("".join(result))