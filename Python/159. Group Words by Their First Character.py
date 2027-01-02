# 159. Group Words by Their First Character

words = ["apple", "ant", "banana", "ball", "cat", "car"]

grouped_words = {}

for word in words:
    first_char = word[0]

    if first_char in grouped_words:
        grouped_words[first_char].append(word)
    else:
        grouped_words[first_char] = [word]

print(grouped_words)