from stats import (
    get_num_words,
    character_count,
    chars_dict_to_sorted_list,
)
import sys

def get_book_text(filepath):
    with open(filepath) as book:
        return book.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    count = get_num_words(book_text)
    letters = character_count(book_text)
    chars_sorted_list = chars_dict_to_sorted_list(letters)
    print_report(book_path, count, chars_sorted_list)

def print_report(book_path, num_words, chars_sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in chars_sorted_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")

main()