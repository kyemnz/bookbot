def get_num_words(book_text):
    words = book_text.split()
    return len(words)

def character_count(book_text):
    lower = book_text.lower()
    characters = {}
    for text in lower:
        if text not in characters:
            characters[text] = 1
        else:
            characters[text] += 1
    return characters

def sort_on(d):
    return d["num"]

def chars_dict_to_sorted_list(num_chars_dict):
    sorted_list = []
    for char in num_chars_dict:
        sorted_list.append({"char": char, "num": num_chars_dict[char]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list
            