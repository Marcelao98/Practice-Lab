COUNTRIES = [
    {'name': 'Canada', 'size': 9984670, 'population': 38250000},
    {'name': 'Italy', 'size': 301340, 'population': 59110000},
    {'name': 'United Kingdom', 'size': 242495, 'population': 67220000},
    {'name': 'France', 'size': 551695, 'population': 67390000},
    {'name': 'Germany', 'size': 357022, 'population': 83200000},
    {'name': 'Japan', 'size': 377975, 'population': 125700000},
    {'name': 'United States', 'size': 9833517, 'population': 331900000}
    ]

def alphabetize_names(list_of_dicts):
    return  sorted(list_of_dicts, key=lambda country: country['name'])

#print(alphabetize_names(COUNTRIES))

def sort_modulus(list_of_numbers):
    return sorted(list_of_numbers,key= lambda number: abs(number))


numbers = [8,1,15,2,3]
#print(sort_modulus(numbers))


def count_vowels(string):
    vowel =0
    for c in string:
        if c.lower() in 'aeiou':
            vowel+=1
        else:
            pass
    return vowel    

words = ['cat','banana,','end','there']

def sort_vowels(list_of_words):
    return sorted(list_of_words, key = lambda word: count_vowels(word))

#print(sort_vowels(words))


number = [[1,2,4,5,6,7,8],
          [1,8,15],
          [99,1],
          [11,15,14]]

def sorted_sum(list_of_lists):
    return sorted(list_of_lists, key = lambda list: sum(list))

print(sorted_sum(number))