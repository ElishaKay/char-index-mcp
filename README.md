# char-index-mcp

A **character-level index-based string manipulation** tool available as both:
- **Claude Skill** - Lightweight, context-efficient skill for Claude Code
- **MCP Server** - Model Context Protocol server for broader integration

Perfect for test code generation where precise character positioning matters.

[![smithery badge](https://smithery.ai/badge/char-index-mcp)](https://smithery.ai/server/char-index-mcp)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyPI](https://img.shields.io/pypi/v/char-index-mcp)](https://pypi.org/project/char-index-mcp/)
[![Python](https://img.shields.io/pypi/pyversions/char-index-mcp)](https://pypi.org/project/char-index-mcp/)

> This project was created with Claude AI.

## 🎯 Why This Exists

LLMs generate text token-by-token and struggle with exact character counting. When generating test code with specific length requirements or validating string positions, you need precise index-based tools. This MCP server solves that problem.

## ✨ Features (11 Tools)

### 🔍 Character & Substring Finding (4 tools)
- `find_nth_char` - Find nth occurrence of a character
- `find_all_char_indices` - Find all indices of a character
- `find_nth_substring` - Find nth occurrence of a substring
- `find_all_substring_indices` - Find all occurrences of a substring

### ✂️ Splitting (1 tool)
- `split_at_indices` - Split string at multiple positions

### ✏️ String Modification (3 tools)
- `insert_at_index` - Insert text at specific position
- `delete_range` - Delete characters in range
- `replace_range` - Replace range with new text

### 🛠️ Utilities (2 tools)
- `extract_between_markers` - Extract text between two markers
- `count_chars` - Character statistics (total, letters, digits, etc.)

### 📦 Batch Processing (1 tool)
- `extract_substrings` - Extract multiple substrings by index ranges

## 🚀 Installation

### Option A: Claude Skill (Recommended for Claude Code)

The **Claude Skill** is the most lightweight and context-efficient way to use these tools in Claude Code.

#### Installation

1. Clone this repository:
```bash
git clone https://github.com/agent-hanju/char-index-mcp.git
cd char-index-mcp
```

2. The skill is already included in `.claude/skills/char-index-skill/`

3. Start using it in Claude Code! The skill will be automatically available when needed.

#### Usage

Claude will automatically invoke the skill when you need character-level string operations. You can also explicitly reference operations:

```bash
# All operations are available via the helper script
python .claude/skills/char-index-skill/scripts/char_ops.py <command> [options]

# Examples:
python .claude/skills/char-index-skill/scripts/char_ops.py find-nth-char \
  --text "hello world" --char "l" --n 3

python .claude/skills/char-index-skill/scripts/char_ops.py count \
  --text "test string"
```

**Skill Features:**
- ✅ Ultra-lightweight (~3KB, ~800 tokens when loaded)
- ✅ 11 operations covering all use cases
- ✅ Quick reference + detailed workflows in separate files
- ✅ Works offline, no external dependencies
- ✅ JSON output for easy parsing

See [`.claude/skills/char-index-skill/SKILL.md`](.claude/skills/char-index-skill/SKILL.md) for complete documentation.

---

### Option B: MCP Server (For External Integrations)

The **MCP Server** provides the same 11 operations as protocol-level tools for integration with Claude Desktop, Cursor, and other MCP clients.

#### Installation

##### Option 1: Using uvx (Recommended)

No installation required! Just configure and run:

```bash
# Test it works
uvx char-index-mcp --help
```

##### Option 2: From PyPI

```bash
pip install char-index-mcp
```

##### Option 3: From Source

```bash
git clone https://github.com/agent-hanju/char-index-mcp.git
cd char-index-mcp
pip install -e .
```

#### MCP Server Configuration

### Claude Desktop

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`

**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

#### Using uvx (Recommended)

```json
{
  "mcpServers": {
    "char-index": {
      "command": "uvx",
      "args": ["char-index-mcp"]
    }
  }
}
```

#### Using pip install

```json
{
  "mcpServers": {
    "char-index": {
      "command": "char-index-mcp"
    }
  }
}
```

### Claude Code

```bash
# Using uvx (recommended)
claude mcp add char-index '{"command":"uvx","args":["char-index-mcp"]}'

# Using pip install
claude mcp add char-index '{"command":"char-index-mcp"}'
```

### Cursor

Add to `~/.cursor/mcp.json`:

#### Using uvx (Recommended)

```json
{
  "mcpServers": {
    "char-index": {
      "command": "uvx",
      "args": ["char-index-mcp"]
    }
  }
}
```

#### Using pip install

```json
{
  "mcpServers": {
    "char-index": {
      "command": "char-index-mcp"
    }
  }
}
```

## 📖 Usage Examples

### Finding Characters
```python
# Find 3rd occurrence of 'l'
find_nth_char("hello world", "l", 3)  # Returns: 9

# Find all occurrences of 'l'
find_all_char_indices("hello world", "l")  # Returns: [2, 3, 9]
```

### Working with Substrings
```python
# Find 2nd "hello"
find_nth_substring("hello hello world", "hello", 2)  # Returns: 6

# Find all occurrences
find_all_substring_indices("hello hello world", "hello")  # Returns: [0, 6]
```

### String Manipulation
```python
# Insert comma after "hello"
insert_at_index("hello world", 5, ",")  # Returns: "hello, world"

# Delete " world"
delete_range("hello world", 5, 11)  # Returns: "hello"

# Replace "world" with "Python"
replace_range("hello world", 6, 11, "Python")  # Returns: "hello Python"
```

### Splitting & Extracting
```python
# Split at multiple positions
split_at_indices("hello world", [2, 5, 8])  # Returns: ["he", "llo", " wo", "rld"]

# Extract single character
extract_substrings("hello", [{"start": 1, "end": 2}])
# Returns: [{"start": 1, "end": 2, "substring": "e", "length": 1}]

# Batch extraction
extract_substrings("hello world", [
    {"start": 0, "end": 5},
    {"start": 6, "end": 11}
])
# Returns: [
#   {"start": 0, "end": 5, "substring": "hello", "length": 5},
#   {"start": 6, "end": 11, "substring": "world", "length": 5}
# ]
```

### Extracting Text
```python
# Extract content between markers
extract_between_markers("start[content]end", "[", "]", 1)
# Returns: {
#   "content": "content",
#   "content_start": 6,
#   "content_end": 13,
#   "full_start": 5,
#   "full_end": 14
# }
```

## 🏗️ Architecture

This project implements a **single source of truth** architecture to ensure consistency between the Claude Skill and MCP Server:

```
.claude/skills/char-index-skill/
└── scripts/
    └── char_ops.py          # Single source of truth (11 operations)
         ↑
         │ (imports via sys.path)
         │
char_index_mcp/
└── server.py                # MCP wrapper (FastMCP decorators)
```

**Key Design Principles:**
- ✅ **No code duplication** - All operations implemented once in `char_ops.py`
- ✅ **Automatic consistency** - MCP server imports from Skills implementation
- ✅ **Easy maintenance** - Update one place, both Skill and MCP benefit
- ✅ **Independent testing** - Unit tests for Skills, integration tests for MCP wrapper

The MCP server (`char_index_mcp/server.py`) is a thin wrapper that:
1. Adds `.claude/skills/char-index-skill/scripts/` to Python path
2. Imports all operations from `char_ops.py`
3. Wraps them with FastMCP `@mcp.tool()` decorators
4. Provides protocol-level access for MCP clients

This architecture ensures that the Skills implementation remains dependency-free (Python stdlib only) while the MCP server can use the `mcp` library for protocol support.

## 🧪 Development

```bash
# Clone the repository
git clone https://github.com/agent-hanju/char-index-mcp.git
cd char-index-mcp

# Install in development mode
pip install -e ".[dev]"

# Run tests (40 tests: 32 unit tests + 8 integration tests)
pytest

# Run with coverage
pytest --cov=char_index_mcp --cov-report=term-missing
```

**Test Structure:**
- `tests/test_skills.py` - Unit tests for Skills implementation (32 tests)
- `tests/test_mcp_server.py` - Integration tests for MCP wrapper (8 tests)

## 🎯 Use Cases

1. **Test Code Generation**: Generate strings with exact character counts
2. **Data Processing**: Split/extract data at precise positions
3. **Text Formatting**: Insert/delete/replace at specific indices
4. **LLM Response Parsing**: Extract content between XML tags by position

## 📝 Example: Test Code Generation

```python
# Ask Claude: "Generate a test string that's exactly 100 characters long"
# Claude can use count_chars() to verify the exact length

# Ask: "Find where the 5th comma is in this CSV line"
# Claude can use find_nth_char(csv_line, ",", 5)

# Ask: "Split this string at characters 10, 25, and 50"
# Claude can use split_at_indices(text, [10, 25, 50])

# Ask: "Extract the text between the 2nd <thinking> and </thinking> tags"
# Claude can use extract_between_markers(text, "<thinking>", "</thinking>", 2)
```

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details

## 🔗 Related Projects

- [mcp-character-counter](https://github.com/webreactiva-devs/mcp-character-counter) - Character counting & analysis
- [mcp-wordcounter](https://github.com/qpd-v/mcp-wordcounter) - Word & character counting for files
- [text-master-mcp](https://github.com/very99/text-master-mcp) - Comprehensive text processing toolkit

## 📮 Contact

For issues, questions, or suggestions, please open an issue on GitHub.

---

**Note**: This is the first MCP server specifically designed for index-based string manipulation. All other text MCP servers focus on counting, case conversion, or encoding - not precise character positioning.
