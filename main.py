import sys
from stats import *

def get_book_text(book_path):
    print(f"Analyzing book found at {book_path}")
    with open(book_path) as f:
        read = f.read()
        count_word(read)
        pretty_print(count_letters(read))

def main():
    if len(sys.argv) != 2:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1)

    print("====================BOOKBOT======================")
    get_book_text(sys.argv[1])

main()
