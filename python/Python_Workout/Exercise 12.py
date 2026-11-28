from collections import Counter
words = ['Banana', 'Apple', 'This', 'That','Ana','Mississippi','abracadabra','tttttttthe']

def count_word(word):
    return Counter(word).most_common(1)[0][1]

def most_repeating_word(words):
    return max(words, key = count_word)

print(most_repeating_word(words))
#Okay now we have to filter for vowels
def filter_vowels(word):
    filtered_word = []
    for c in word:
        if c.lower() in 'aeiou':
            filtered_word.append(c)
        else:
            pass
    return filtered_word

def count_vowel(word):
    return Counter(filter_vowels(word)).most_common(1)[0][1]

def most_repeating_vowel(words):
    return max(words, key = count_vowel)

print(most_repeating_vowel(words))
