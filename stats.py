def get_num_words(file_contents):
    num_words = len(file_contents.split())
    return num_words

def get_character_count(file_contents):
    char_count = {}
    lower_case = file_contents.lower()
    char_list = [char for char in lower_case]
    for char in char_list:
        if char not in char_count:
            char_count[char] = 1
        else:
            num_counter = char_count[char]
            num_counter += 1
            char_count[char] = num_counter

    return char_count

def sort_by(list_of_dict):
    return list_of_dict["num"]

def get_sorted_list(char_count_dict):
    name_char_num_count = []
    for key in char_count_dict:
        name_char_num_count.append({"name": key, "num": char_count_dict[key]})
    name_char_num_count.sort(reverse=True, key=sort_by)
    return name_char_num_count
