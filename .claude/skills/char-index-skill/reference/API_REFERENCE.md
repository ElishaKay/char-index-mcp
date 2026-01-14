# Character Operations API Reference

Complete reference for all 12 string manipulation operations.

## Command-Line Interface

All operations are invoked via:
```bash
python $SKILL_DIR/scripts/char_ops.py <command> [options]
```

All commands return JSON output to stdout. Errors are returned to stderr with exit code 1.

---

## Category 1: Finding & Locating

### find-nth-char

Find the index of the nth occurrence of a character.

**Usage:**
```bash
python $SKILL_DIR/scripts/char_ops.py find-nth-char \
  --text <TEXT> \
  --char <CHAR> \
  [--n <N>]
```

**Parameters:**
- `--text` (required): Text to search in
- `--char` (required): Single character to find (must be exactly 1 char)
- `--n` (optional): Which occurrence to find, 1-based (default: 1)

**Returns:**
```json
{"index": <int>}
```
Returns -1 if not found.

**Example:**
```bash
$ python $SKILL_DIR/scripts/char_ops.py find-nth-char --text "hello world" --char "l" --n 3
{"index": 9}
```

---

### find-all-chars

Find all indices where a character appears.

**Usage:**
```bash
python $SKILL_DIR/scripts/char_ops.py find-all-chars \
  --text <TEXT> \
  --char <CHAR>
```

**Parameters:**
- `--text` (required): Text to search in
- `--char` (required): Single character to find (must be exactly 1 char)

**Returns:**
```json
{"indices": [<int>, ...]}
```
Returns empty array if not found.

**Example:**
```bash
$ python $SKILL_DIR/scripts/char_ops.py find-all-chars --text "hello world" --char "l"
{"indices": [2, 3, 9]}
```

---

### find-nth-substring

Find the starting index of the nth occurrence of a substring.

**Usage:**
```bash
python $SKILL_DIR/scripts/char_ops.py find-nth-substring \
  --text <TEXT> \
  --substring <SUBSTRING> \
  [--n <N>]
```

**Parameters:**
- `--text` (required): Text to search in
- `--substring` (required): Substring to find (cannot be empty)
- `--n` (optional): Which occurrence to find, 1-based (default: 1)

**Returns:**
```json
{"index": <int>}
```
Returns -1 if not found.

**Example:**
```bash
$ python $SKILL_DIR/scripts/char_ops.py find-nth-substring --text "hello hello world" --substring "hello" --n 2
{"index": 6}
```

---

### find-all-substrings

Find all starting indices where a substring appears (includes overlapping matches).

**Usage:**
```bash
python $SKILL_DIR/scripts/char_ops.py find-all-substrings \
  --text <TEXT> \
  --substring <SUBSTRING>
```

**Parameters:**
- `--text` (required): Text to search in
- `--substring` (required): Substring to find (cannot be empty)

**Returns:**
```json
{"indices": [<int>, ...]}
```
Returns empty array if not found.

**Example:**
```bash
$ python $SKILL_DIR/scripts/char_ops.py find-all-substrings --text "hello hello world" --substring "hello"
{"indices": [0, 6]}
```

---

## Category 2: Splitting & Extraction

### split-at

Split text at exact index positions. Indices are automatically sorted and deduplicated.

**Usage:**
```bash
python $SKILL_DIR/scripts/char_ops.py split-at \
  --text <TEXT> \
  --indices <INDICES>
```

**Parameters:**
- `--text` (required): Text to split
- `--indices` (required): Comma-separated list of split positions

**Returns:**
```json
{"parts": [<string>, ...]}
```

**Example:**
```bash
$ python $SKILL_DIR/scripts/char_ops.py split-at --text "hello world" --indices "2,5,8"
{"parts": ["he", "llo", " wo", "rld"]}
```

**Notes:**
- Indices are 0-based
- Automatically sorted and deduplicated
- Out-of-bounds indices raise an error

---

### extract

Extract a substring by start and end positions. Supports negative indices.

