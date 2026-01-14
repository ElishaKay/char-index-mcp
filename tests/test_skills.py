"""
Test Skills implementation correctness.

This test suite directly tests the Skills implementation to ensure
all operations produce correct results according to their specifications.

These are unit tests for the single source of truth: char_ops.py
"""

import sys
import os
from pathlib import Path
import pytest

# Add Skills script to path
skills_path = Path(__file__).parent.parent / '.claude' / 'skills' / 'char-index-skill' / 'scripts'
sys.path.insert(0, str(skills_path))

# Import Skills implementation directly
from char_ops import (
    find_nth_char,
    find_all_char_indices,
    find_nth_substring,
    find_all_substring_indices,
    split_at_indices,
    insert_at_index,
    delete_range,
    replace_range,
    extract_between_markers,
    count_chars,
    extract_substrings,
)


class TestFindingOperations:
    """Test finding & locating operations."""

    def test_find_nth_char(self):
        """Test find_nth_char correctness."""
        assert find_nth_char("hello world", "l", 1) == 2
        assert find_nth_char("hello world", "l", 2) == 3
        assert find_nth_char("hello world", "l", 3) == 9
        assert find_nth_char("hello world", "o", 1) == 4
        assert find_nth_char("hello world", "o", 2) == 7
        assert find_nth_char("hello world", "x", 1) == -1  # Not found

    def test_find_nth_char_edge_cases(self):
        """Test find_nth_char edge cases."""
        # Empty string
        assert find_nth_char("", "a", 1) == -1

        # First character
        assert find_nth_char("hello", "h", 1) == 0

        # Last character
        assert find_nth_char("hello", "o", 1) == 4

        # Invalid n
        with pytest.raises(ValueError):
            find_nth_char("hello", "l", 0)

        # Multi-char input
        with pytest.raises(ValueError):
            find_nth_char("hello", "ll", 1)

    def test_find_all_char_indices(self):
        """Test find_all_char_indices correctness."""
        assert find_all_char_indices("hello world", "l") == [2, 3, 9]
        assert find_all_char_indices("hello world", "o") == [4, 7]
        assert find_all_char_indices("hello world", "x") == []  # Not found

    def test_find_nth_substring(self):
        """Test find_nth_substring correctness."""
        assert find_nth_substring("hello hello world", "hello", 1) == 0
        assert find_nth_substring("hello hello world", "hello", 2) == 6
        assert find_nth_substring("hello hello world", "world", 1) == 12
        assert find_nth_substring("hello hello world", "foo", 1) == -1  # Not found

    def test_find_nth_substring_overlapping(self):
        """Test find_nth_substring with overlapping patterns."""
        # "aaa" contains overlapping "aa" at positions 0 and 1
        assert find_nth_substring("aaa", "aa", 1) == 0
        assert find_nth_substring("aaa", "aa", 2) == 1

    def test_find_all_substring_indices(self):
        """Test find_all_substring_indices correctness."""
        assert find_all_substring_indices("hello hello world", "hello") == [0, 6]
        assert find_all_substring_indices("hello hello world", "world") == [12]
        assert find_all_substring_indices("hello hello world", "foo") == []  # Not found

        # Overlapping matches
        assert find_all_substring_indices("aaa", "aa") == [0, 1]


class TestSplittingOperations:
    """Test splitting & extraction operations."""

    def test_split_at_indices(self):
        """Test split_at_indices correctness."""
        assert split_at_indices("hello world", [2, 5, 8]) == ["he", "llo", " wo", "rld"]
        assert split_at_indices("hello world", [5]) == ["hello", " world"]
        assert split_at_indices("hello world", []) == ["hello world"]

    def test_split_at_indices_edge_cases(self):
        """Test split_at_indices edge cases."""
        # Empty string
        assert split_at_indices("", []) == [""]

        # Indices at boundaries
        assert split_at_indices("hello", [0, 5]) == ["", "hello", ""]

        # Duplicate indices (should be deduplicated)
        assert split_at_indices("hello", [2, 2, 2]) == ["he", "llo"]

        # Unsorted indices (should be sorted)
        assert split_at_indices("hello", [4, 2]) == ["he", "ll", "o"]

    def test_extract_between_markers(self):
        """Test extract_between_markers correctness."""
        result = extract_between_markers("start[content]end", "[", "]", 1)
        assert result["content"] == "content"
        assert result["content_start"] == 6
        assert result["content_end"] == 13
        assert result["full_start"] == 5
        assert result["full_end"] == 14

    def test_extract_between_markers_multiple(self):
        """Test extract_between_markers with multiple occurrences."""
        text = "<thinking>first</thinking> <thinking>second</thinking>"

        result1 = extract_between_markers(text, "<thinking>", "</thinking>", 1)
        assert result1["content"] == "first"

        result2 = extract_between_markers(text, "<thinking>", "</thinking>", 2)
        assert result2["content"] == "second"

    def test_extract_between_markers_not_found(self):
        """Test extract_between_markers when markers not found."""
        result = extract_between_markers("no markers", "[", "]", 1)
        assert result["content"] is None
        assert result["content_start"] is None

    def test_extract_substrings(self):
        """Test extract_substrings correctness."""
        result = extract_substrings("hello world", [{"start": 0, "end": 5}])
        assert len(result) == 1
        assert result[0]["substring"] == "hello"
        assert result[0]["start"] == 0
        assert result[0]["end"] == 5
        assert result[0]["length"] == 5

    def test_extract_substrings_multiple(self):
        """Test extract_substrings with multiple ranges."""
        result = extract_substrings("hello world", [
            {"start": 0, "end": 5},
            {"start": 6, "end": 11}
        ])
        assert len(result) == 2
        assert result[0]["substring"] == "hello"
        assert result[1]["substring"] == "world"

    def test_extract_substrings_negative_indices(self):
        """Test extract_substrings with negative indices."""
        result = extract_substrings("hello world", [{"start": -5}])
        assert result[0]["substring"] == "world"

        result = extract_substrings("hello world", [{"start": -5, "end": -1}])
        assert result[0]["substring"] == "worl"


