"""
Test MCP wrapper correctness.

This test suite verifies that MCP server wrappers correctly delegate to
the Skills implementation. Since the MCP server now imports and wraps
the Skills functions, these tests ensure:

1. Wrappers correctly call the underlying Skills functions
2. Parameters are passed through without modification
3. Return values are not altered

This is critical because any bugs in the wrapper layer would break the
MCP server even though the Skills implementation is correct.
"""

import sys
import os
import pytest

# Add skills script to path
skills_path = os.path.join(os.path.dirname(__file__), '..', '.claude', 'skills', 'char-index-skill', 'scripts')
sys.path.insert(0, skills_path)

# Import MCP server functions
from char_index_mcp.server import (
    find_nth_char as mcp_find_nth_char,
    find_all_char_indices as mcp_find_all_char_indices,
    find_nth_substring as mcp_find_nth_substring,
    find_all_substring_indices as mcp_find_all_substring_indices,
    split_at_indices as mcp_split_at_indices,
    insert_at_index as mcp_insert_at_index,
    delete_range as mcp_delete_range,
    replace_range as mcp_replace_range,
    extract_between_markers as mcp_extract_between_markers,
    count_chars as mcp_count_chars,
    extract_substrings as mcp_extract_substrings,
)

# Import Skills script functions
from char_ops import (
    find_nth_char as skill_find_nth_char,
    find_all_char_indices as skill_find_all_char_indices,
    find_nth_substring as skill_find_nth_substring,
    find_all_substring_indices as skill_find_all_substring_indices,
    split_at_indices as skill_split_at_indices,
    insert_at_index as skill_insert_at_index,
    delete_range as skill_delete_range,
    replace_range as skill_replace_range,
    extract_between_markers as skill_extract_between_markers,
    count_chars as skill_count_chars,
    extract_substrings as skill_extract_substrings,
)


class TestFindingWrappers:
    """Test MCP wrappers for finding & locating operations."""

    def test_find_nth_char_wrapper(self):
        """Verify MCP wrapper correctly delegates find_nth_char to Skills implementation."""
        test_cases = [
            ("hello world", "l", 1),
            ("hello world", "l", 2),
            ("hello world", "l", 3),
            ("hello world", "o", 1),
            ("hello world", "o", 2),
            ("hello world", "x", 1),  # Not found
            ("", "a", 1),  # Empty string
        ]

        for text, char, n in test_cases:
            mcp_result = mcp_find_nth_char(text, char, n)
            skill_result = skill_find_nth_char(text, char, n)
            assert mcp_result == skill_result, \
                f"MCP wrapper mismatch for find_nth_char({text!r}, {char!r}, {n}): MCP={mcp_result}, Skill={skill_result}"

    def test_find_all_char_indices_wrapper(self):
        """Verify find_all_char_indices returns identical results."""
        test_cases = [
            ("hello world", "l"),
            ("hello world", "o"),
            ("hello world", "x"),  # Not found
            ("", "a"),  # Empty string
            ("aaaa", "a"),  # All same
        ]

        for text, char in test_cases:
            mcp_result = mcp_find_all_char_indices(text, char)
            skill_result = skill_find_all_char_indices(text, char)
            assert mcp_result == skill_result, \
                f"MCP wrapper mismatch for find_all_char_indices({text!r}, {char!r}): MCP={mcp_result}, Skill={skill_result}"

    def test_find_nth_substring_wrapper(self):
        """Verify find_nth_substring returns identical results."""
        test_cases = [
            ("hello hello world", "hello", 1),
            ("hello hello world", "hello", 2),
            ("hello hello world", "world", 1),
            ("hello hello world", "foo", 1),  # Not found
            ("", "test", 1),  # Empty string
        ]

        for text, substring, n in test_cases:
            mcp_result = mcp_find_nth_substring(text, substring, n)
            skill_result = skill_find_nth_substring(text, substring, n)
            assert mcp_result == skill_result, \
                f"MCP wrapper mismatch for find_nth_substring({text!r}, {substring!r}, {n}): MCP={mcp_result}, Skill={skill_result}"

    def test_find_all_substring_indices_wrapper(self):
        """Verify find_all_substring_indices returns identical results."""
        test_cases = [
            ("hello hello world", "hello"),
            ("hello hello world", "world"),
            ("hello hello world", "foo"),  # Not found
            ("", "test"),  # Empty string
            ("aaa", "aa"),  # Overlapping
        ]

        for text, substring in test_cases:
            mcp_result = mcp_find_all_substring_indices(text, substring)
            skill_result = skill_find_all_substring_indices(text, substring)
            assert mcp_result == skill_result, \
                f"MCP wrapper mismatch for find_all_substring_indices({text!r}, {substring!r}): MCP={mcp_result}, Skill={skill_result}"


