from functools import reduce

sentence = 'Data Science is fun and Data Science is powerful if data is understood well.'

#1
words_list = sentence.split() if not sentence.endswith('.') else sentence.strip('.').split()
print(words_list)

#2
lower_words = list(map(lambda x: x.lower(), words_list))
print(lower_words)

#3
words_count = reduce(
    lambda acc, word: {**acc, word: acc.get(word, 0) + 1},
    lower_words, #words_list
    {}
)
print(words_count)

#4
most_frequent_word = max(words_count, key = words_count.get)
print(most_frequent_word)

#5
result = list(filter(lambda x: len(x) > 3, lower_words))
print(result)