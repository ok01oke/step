dictionary = []
with open("/Users/okemotoaika/Desktop/Step/Week1/words.txt") as f:
    for word in f:
        #\nを削除
        original_word = word.replace("\n","") 
        dictionary.append(original_word)


def count_solution(random_word, dictionary):
    new_dictionary = []
    for word in dictionary:
        array = [0] * 26
        for c in word:
            array[ord(c) - ord("a")] += 1
        new_dictionary.append([word, array])
    array = [0] * 26
    for c in random_word:
        array[ord(c) - ord("a")] += 1
    random_word_array = array
    anagram = []
    for i in range(len(new_dictionary)):
        word = new_dictionary[i][1]
        append_TF = True
        for j in range(26):
            if word[j] < random_word_array[j]:
                append_TF = False
                break
        if append_TF:
            anagram.append(new_dictionary[i][0])
    return anagram

#from score_checker.py
SCORES = [1, 3, 2, 2, 1, 3, 3, 1, 1, 4, 4, 2, 2, 1, 1, 3, 4, 1, 1, 1, 2, 3, 3, 4, 3, 4]

def max_score_word(anagram):


