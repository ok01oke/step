#words.txtに入っている文字を読みこむ(Read text from words.txt)
dictionary = []
with open("/Users/okemotoaika/Desktop/Step/Week1/words.txt") as f:
    for word in f:
        #\nを削除
        original_word = word.replace("\n","") 
        sorted_word = "".join(sorted(original_word))
        dictionary.append([sorted_word, original_word])

#同じanagramが大量にある時については後で考える

def binary_solution(random_word, dictionary):
    sorted_random_word = "".join(sorted(random_word))
    new_dictionary = sorted(dictionary)
    n = len(new_dictionary)
    first_idx = 0
    last_idx = n-1
    anagram = []
    #二分探索
    while True:
        print(first_idx, last_idx)
        middle_idx = (first_idx + last_idx ) // 2
        if sorted_random_word < new_dictionary[middle_idx][0]:
            last_idx = middle_idx -1
        elif sorted_random_word > new_dictionary[middle_idx][0]:
            first_idx = middle_idx + 1
        else:
            anagram.append(new_dictionary[middle_idx][1])
            m = middle_idx - 1
            while new_dictionary[m][0] == sorted_random_word:
                    anagram.append(new_dictionary[m][1])
                    m = m-1
            m = middle_idx + 1    
            while new_dictionary[m][0] == sorted_random_word:
                    anagram.append(new_dictionary[m][1])
                    m = m + 1

            break
        if first_idx > last_idx:
            break
    return anagram
print(binary_solution("aa", dictionary))

#test cases
#aaa (the first strings after sorting)
#tea (several anagrams)
