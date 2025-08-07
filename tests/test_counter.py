"""
Tests for the word counting functionality.
"""

import unittest
from count_words.counter import count_words, count_words_advanced


class TestWordCounter(unittest.TestCase):
    """Test cases for word counting functions."""
    
    def test_simple_text(self):
        """Test counting words in simple text."""
        self.assertEqual(count_words("This is my example."), 4)
        self.assertEqual(count_words("Hello world"), 2)
        self.assertEqual(count_words("One"), 1)
    
    def test_empty_text(self):
        """Test counting words in empty or None text."""
        self.assertEqual(count_words(""), 0)
        self.assertEqual(count_words(None), 0)
        self.assertEqual(count_words("   "), 0)
    
    def test_multiple_spaces(self):
        """Test counting words with multiple spaces."""
        self.assertEqual(count_words("Hello    world"), 2)
        self.assertEqual(count_words("  This  is   a   test  "), 4)
    
    def test_newlines_and_tabs(self):
        """Test counting words with newlines and tabs."""
        self.assertEqual(count_words("Hello\nworld"), 2)
        self.assertEqual(count_words("Hello\tworld"), 2)
        self.assertEqual(count_words("Line1\nLine2\nLine3"), 3)
    
    def test_punctuation(self):
        """Test counting words with punctuation."""
        self.assertEqual(count_words("Hello, world!"), 2)
        self.assertEqual(count_words("It's a beautiful day."), 4)
    
    def test_advanced_counter(self):
        """Test the advanced word counter with regex."""
        self.assertEqual(count_words_advanced("This is my example."), 4)
        self.assertEqual(count_words_advanced("Hello, world!"), 2)
        # Note: "It's" is counted as two words ("It" and "s") by the regex approach
        self.assertEqual(count_words_advanced("It's a beautiful day."), 5)
        self.assertEqual(count_words_advanced(""), 0)


if __name__ == "__main__":
    unittest.main()
