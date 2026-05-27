from stats import get_num_words,get_chars_dict,sort_dictionaries
import sys

def get_book_text(filepath):
    with open(filepath) as file:
        file_contents = file.read()
    return file_contents

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    filepath = sys.argv[1]
    text = get_book_text(filepath)

#     text = get_book_text("books/frankenstein.txt")
    num_words = get_num_words(text)
#     print(f'Found {num_words} total words')
    result = get_chars_dict(text)
    sorted_dictionaries = sort_dictionaries(result)

#     for key,value in result.items():
#         print(f"'{key}': {value}")

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for d in sorted_dictionaries:
        if d["char"].isalpha():
            print(f'{d["char"]}: {d["num"]}')
    print("============= END ===============")

main()

