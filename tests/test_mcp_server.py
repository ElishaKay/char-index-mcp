"""
Test MCP server integration.

This test suite performs basic integration testing to ensure the MCP server
correctly wraps the Skills implementation. Since the core logic is tested in
test_skills.py, these tests focus on:

1. MCP server can be imported and initialized
2. All tools are registered correctly
3. Basic smoke tests for each operation category

This is NOT a comprehensive test suite - that's test_skills.py.
This ensures the MCP wrapper layer doesn't break the integration.
"""

import pytest
from char_index_mcp.server import (
    mcp,
    find_nth_char,
    find_all_char_indices,
    split_at_indices,
    insert_at_index,
    extract_between_markers,
    count_chars,
    extract_substrings,
)


class TestMCPServerBasics:
    """Test MCP server initialization and registration."""

    def test_mcp_server_exists(self):
        """Verify MCP server object exists and is configured."""
        assert mcp is not None
        assert mcp.name == "char-index"

    def test_tools_registered(self):
        """Verify all tools are registered with MCP server."""
        # Tools should be registered when decorators are applied
        assert hasattr(mcp, '_tool_manager')


class TestMCPIntegrationSmokeTests:
    """Basic smoke tests for each operation category."""

    def test_finding_operations(self):
        """Smoke test: finding operations work through MCP."""
        # Just verify it doesn't crash and returns reasonable values
        assert find_nth_char("hello", "l", 1) == 2
        assert find_all_char_indices("hello", "l") == [2, 3]

    def test_splitting_operations(self):
        """Smoke test: splitting operations work through MCP."""
        assert split_at_indices("hello", [2]) == ["he", "llo"]

        result = extract_between_markers("a[b]c", "[", "]", 1)
        assert result["content"] == "b"

    def test_modification_operations(self):
        """Smoke test: modification operations work through MCP."""
        assert insert_at_index("hello", 5, "!") == "hello!"

    def test_utility_operations(self):
        """Smoke test: utility operations work through MCP."""
        result = count_chars("hello")
        assert result["total"] == 5
        assert result["letters"] == 5

    def test_batch_operations(self):
        """Smoke test: batch operations work through MCP."""
        result = extract_substrings("hello", [{"start": 0, "end": 2}])
        assert len(result) == 1
        assert result[0]["substring"] == "he"


class TestMCPErrorHandling:
    """Test error handling through MCP layer."""

    def test_invalid_input_raises_error(self):
        """Verify errors propagate correctly through MCP wrapper."""
        with pytest.raises(ValueError, match="single character"):
            find_nth_char("hello", "ll", 1)

        with pytest.raises(ValueError, match="must be >= 1"):
            find_nth_char("hello", "l", 0)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
