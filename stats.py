def get_num_words(book: str) -> int:
    words = book.split()
    return len(words)


def get_num_characters(book: str) -> int:
    char_count = {}
    for char in book:
        lowercase_char = char.lower()
        if(lowercase_char in char_count):
            char_count[lowercase_char] += 1
        else:
            char_count[lowercase_char] = 1

    return char_count


def sort_dict_by_value(d: dict) -> dict:
    list_of_dict = []
    for key, value in d.items():
        list_of_dict.append({"char": key, "count": value})
    
    list_of_dict.sort(reverse=True, key=get_num)
    return list_of_dict
        
def get_num(d: dict):
    return d["count"]

    
    