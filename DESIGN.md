---
name: Kindle2Obsidian
description: Convert Kindle highlights to Obsidian-ready markdown with YAML frontmatter and wikilinks.
---

# Technical Architecture

## Overview
Kindle2Obsidian is a **Python CLI tool** that parses `My Clippings.txt` and generates Obsidian-ready markdown files.

## Components

### 1. Parser (`parse_clippings`)
- **Input**: `My Clippings.txt` (Kindle's highlight file).
- **Output**: Structured data (title, author, highlight).
- **Logic**:
  - Split entries by `==========`.
  - Extract metadata using regex.
  - Skip metadata lines (e.g., `- Your Highlight on page 123`).

### 2. Markdown Generator (`generate_markdown`)
- **Input**: Structured data from `parse_clippings`.
- **Output**: Obsidian-ready markdown with YAML frontmatter.
- **Logic**:
  - YAML frontmatter: `title`, `author`, `date`.
  - Highlight content as markdown blockquotes.

### 3. CLI (`argparse`)
- **Arguments**:
  - `--input`: Path to `My Clippings.txt`.
  - `--output`: Output directory for markdown files.

## Dependencies
- **Python 3.8+**: Built-in libraries (`argparse`, `re`, `pathlib`).
- **No External Dependencies**: Lightweight and portable.

## Example Workflow

```mermaid
flowchart TD
    A[My Clippings.txt] --> B[Parser]
    B --> C[Structured Data]
    C --> D[Markdown Generator]
    D --> E[Obsidian Markdown Files]
```

## License
MIT