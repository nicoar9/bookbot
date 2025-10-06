from stats import get_num_words, get_num_characters, sort_dict_by_value
import sys

def main():
    if(len(sys.argv) != 2):
       print("Usage: python3 main.py <path_to_book>")
       sys.exit(1)
    else:
        book_path = sys.argv[1]
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {book_path}...")
        with open(book_path) as file:
            book_text = file.read()
            num_words = get_num_words(book_text)
            print("----------- Word Count ----------")
            print(f"Found {num_words} total words")
            char_count = get_num_characters(book_text)
            # print(char_count)
            sorted_char_count = sort_dict_by_value(char_count)
            print("--------- Character Count -------")
            for dic in sorted_char_count:
                if(dic['char'].isalpha()):
                    print(f"{dic['char']}: {dic['count']}")
            print("============= END ===============")
            
        

main()