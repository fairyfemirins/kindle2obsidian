#!/bin/bash
# Tutorial: Convert Kindle Highlights to Obsidian Markdown

# Step 1: Clone the Repository
```bash
git clone https://github.com/femirins/kindle2obsidian.git
cd kindle2obsidian
```

# Step 2: Install Dependencies
```bash
python3 -m venv venv
source venv/bin/activate
```

# Step 3: Run the Tool
```bash
python kindle2obsidian.py --input "My Clippings.txt" --output "~/vault/books/"
```

# Step 4: Verify Output
```bash
ls ~/vault/books/
```

# Expected Output:
# - `The Pragmatic Programmer.md`
# - `Atomic Habits.md`

## Troubleshooting
- **No Output**: Ensure `My Clippings.txt` is in the correct format.
- **Permission Denied**: Run `chmod +x kindle2obsidian.py`.