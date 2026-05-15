#!/usr/bin/env python3
"""
Kindle2Obsidian: Convert Kindle highlights to Obsidian-ready markdown.
"""

import re
import argparse
from pathlib import Path
from datetime import datetime


def parse_clippings(file_path: str) -> list:
    """Parse My Clippings.txt into structured data."""
    with open(file_path, 'r', encoding='utf-8-sig') as f:
        content = f.read()
    
    # Split entries by "=========="
    entries = content.split('==========')
    parsed = []
    
    for entry in entries:
        lines = [line.strip() for line in entry.strip().split('\n') if line.strip()]
        if len(lines) < 2:
            continue
        
        # Extract metadata (title and author)
        title_author = lines[0].strip()
        # Handle Kindle's "Title (Author)" format
        match = re.match(r'^(.*?)\s*\((.*?)\)$', title_author)
        if not match:
            # Fallback: assume title only
            title = title_author
            author = "Unknown"
        else:
            title, author = match.groups()
        
        # Extract highlight (skip metadata line and empty lines)
        highlight_lines = []
        for line in lines[1:]:
            if re.match(r'^-\sYour (Highlight|Note|Bookmark)', line):
                continue
            highlight_lines.append(line)
        
        highlight = '\n'.join(highlight_lines).strip()
        if not highlight:
            continue
        
        parsed.append({
            'title': title.strip(),
            'author': author.strip() if author else 'Unknown',
            'highlight': highlight
        })
    
    return parsed


def generate_markdown(entry: dict, output_dir: str) -> None:
    """Generate Obsidian-ready markdown with YAML frontmatter."""
    output_path = Path(output_dir) / f"{entry['title']}.md"
    
    # YAML frontmatter
    frontmatter = f"""---
title: {entry['title']}
author: {entry['author']}
date: {datetime.now().strftime('%Y-%m-%d')}
---

## Highlights
{entry['highlight']}
"""
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(frontmatter)


def main():
    parser = argparse.ArgumentParser(description='Convert Kindle highlights to Obsidian markdown.')
    parser.add_argument('--input', required=True, help='Path to My Clippings.txt')
    parser.add_argument('--output', required=True, help='Output directory for markdown files')
    args = parser.parse_args()
    
    entries = parse_clippings(args.input)
    Path(args.output).mkdir(parents=True, exist_ok=True)
    
    for entry in entries:
        generate_markdown(entry, args.output)
    
    print(f"Generated {len(entries)} markdown files in {args.output}")


if __name__ == '__main__':
    main()