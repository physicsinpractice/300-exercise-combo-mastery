# 100. Find the Shortest Word in a Sentence

sentence = input("Enter a sentence: ")
# Split the sentence into words using whitespace as the delimiter
words = sentence.split()
# Find the shortest word in the list of words
shortest_word = min(words, key=len)
print(f"The shortest word in the sentence is: '{shortest_word}'")