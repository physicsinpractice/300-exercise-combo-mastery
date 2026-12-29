# 99. Find the Longest Word in a Sentence

sentence = input("Enter a sentence: ")
# Split the sentence into words using whitespace as the delimiter
words = sentence.split()
# Find the longest word in the list of words
longest_word = max(words, key=len)
print(f"The longest word in the sentence is: '{longest_word}'")