**Usage:**
```bash
python $SKILL_DIR/scripts/char_ops.py extract \
  --text <TEXT> \
  --start <START> \
  [--end <END>]
```

**Parameters:**
- `--text` (required): Text to extract from
- `--start` (required): Starting index (inclusive, supports negative)
- `--end` (optional): Ending index (exclusive, supports negative)

**Returns:**
```json
{
  "start": <int>,
  "end": <int>,
  "substring": <string>,
  "length": <int>
}
```

**Example:**
```bash
$ python $SKILL_DIR/scripts/char_ops.py extract --text "hello world" --start 0 --end 5
{
  "start": 0,
  "end": 5,
  "substring": "hello",
  "length": 5
}

$ python $SKILL_DIR/scripts/char_ops.py extract --text "hello world" --start -5
{
  "start": 6,
  "end": 11,
  "substring": "world",
  "length": 5
}
```

**Notes:**
- Negative indices count from end: -1 = last char
- Omitting `--end` extracts to end of string

---

### extract-between

Extract content between opening and closing markers with full position info.

**Usage:**
```bash
python $SKILL_DIR/scripts/char_ops.py extract-between \
  --text <TEXT> \
  --start-marker <START_MARKER> \
  --end-marker <END_MARKER> \
  [--occurrence <N>]
```

**Parameters:**
- `--text` (required): Text to search in
- `--start-marker` (required): Opening marker (cannot be empty)
- `--end-marker` (required): Closing marker (cannot be empty)
- `--occurrence` (optional): Which occurrence to extract, 1-based (default: 1)

**Returns:**
```json
{
  "content": <string | null>,
  "content_start": <int | null>,
  "content_end": <int | null>,
  "full_start": <int | null>,
  "full_end": <int | null>
}
```

**Example:**
```bash
$ python $SKILL_DIR/scripts/char_ops.py extract-between \
    --text "start[content]end" \
    --start-marker "[" \
    --end-marker "]" \
    --occurrence 1
{
  "content": "content",
  "content_start": 6,
  "content_end": 13,
  "full_start": 5,
  "full_end": 14
}
```

**Notes:**
- `content`: The text between markers (excluding markers)
- `content_start/end`: Positions of the content only
- `full_start/end`: Positions including markers
- Returns all null values if not found

---

### extract-batch

Extract multiple substrings in a single call for efficiency.

**Usage:**
```bash
python $SKILL_DIR/scripts/char_ops.py extract-batch \
  --text <TEXT> \
  --ranges <JSON_RANGES>
```

**Parameters:**
- `--text` (required): Text to extract from
- `--ranges` (required): JSON array of range objects with `start` and optional `end`

**Returns:**
```json
{
  "results": [
    {
      "start": <int>,
      "end": <int>,
      "substring": <string>,
      "length": <int>
    },
    ...
  ]
}
```

**Example:**
```bash
$ python $SKILL_DIR/scripts/char_ops.py extract-batch \
    --text "hello world" \
    --ranges '[{"start":0,"end":5},{"start":6,"end":11}]'
{
  "results": [
    {"start": 0, "end": 5, "substring": "hello", "length": 5},
    {"start": 6, "end": 11, "substring": "world", "length": 5}
  ]
}
```

**Notes:**
- More efficient than multiple `extract` calls
- Each range can have optional `end` (defaults to end of string)
- Supports negative indices in ranges

---

## Category 3: Modification

### insert

Insert text at a specific index without replacing existing text.

**Usage:**
```bash
python $SKILL_DIR/scripts/char_ops.py insert \
  --text <TEXT> \
  --index <INDEX> \
  --insertion <INSERTION>
```

**Parameters:**
- `--text` (required): Original text
- `--index` (required): Position to insert at (supports negative)
- `--insertion` (required): Text to insert

**Returns:**
```json
{"result": <string>}
```

**Example:**
```bash
$ python $SKILL_DIR/scripts/char_ops.py insert --text "hello world" --index 5 --insertion ","
{"result": "hello, world"}
```

**Notes:**
- Negative indices count from end
- Does not replace any characters
- Index can be 0 (insert at start) or len(text) (insert at end)

