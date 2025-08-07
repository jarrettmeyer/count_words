"""
Command-line interface for the count-words tool.
"""

import argparse
from .counter import count_words


def main():
    """
    Main entry point for the CLI application.
    """
    parser = argparse.ArgumentParser(
        description="Count the number of words in a block of text",
        prog="count-words"
    )
    
    parser.add_argument(
        "text",
        help="The text to count words in"
    )
    
    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s 0.1.0"
    )
    
    # Parse arguments
    args = parser.parse_args()
    
    # Count words and output the result
    word_count = count_words(args.text)
    print(word_count)


if __name__ == "__main__":
    main()
