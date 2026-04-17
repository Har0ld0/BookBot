import sys

from stats import get_words_count_in_text, sort_characters_by_greatest


def get_boot_text(file_path):
    file_content = None
    with open(file_path) as f:
        file_content = f.read()

    return file_content


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book = sys.argv[1]
    text = get_boot_text(book)
    words_count = get_words_count_in_text(text)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book}")
    print("----------- Word Count ----------")
    print(f"Found {words_count} total words")
    print("--------- Character Count -------")
    sort_characters_by_greatest(text)
    print("============= END ===============")

    # print(get_character_occurence(text))


main()
