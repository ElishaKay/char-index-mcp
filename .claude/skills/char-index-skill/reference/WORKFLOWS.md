# Common Workflows

Detailed workflow examples for character-level string manipulation.

## Workflow 1: Generate Exact-Length Test String

**Goal:** Create a test string exactly N characters long

**Steps:**
1. Generate candidate string
2. Verify: `python $SKILL_DIR/scripts/char_ops.py count --text "[string]"`
3. If total != N, adjust and retry
4. Use verified string in test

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

## Workflow 2: Parse Fixed-Width Data

**Goal:** Split CSV/fixed-width data at specific column positions

**Steps:**
1. Identify column boundaries (e.g., 10, 20, 30)
2. Split: `python $SKILL_DIR/scripts/char_ops.py split-at --text "[data]" --indices "10,20,30"`
3. Process each field individually

**Example:**
```bash
DATA="John      Smith     42        Engineer  "

python $SKILL_DIR/scripts/char_ops.py split-at \
  --text "$DATA" \
  --indices "10,20,30"
# {"parts": ["John      ", "Smith     ", "42        ", "Engineer  "]}
```

## Workflow 3: Extract Content Between XML/HTML Tags

**Goal:** Extract the 2nd `<thinking>` block from LLM output

**Steps:**
1. Use extract-between to find 2nd occurrence
2. Parse content
3. If needed, chain with other operations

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

## Workflow 4: Find and Replace Pattern Occurrences

**Goal:** Replace the 3rd occurrence of a pattern

**Steps:**
1. Find position: find-nth-substring
2. Calculate end position: start + len(pattern)
3. Replace: replace-range with new text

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

## Workflow 5: Batch String Extraction

**Goal:** Extract multiple substrings efficiently

**Steps:**
1. Identify all ranges to extract
2. Use extract-batch with JSON array of ranges
3. Process results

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

## Tips for Complex Operations

### Chaining Operations

Store intermediate results for complex workflows:
```bash
# Find position
INDEX=$(python $SKILL_DIR/scripts/char_ops.py find-nth-char \
  --text "$TEXT" --char "x" --n 1 | jq -r '.index')

# Use in next operation
python $SKILL_DIR/scripts/char_ops.py insert \
  --text "$TEXT" --index $INDEX --insertion ","
```

### Pipe Output to jq

All commands return JSON, easily parse with `jq`:
```bash
python $SKILL_DIR/scripts/char_ops.py count --text "hello" | jq -r '.total'
# 5
```

### Combine with Standard Tools

Chain with grep, sed, awk when needed:
```bash
cat file.txt | python $SKILL_DIR/scripts/char_ops.py count --text "$(cat)"
```
