from stats import get_num_words, get_num_chars, sort_chars
import sys

def get_book_text(path_to_file):
    file_contents = None
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1) 
    file_contents = get_book_text(sys.argv[1])
    num_words = get_num_words(file_contents)
    num_chars = get_num_chars(file_contents)
    sorted_chars = sort_chars(num_chars)
    
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for letter in sorted_chars:
        ch = letter["char"]
        if ch.isalpha():
            print(f"{ch}: {letter["num"]}")
    
if __name__=="__main__":
    main()