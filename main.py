from stats import word_count
from stats import characters_use_frequency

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
    book_path = 'books/frankenstein.txt'
    
    # Get the text content
    book_text = get_book_text(book_path)
    
    # 1. Print the word count
    print(f"Found {word_count(book_text)} total words")
    
    # 2. Get and print the character frequency dictionary (alphabetic only, lowercase)
    char_counts = characters_use_frequency(book_text)
    print(char_counts)

if __name__ == "__main__":
    main()
