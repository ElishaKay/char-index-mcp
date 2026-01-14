---
name: char-index-string-manipulation
description: "Expert in character-level string manipulation with precise index-based operations. Use for test code generation, text parsing, data extraction, and string surgery where exact character positioning is critical. Handles finding characters/substrings, splitting at indices, extracting ranges, and modifying text at specific positions."
allowed-tools:
  - Bash
  - Read
  - Grep
---

# Character-Level String Manipulation Skill

Master precise string manipulation using character indices. Essential for test generation, parsing, LLM response extraction, and any task requiring exact character positioning.

## 🎯 Why This Skill Exists

LLMs generate text token-by-token and struggle with exact character counting. When you need to:
- Generate test strings with exact length requirements
- Find the nth occurrence of a pattern
- Split text at specific character positions
- Extract content between markers with position info
- Validate string positions in test code

...you need precise index-based tools. This skill teaches you how to use them.

## 📦 Available Operations (12 Tools)

All operations are available via the helper script at `$SKILL_DIR/scripts/char_ops.py`.

### 🔍 Category 1: Finding & Locating (4 operations)

#### Find Nth Character
Find the index of the nth occurrence of a character.

```bash
python $SKILL_DIR/scripts/char_ops.py find-nth-char \
  --text "hello world" \
  --char "l" \
  --n 3
# Output: {"index": 9}
```

#### Find All Character Indices
Find all positions where a character appears.

```bash
python $SKILL_DIR/scripts/char_ops.py find-all-chars \
  --text "hello world" \
  --char "l"
# Output: {"indices": [2, 3, 9]}
```

#### Find Nth Substring
Find the starting index of the nth occurrence of a substring.

```bash
python $SKILL_DIR/scripts/char_ops.py find-nth-substring \
  --text "hello hello world" \
  --substring "hello" \
  --n 2
# Output: {"index": 6}
```

#### Find All Substring Indices
Find all starting positions where a substring appears (includes overlaps).

```bash
python $SKILL_DIR/scripts/char_ops.py find-all-substrings \
  --text "hello hello world" \
  --substring "hello"
# Output: {"indices": [0, 6]}
```

### ✂️ Category 2: Splitting & Extraction (4 operations)

#### Split at Indices
Split text at exact character positions.

```bash
python $SKILL_DIR/scripts/char_ops.py split-at \
  --text "hello world" \
  --indices "2,5,8"
# Output: {"parts": ["he", "llo", " wo", "rld"]}
```

#### Extract Substring
Extract a substring by start and end positions. Supports negative indices.

```bash
python $SKILL_DIR/scripts/char_ops.py extract \
  --text "hello world" \
  --start 0 \
  --end 5
# Output: {"substring": "hello", "length": 5}

# Using negative indices (from end)
python $SKILL_DIR/scripts/char_ops.py extract \
  --text "hello world" \
  --start -5
# Output: {"substring": "world", "length": 5}
```

#### Extract Between Markers
Extract content between opening and closing markers with full position info.

```bash
python $SKILL_DIR/scripts/char_ops.py extract-between \
  --text "start[content]end" \
  --start-marker "[" \
  --end-marker "]" \
  --occurrence 1
# Output: {
#   "content": "content",
#   "content_start": 6,
#   "content_end": 13,
#   "full_start": 5,
#   "full_end": 14
# }
```

#### Extract Multiple Substrings (Batch)
Extract multiple substrings in a single call for efficiency.

```bash
python $SKILL_DIR/scripts/char_ops.py extract-batch \
  --text "hello world" \
  --ranges '[{"start":0,"end":5},{"start":6,"end":11}]'
# Output: {
#   "results": [
#     {"start": 0, "end": 5, "substring": "hello", "length": 5},
#     {"start": 6, "end": 11, "substring": "world", "length": 5}
#   ]
# }
```

### ✏️ Category 3: Modification (3 operations)

#### Insert at Index
Insert text at a specific position without replacing existing text.

```bash
python $SKILL_DIR/scripts/char_ops.py insert \
  --text "hello world" \
  --index 5 \
  --insertion ","
# Output: {"result": "hello, world"}
```

#### Delete Range
Delete characters in a range [start, end).

