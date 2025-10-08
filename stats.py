def word_count(text):
    """
    Calculates the number of words in a given string.
    
    Args:
        text (str): The string content to analyze.
        
    Returns:
        int: The total count of words.
    """
    words = text.split() 
    return len(words)

def characters_use_frequency(text):
    """
    Counts the frequency of only alphabetic characters (a-z) in a string, 
    normalizing all letters to lowercase. Symbols and spaces are ignored.

    Args:
        text (str): The string content to analyze.
        
    Returns:
        dict: A dictionary mapping each unique lowercase letter (str) to its count (int).
    """
    char_counts = {}
    
    for char in text:
        # Filter: Only count alphabetic characters
        if char.isalpha():
            # Normalize: Convert to lowercase
            normalized_char = char.lower()
            
            # Count the normalized character
            if normalized_char in char_counts:
                char_counts[normalized_char] += 1
            else:
                char_counts[normalized_char] = 1
            
    return char_counts
