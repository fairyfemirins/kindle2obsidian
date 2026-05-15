# Kindle2Obsidian

A **CLI tool** to convert Kindle highlights (`My Clippings.txt`) to **Obsidian-ready markdown** with YAML frontmatter and wikilinks.

## Features
- Parse `My Clippings.txt` into structured markdown.
- **Obsidian Integration**: YAML frontmatter (title, author, date), wikilinks for cross-referencing.
- Batch processing for all highlights.
- Custom output directory.

## Installation

```bash
pip install git+https://github.com/femirins/kindle2obsidian.git
```

## Usage

### Convert Highlights

```bash
kindle2obsidian --input "My Clippings.txt" --output "~/vault/books/"
```

**Example Output:**
```markdown
---
title: The Pragmatic Programmer
author: David Thomas
---

## Highlights

> This is a test highlight.
```

## Requirements
- Python 3.8+

## License
MIT