class TestModificationOperations:
    """Test modification operations."""

    def test_insert_at_index(self):
        """Test insert_at_index correctness."""
        assert insert_at_index("hello world", 5, ",") == "hello, world"
        assert insert_at_index("hello", 0, "PREFIX_") == "PREFIX_hello"
        assert insert_at_index("hello", 5, "_SUFFIX") == "hello_SUFFIX"

    def test_insert_at_index_negative(self):
        """Test insert_at_index with negative indices."""
        # Note: -1 gets converted to len(text) + (-1) + 1 = len(text)
        assert insert_at_index("hello", -1, "X") == "helloX"
        assert insert_at_index("hello", -6, "X") == "Xhello"

    def test_delete_range(self):
        """Test delete_range correctness."""
        assert delete_range("hello world", 5, 11) == "hello"
        assert delete_range("hello world", 0, 5) == " world"
        assert delete_range("hello world", 5, 6) == "helloworld"

    def test_delete_range_edge_cases(self):
        """Test delete_range edge cases."""
        # Delete nothing
        assert delete_range("hello", 2, 2) == "hello"

        # Delete everything
        assert delete_range("hello", 0, 5) == ""

    def test_replace_range(self):
        """Test replace_range correctness."""
        assert replace_range("hello world", 6, 11, "Python") == "hello Python"
        assert replace_range("hello world", 0, 5, "Hi") == "Hi world"
        assert replace_range("hello world", 5, 6, ", ") == "hello, world"

    def test_replace_range_different_lengths(self):
        """Test replace_range with different replacement lengths."""
        # Shorter replacement
        assert replace_range("hello world", 0, 5, "Hi") == "Hi world"

        # Longer replacement
        assert replace_range("hello world", 0, 5, "Greetings") == "Greetings world"

        # Same length
        assert replace_range("hello world", 0, 5, "HELLO") == "HELLO world"


class TestUtilityOperations:
    """Test utility operations."""

    def test_count_chars(self):
        """Test count_chars correctness."""
        result = count_chars("hello world")
        assert result["total"] == 11
        assert result["without_spaces"] == 10
        assert result["letters"] == 10
        assert result["digits"] == 0
        assert result["spaces"] == 1
        assert result["special"] == 0

    def test_count_chars_mixed(self):
        """Test count_chars with mixed content."""
        result = count_chars("hello world 123")
        assert result["total"] == 15
        assert result["letters"] == 10
        assert result["digits"] == 3
        assert result["spaces"] == 2

    def test_count_chars_special(self):
        """Test count_chars with special characters."""
        result = count_chars("Hello World!")
        assert result["total"] == 12
        assert result["letters"] == 10
        assert result["special"] == 1  # !

    def test_count_chars_empty(self):
        """Test count_chars with empty string."""
        result = count_chars("")
        assert result["total"] == 0
        assert result["letters"] == 0
        assert result["digits"] == 0


class TestUnicodeSupport:
    """Test Unicode support across all operations."""

    def test_unicode_finding(self):
        """Test finding operations with Unicode."""
        text = "Hello 世界"
        assert find_nth_char(text, "世", 1) == 6
        assert find_all_char_indices(text, "世") == [6]

    def test_unicode_extraction(self):
        """Test extraction operations with Unicode."""
        text = "Hello 世界"
        result = extract_substrings(text, [{"start": 6, "end": 8}])
        assert result[0]["substring"] == "世界"

    def test_unicode_counting(self):
        """Test counting with Unicode."""
        text = "Hello 世界 🌍"
        result = count_chars(text)
        # Note: "Hello 世界 🌍" = H,e,l,l,o, ,世,界, ,🌍 = 10 chars
        assert result["total"] == 10
        # "Hello" + "世界" = 5 + 2 = 7 letters (isalpha counts CJK)
        assert result["letters"] == 7

    def test_emoji_support(self):
        """Test emoji support."""
        text = "Hello 🌍"
        assert find_nth_char(text, "🌍", 1) == 6
        result = count_chars(text)
        assert result["total"] == 7


class TestErrorHandling:
    """Test error handling."""

    def test_invalid_char_length(self):
        """Test error when char is not single character."""
        with pytest.raises(ValueError, match="single character"):
            find_nth_char("hello", "ll", 1)

        with pytest.raises(ValueError, match="single character"):
            find_all_char_indices("hello", "ll")

    def test_empty_substring(self):
        """Test error when substring is empty."""
        with pytest.raises(ValueError, match="cannot be empty"):
            find_nth_substring("hello", "", 1)

        with pytest.raises(ValueError, match="cannot be empty"):
            find_all_substring_indices("hello", "")

    def test_invalid_n(self):
        """Test error when n < 1."""
        with pytest.raises(ValueError, match="must be >= 1"):
            find_nth_char("hello", "l", 0)

        with pytest.raises(ValueError, match="must be >= 1"):
            find_nth_substring("hello", "ll", 0)

    def test_empty_markers(self):
        """Test error when markers are empty."""
        with pytest.raises(ValueError, match="cannot be empty"):
            extract_between_markers("test", "", "]", 1)

        with pytest.raises(ValueError, match="cannot be empty"):
            extract_between_markers("test", "[", "", 1)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
