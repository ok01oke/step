dictionary = []
with open("/Users/okemotoaika/Desktop/Step/Week1/words.txt") as f:
    for word in f:
        #\nを削除
        original_word = word.replace("\n","") 
        dictionary.append(original_word)


#from score_checker.py
SCORES = [1, 3, 2, 2, 1, 3, 3, 1, 1, 4, 4, 2, 2, 1, 1, 3, 4, 1, 1, 1, 2, 3, 3, 4, 3, 4]

def create_dictionary(dictionary):
    new_dictionary = []
    for word in dictionary:
        array = [0] * 26
        score = 0
        for c in word:
            array[ord(c) - ord("a")] += 1
            score += SCORES[ord(c) - ord("a")]
        new_dictionary.append([word, array, score])
    return new_dictionary

new_dictionary = create_dictionary(dictionary)

def count_solution(random_word):
    array = [0] * 26
    for c in random_word:
        array[ord(c) - ord("a")] += 1
    random_word_array = array
    max_score = 0
    max_score_word = ""
    for i in range(len(new_dictionary)):
        word = new_dictionary[i][1]
        append_TF = True
        for j in range(26):
            if word[j] > random_word_array[j]:
                append_TF = False
                break
        if append_TF:
            if new_dictionary[i][2] > max_score:
                max_score_word = new_dictionary[i][0]
                max_score = new_dictionary[i][2]
                
    return max_score_word

small = []
large = []

with open("./small.txt") as f:
    for word in f:
        #\nを削除
        original_word = word.replace("\n","") 
        small.append(original_word)

with open("./large.txt") as f:
    for word in f:
        #\nを削除
        original_word = word.replace("\n","") 

        large.append(original_word)

def answer(words_array):
    answer_array = []
    for word in words_array:
        answer_array.append(count_solution(word))
    return answer_array

answer_small = answer(small)
with open("small_answer_hw2.txt", mode='w') as f:
  for ele in answer_small:
    f.write(ele+'\n')

answer_large = answer(large)
with open("large_answer_hw2.txt", mode='w') as f:
  for ele in answer_large:
    f.write(ele+'\n')
