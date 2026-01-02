from stats import get_num_words, get_character_count, get_sorted_list
import sys

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) == 1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    contents = get_book_text(sys.argv[1])
    num_words = get_num_words(contents)
    sorted_list = get_sorted_list(get_character_count(contents))
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")       
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in sorted_list:
        if item["name"].isalpha():
            print(f"{item["name"]}: {item["num"]}")
    print("============= END ===============")
    
main()