class TestSplittingWrappers:
    """Test consistency of splitting & extraction operations."""

    def test_split_at_indices_wrapper(self):
        """Verify split_at_indices returns identical results."""
        test_cases = [
            ("hello world", [2, 5, 8]),
            ("hello world", [5]),
            ("hello world", [0, 11]),
            ("hello world", []),  # Empty indices
            ("", []),  # Empty string
        ]

        for text, indices in test_cases:
            mcp_result = mcp_split_at_indices(text, indices)
            skill_result = skill_split_at_indices(text, indices)
            assert mcp_result == skill_result, \
                f"MCP wrapper mismatch for split_at_indices({text!r}, {indices}): MCP={mcp_result}, Skill={skill_result}"

    def test_extract_between_markers_wrapper(self):
        """Verify extract_between_markers returns identical results."""
        test_cases = [
            ("start[content]end", "[", "]", 1),
            ("<thinking>first</thinking> <thinking>second</thinking>", "<thinking>", "</thinking>", 1),
            ("<thinking>first</thinking> <thinking>second</thinking>", "<thinking>", "</thinking>", 2),
            ("no markers here", "[", "]", 1),  # Not found
        ]

        for text, start_marker, end_marker, occurrence in test_cases:
            mcp_result = mcp_extract_between_markers(text, start_marker, end_marker, occurrence)
            skill_result = skill_extract_between_markers(text, start_marker, end_marker, occurrence)
            assert mcp_result == skill_result, \
                f"MCP wrapper mismatch for extract_between_markers({text!r}, {start_marker!r}, {end_marker!r}, {occurrence}): MCP={mcp_result}, Skill={skill_result}"

    def test_extract_substrings_wrapper(self):
        """Verify extract_substrings returns identical results."""
        test_cases = [
            ("hello world", [{"start": 0, "end": 5}]),
            ("hello world", [{"start": 0, "end": 5}, {"start": 6, "end": 11}]),
            ("hello world", [{"start": 0}]),  # No end
            ("hello world", [{"start": -5}]),  # Negative index
            ("hello world", [{"start": -5, "end": -1}]),  # Negative range
        ]

        for text, ranges in test_cases:
            mcp_result = mcp_extract_substrings(text, ranges)
            skill_result = skill_extract_substrings(text, ranges)
            assert mcp_result == skill_result, \
                f"MCP wrapper mismatch for extract_substrings({text!r}, {ranges}): MCP={mcp_result}, Skill={skill_result}"


class TestModificationWrappers:
    """Test consistency of modification operations."""

    def test_insert_at_index_wrapper(self):
        """Verify insert_at_index returns identical results."""
        test_cases = [
            ("hello world", 5, ","),
            ("hello world", 0, "PREFIX_"),
            ("hello world", 11, "_SUFFIX"),
            ("hello world", -1, "X"),  # Negative index
            ("", 0, "test"),  # Empty string
        ]

        for text, index, insertion in test_cases:
            mcp_result = mcp_insert_at_index(text, index, insertion)
            skill_result = skill_insert_at_index(text, index, insertion)
            assert mcp_result == skill_result, \
                f"MCP wrapper mismatch for insert_at_index({text!r}, {index}, {insertion!r}): MCP={mcp_result}, Skill={skill_result}"

    def test_delete_range_wrapper(self):
        """Verify delete_range returns identical results."""
        test_cases = [
            ("hello world", 5, 11),
            ("hello world", 0, 5),
            ("hello world", 0, 11),  # Delete all
            ("hello world", 5, 5),  # Delete nothing
        ]

        for text, start, end in test_cases:
            mcp_result = mcp_delete_range(text, start, end)
            skill_result = skill_delete_range(text, start, end)
            assert mcp_result == skill_result, \
                f"MCP wrapper mismatch for delete_range({text!r}, {start}, {end}): MCP={mcp_result}, Skill={skill_result}"

    def test_replace_range_wrapper(self):
        """Verify replace_range returns identical results."""
        test_cases = [
            ("hello world", 6, 11, "Python"),
            ("hello world", 0, 5, "Hi"),
            ("hello world", 5, 6, ", "),  # Replace single char
            ("hello world", 0, 11, "REPLACED"),  # Replace all
        ]

        for text, start, end, replacement in test_cases:
            mcp_result = mcp_replace_range(text, start, end, replacement)
            skill_result = skill_replace_range(text, start, end, replacement)
            assert mcp_result == skill_result, \
                f"MCP wrapper mismatch for replace_range({text!r}, {start}, {end}, {replacement!r}): MCP={mcp_result}, Skill={skill_result}"


class TestUtilityWrappers:
    """Test consistency of utility operations."""

    def test_count_chars_wrapper(self):
        """Verify count_chars returns identical results."""
        test_cases = [
            "hello world",
            "hello world 123",
            "Hello World!",
            "",  # Empty string
            "   ",  # Only spaces
            "abc123!@#",
            "Hello 世界 🌍",  # Unicode
        ]

        for text in test_cases:
            mcp_result = mcp_count_chars(text)
            skill_result = skill_count_chars(text)
            assert mcp_result == skill_result, \
                f"MCP wrapper mismatch for count_chars({text!r}): MCP={mcp_result}, Skill={skill_result}"


class TestEdgeCases:
    """Test consistency on edge cases."""

    def test_unicode_wrapper(self):
        """Verify both implementations handle Unicode identically."""
        text = "Hello 世界 🌍"

        # Test character finding
        assert mcp_find_nth_char(text, "世", 1) == skill_find_nth_char(text, "世", 1)

        # Test counting
        assert mcp_count_chars(text) == skill_count_chars(text)

        # Test extraction
        assert mcp_extract_substrings(text, [{"start": 0, "end": 5}]) == \
               skill_extract_substrings(text, [{"start": 0, "end": 5}])

    def test_empty_string_wrapper(self):
        """Verify both implementations handle empty strings identically."""
        text = ""

        # Test all operations that accept empty strings
        assert mcp_find_nth_char(text, "a", 1) == skill_find_nth_char(text, "a", 1)
        assert mcp_find_all_char_indices(text, "a") == skill_find_all_char_indices(text, "a")
        assert mcp_split_at_indices(text, []) == skill_split_at_indices(text, [])
        assert mcp_count_chars(text) == skill_count_chars(text)

    def test_negative_indices_wrapper(self):
        """Verify both implementations handle negative indices identically."""
        text = "hello world"

        # Test insert with negative index
        assert mcp_insert_at_index(text, -1, "X") == skill_insert_at_index(text, -1, "X")

        # Test extract with negative indices
        assert mcp_extract_substrings(text, [{"start": -5, "end": -1}]) == \
               skill_extract_substrings(text, [{"start": -5, "end": -1}])


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
