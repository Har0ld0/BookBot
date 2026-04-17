def get_words_count_in_text(text_to_count):
    words = text_to_count.split()
    return len(words)


def lowering_text(text):
    return text.lower()


def get_character_occurence(text):
    lower_text = lowering_text(text)
    characters = {}
    for char in lower_text:
        if char in characters:
            characters[char] += 1
        else:
            characters[char] = 1

    return characters


def sort_num(nums):
    return nums["num"]


def sort_characters_by_greatest(text):
    characters_in_text = get_character_occurence(text)
    new_dic = []
    for key, value in characters_in_text.items():
        new_dic.append({"char": key, "num": value})

    new_dic.sort(reverse=True, key=sort_num)

    for item in new_dic:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")
