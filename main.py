from stats import word_count
from stats import characters_use_frequency
import sys 
import os
def get_book_text(book_path):
    """
    Reads the content of the file at book_path and returns it as a string.
    """
    with open(book_path,'r') as f:
        text = f.read()
    return text


def main():
    """
    Reads the book file, calculates the word count and character frequency, 
    and prints the results.
    """
    # 1. Check for command-line argument (sys.argv[0] is the script name)
    if len(sys.argv) != 2:
        # If the number of arguments is not 2 (script name + one path argument)
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1) # Exit with status code 1
    book_path = sys.argv[1]   
    # Get the text content
    book_text = get_book_text(book_path)
    if book_text is None:
        return
    #start printing report 
    print("============ BOOKBOT ============")
    print(f"Analyzing book at {book_path}")
        # 1. Get and print the total word count
    print("----------- Word Count ----------")
    print(f"Found {word_count(book_text)} total words")
    # Printing character frequency report
    print("--------- Character Count -------") 
    char_counts = characters_use_frequency(book_text)  
   # Sort characters by count in descending order
    sorted_char_counts = sorted(char_counts.items(),
    key=lambda item: item[1], reverse=True)
    for char, count in sorted_char_counts:
        print(f"{char}: {count}")
   #print end of report
    print("============= END ===============")
if __name__ == "__main__":
    main()