---

### delete

Delete characters in a range [start, end).

**Usage:**
```bash
python $SKILL_DIR/scripts/char_ops.py delete \
  --text <TEXT> \
  --start <START> \
  --end <END>
```

**Parameters:**
- `--text` (required): Original text
- `--start` (required): Starting index (inclusive)
- `--end` (required): Ending index (exclusive)

**Returns:**
```json
{"result": <string>}
```

**Example:**
```bash
$ python $SKILL_DIR/scripts/char_ops.py delete --text "hello world" --start 5 --end 11
{"result": "hello"}
```

**Notes:**
- Range is [start, end) - end is exclusive
- Similar to Python slice deletion: text[:start] + text[end:]

---

### replace

Replace characters in range [start, end) with new text.

**Usage:**
```bash
python $SKILL_DIR/scripts/char_ops.py replace \
  --text <TEXT> \
  --start <START> \
  --end <END> \
  --replacement <REPLACEMENT>
```

**Parameters:**
- `--text` (required): Original text
- `--start` (required): Starting index (inclusive)
- `--end` (required): Ending index (exclusive)
- `--replacement` (required): Text to replace with

**Returns:**
```json
{"result": <string>}
```

**Example:**
```bash
$ python $SKILL_DIR/scripts/char_ops.py replace \
    --text "hello world" \
    --start 6 \
    --end 11 \
    --replacement "Python"
{"result": "hello Python"}
```

**Notes:**
- Range is [start, end) - end is exclusive
- Replacement can be any length (shorter or longer than range)

---

## Category 4: Utilities

### count

Count detailed character statistics.

**Usage:**
```bash
python $SKILL_DIR/scripts/char_ops.py count \
  --text <TEXT>
```

**Parameters:**
- `--text` (required): Text to analyze

**Returns:**
```json
{
  "total": <int>,
  "without_spaces": <int>,
  "letters": <int>,
  "digits": <int>,
  "spaces": <int>,
  "special": <int>
}
```

**Example:**
```bash
$ python $SKILL_DIR/scripts/char_ops.py count --text "hello world 123"
{
  "total": 15,
  "without_spaces": 13,
  "letters": 10,
  "digits": 3,
  "spaces": 2,
  "special": 0
}
```

**Notes:**
- `total`: Total character count
- `without_spaces`: Count excluding space characters
- `letters`: Alphabetic characters (a-z, A-Z)
- `digits`: Numeric characters (0-9)
- `spaces`: Whitespace characters (space, tab, newline, etc.)
- `special`: Non-alphanumeric, non-whitespace characters

---

## Error Handling

All operations return errors in JSON format to stderr with exit code 1:

```json
{
  "error": "Error message",
  "type": "ValueError"
}
```

**Common Errors:**
- `ValueError`: Invalid parameter (e.g., char not single character, empty substring)
- `IndexError`: Index out of bounds
- `JSONDecodeError`: Invalid JSON in `--ranges` parameter

---

## Integration with jq

All commands output JSON, making them easy to integrate with `jq`:

```bash
# Extract specific field
python $SKILL_DIR/scripts/char_ops.py count --text "hello" | jq -r '.total'
# 5

# Process array
python $SKILL_DIR/scripts/char_ops.py find-all-chars --text "hello" --char "l" | jq -r '.indices | length'
# 2

# Chain operations
INDEX=$(python $SKILL_DIR/scripts/char_ops.py find-nth-char --text "$TEXT" --char "x" --n 1 | jq -r '.index')
python $SKILL_DIR/scripts/char_ops.py extract --text "$TEXT" --start 0 --end $INDEX
```

---

## Unicode Support

All operations work correctly with Unicode characters:

```bash
$ python $SKILL_DIR/scripts/char_ops.py count --text "Hello 世界 🌍"
{
  "total": 11,
  "without_spaces": 9,
  "letters": 5,
  "digits": 0,
  "spaces": 2,
  "special": 4
}
```

Each Unicode character (including emoji) counts as 1 character position.
