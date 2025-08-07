"""
Word counting functionality.
"""

import re


def count_words(text):
    """
    Count the number of words in the given text.
    
    Args:
        text (str): The text to count words in
        
    Returns:
        int: The number of words found
    """
    if not text or not isinstance(text, str):
        return 0
    
    # Split on whitespace and filter out empty strings
    # This handles multiple spaces, tabs, newlines, etc.
    words = text.split()
    
    # Filter out empty strings that might result from multiple whitespace
    words = [word for word in words if word.strip()]
    
    return len(words)


def count_words_advanced(text):
    """
    Count words using a more sophisticated approach with regex.
    This version handles punctuation better.
    
    Args:
        text (str): The text to count words in
        
    Returns:
        int: The number of words found
    """
    if not text or not isinstance(text, str):
        return 0
    
    # Use regex to find word boundaries
    # \b matches word boundaries, \w+ matches one or more word characters
    words = re.findall(r'\b\w+\b', text)
    
    return len(words)
