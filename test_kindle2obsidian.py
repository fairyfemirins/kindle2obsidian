import pytest
from kindle2obsidian import parse_clippings, generate_markdown
from pathlib import Path
import tempfile
import shutil


@pytest.fixture
def sample_clippings():
    return """Sample Book (Author Name)
- Your Highlight on page 123 | Location 1234-1235 | Added on Friday, May 15, 2026 5:02:03 PM

This is a sample highlight.
==========
Another Book (Another Author)
- Your Highlight on page 456 | Location 4567-4568 | Added on Saturday, May 16, 2026 6:03:04 PM

This is another highlight.
=========="""


def test_parse_clippings(sample_clippings):
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
        f.write(sample_clippings)
        f.flush()
        
        entries = parse_clippings(f.name)
        assert len(entries) == 2
        assert entries[0]['title'] == "Sample Book"
        assert entries[0]['author'] == "Author Name"
        assert entries[0]['highlight'] == "This is a sample highlight."
        assert entries[1]['title'] == "Another Book"
        assert entries[1]['author'] == "Another Author"
        
        Path(f.name).unlink()


def test_generate_markdown(sample_clippings):
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
        f.write(sample_clippings)
        f.flush()
        
        entries = parse_clippings(f.name)
        output_dir = tempfile.mkdtemp()
        
        generate_markdown(entries[0], output_dir)
        output_file = Path(output_dir) / "Sample Book.md"
        assert output_file.exists()
        
        content = output_file.read_text()
        assert "title: Sample Book" in content
        assert "author: Author Name" in content
        assert "This is a sample highlight." in content
        
        Path(f.name).unlink()
        shutil.rmtree(output_dir)