```bash
python $SKILL_DIR/scripts/char_ops.py delete \
  --text "hello world" \
  --start 5 \
  --end 11
# Output: {"result": "hello"}
```

#### Replace Range
Replace characters in range [start, end) with new text.

```bash
python $SKILL_DIR/scripts/char_ops.py replace \
  --text "hello world" \
  --start 6 \
  --end 11 \
  --replacement "Python"
# Output: {"result": "hello Python"}
```

### 🛠️ Category 4: Utilities (1 operation)

#### Count Characters
Get detailed character statistics.

```bash
python $SKILL_DIR/scripts/char_ops.py count \
  --text "hello world 123"
# Output: {
#   "total": 15,
#   "without_spaces": 13,
#   "letters": 10,
#   "digits": 3,
#   "spaces": 2,
#   "special": 0
# }
```

## 🔄 Common Workflows

### Workflow 1: Generate Exact-Length Test String
**Goal:** Create a test string exactly N characters long

```
Steps:
1. Generate candidate string
2. Verify: python $SKILL_DIR/scripts/char_ops.py count --text "[string]"
3. If total != N, adjust and retry
4. Use verified string in test
```

**Example:**
```bash
# Generate string
TEXT="abcdefghijklmnopqrstuvwxyz"

# Verify length
python $SKILL_DIR/scripts/char_ops.py count --text "$TEXT"
# {"total": 26, "letters": 26, ...}

# Extract exact length needed (e.g., 20 chars)
python $SKILL_DIR/scripts/char_ops.py extract --text "$TEXT" --start 0 --end 20
# {"substring": "abcdefghijklmnopqrst", "length": 20}
```

### Workflow 2: Parse Fixed-Width Data
**Goal:** Split CSV/fixed-width data at specific column positions

```
Steps:
1. Identify column boundaries (e.g., 10, 20, 30)
2. Split: python $SKILL_DIR/scripts/char_ops.py split-at --text "[data]" --indices "10,20,30"
3. Process each field individually
```

**Example:**
```bash
DATA="John      Smith     42        Engineer  "

python $SKILL_DIR/scripts/char_ops.py split-at \
  --text "$DATA" \
  --indices "10,20,30"
# {"parts": ["John      ", "Smith     ", "42        ", "Engineer  "]}
```

### Workflow 3: Extract Content Between XML/HTML Tags
**Goal:** Extract the 2nd `<thinking>` block from LLM output

```
Steps:
1. Use extract-between to find 2nd occurrence
2. Parse content
3. If needed, chain with other operations
```

**Example:**
```bash
TEXT="<thinking>first</thinking> text <thinking>second</thinking>"

python $SKILL_DIR/scripts/char_ops.py extract-between \
  --text "$TEXT" \
  --start-marker "<thinking>" \
  --end-marker "</thinking>" \
  --occurrence 2
# {
#   "content": "second",
#   "content_start": 45,
#   "content_end": 51,
#   "full_start": 35,
#   "full_end": 63
# }
```

### Workflow 4: Find and Replace Pattern Occurrences
**Goal:** Replace the 3rd occurrence of a pattern

```
Steps:
1. Find position: find-nth-substring
2. Calculate end position: start + len(pattern)
3. Replace: replace-range with new text
```

**Example:**
```bash
TEXT="foo bar foo baz foo qux"

# Find 3rd "foo"
INDEX=$(python $SKILL_DIR/scripts/char_ops.py find-nth-substring \
  --text "$TEXT" \
  --substring "foo" \
  --n 3 | jq -r '.index')
# 16

# Replace it
python $SKILL_DIR/scripts/char_ops.py replace \
  --text "$TEXT" \
  --start $INDEX \
  --end $((INDEX + 3)) \
  --replacement "REPLACED"
# {"result": "foo bar foo baz REPLACED qux"}
```

### Workflow 5: Batch String Extraction
**Goal:** Extract multiple substrings efficiently

```
Steps:
1. Identify all ranges to extract
2. Use extract-batch with JSON array of ranges
3. Process results
```

