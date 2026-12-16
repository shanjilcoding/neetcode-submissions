from typing import Dict # this adds type hinting for Dict

def count_characters(word: str) -> Dict[str, int]:
    new_dict = {}
    for i in range(len(word)):
        count = 0
        if i == " ":
            continue
        for j in range(len(word)):
            if word[i] == word[j]:
                count += 1
        new_dict[word[i]] = count

    return new_dict
    

        




# don't modify below this line
print(count_characters("hello"))
print(count_characters("world"))
print(count_characters("hello world"))
print(count_characters("this is a longer sentence"))
