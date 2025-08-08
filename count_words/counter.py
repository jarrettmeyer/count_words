"""
Word counting functionality.
"""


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
