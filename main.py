from stats import character_counting, gets_book_text, count_words, sort_characters
import sys


def main():
    if len(sys.argv)<2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book=sys.argv[1]
        gets_book_text(book)

        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {book}...")
        print("----------- Word Count ----------")
        count_words(book)
        print("--------- Character Count -------")
        sort_characters(character_counting(book))
        print("============= END ===============")
if __name__ == "__main__":
    main()