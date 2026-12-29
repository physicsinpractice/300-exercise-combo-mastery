# 88. Count Words in a Sentence

sentence = input("Enter a sentence: ")
# Split the sentence into words using whitespace as the delimiter
words = sentence.split()
# Count the number of words in the list
word_count = len(words)
print(f"The number of words in the sentence is: {word_count}")