**Example:**
```bash
TEXT="The quick brown fox jumps"

python $SKILL_DIR/scripts/char_ops.py extract-batch \
  --text "$TEXT" \
  --ranges '[{"start":0,"end":3},{"start":4,"end":9},{"start":10,"end":15}]'
# {
#   "results": [
#     {"start": 0, "end": 3, "substring": "The", "length": 3},
#     {"start": 4, "end": 9, "substring": "quick", "length": 5},
#     {"start": 10, "end": 15, "substring": "brown", "length": 5}
#   ]
# }
```

## 🎓 Key Principles

1. **Always Validate**: Use `count` to verify string lengths before and after operations
2. **Chain Efficiently**: Save position values and reuse them in subsequent operations
3. **Batch When Possible**: Use `extract-batch` instead of multiple single extractions
4. **Test Incrementally**: Verify each step's output before proceeding to next
5. **Handle Edge Cases**:
   - Empty strings return -1 for "not found"
   - Negative indices work from string end (-1 = last char)
   - Overlapping patterns are all captured
   - Out of bounds indices are handled gracefully

## ⚠️ Edge Cases to Remember

- **Negative Indices**: `-1` = last character, `-2` = second-to-last, etc.
- **Overlapping Matches**: `find-all-substrings` finds ALL occurrences including overlaps
- **Not Found**: Returns `-1` for index-based operations, `null` for extraction
- **Empty Input**: Empty strings are valid, operations handle them gracefully
- **Unicode**: All operations work with Unicode characters (each Unicode char = 1 position)

## 📖 Use Cases

1. **Test Code Generation**: Generate strings with exact character counts
   - Create test fixtures with precise length
   - Validate string boundaries in unit tests

2. **Data Processing**: Split/extract data at exact positions
   - Parse fixed-width files
   - Extract CSV fields at known positions

3. **Text Formatting**: Insert/delete/replace at specific indices
   - Format output strings
   - Clean up generated text

4. **Pattern Analysis**: Find and extract pattern matches with positions
   - Parse structured text formats
   - Extract configuration values

5. **LLM Response Parsing**: Extract content between XML tags by position
   - Parse thinking blocks
   - Extract tool call parameters

## 🚀 Quick Reference

| Task | Command Template |
|------|-----------------|
| Find char position | `find-nth-char --text "..." --char "x" --n 1` |
| Find all char positions | `find-all-chars --text "..." --char "x"` |
| Find substring position | `find-nth-substring --text "..." --substring "foo" --n 1` |
| Find all substrings | `find-all-substrings --text "..." --substring "foo"` |
| Split at positions | `split-at --text "..." --indices "5,10,15"` |
| Extract range | `extract --text "..." --start 0 --end 10` |
| Extract between markers | `extract-between --text "..." --start-marker "[" --end-marker "]"` |
| Batch extraction | `extract-batch --text "..." --ranges '[{...}]'` |
| Insert text | `insert --text "..." --index 5 --insertion ","` |
| Delete range | `delete --text "..." --start 5 --end 10` |
| Replace range | `replace --text "..." --start 5 --end 10 --replacement "new"` |
| Count characters | `count --text "..."` |

## 💡 Tips for Effective Use

- **Pipe Output to jq**: All commands return JSON, easily parse with `jq`
  ```bash
  python $SKILL_DIR/scripts/char_ops.py count --text "hello" | jq -r '.total'
  # 5
  ```

- **Use Variables**: Store intermediate results for complex operations
  ```bash
  INDEX=$(python $SKILL_DIR/scripts/char_ops.py find-nth-char --text "$TEXT" --char "x" --n 1 | jq -r '.index')
  # Use $INDEX in next operation
  ```

- **Chain with Standard Tools**: Combine with grep, sed, awk when needed
  ```bash
  cat file.txt | python $SKILL_DIR/scripts/char_ops.py count --text "$(cat)"
  ```

## 🔗 Related Operations

This skill focuses on **character-level operations**. For related tasks:
- **Regex patterns**: Use `grep` or `sed` for pattern-based replacements
- **Word-level**: Use `awk` or `cut` for word-based operations
- **Line-level**: Use `head`, `tail`, `sed` for line-based operations
- **File operations**: Use standard Claude Code tools (Read, Edit, Write)

---

**Note**: This is the first Claude Skill specifically designed for index-based string manipulation. All operations are 0-indexed unless noted otherwise (e.g., `find-nth-*` uses 1-based occurrence counting for convenience).
