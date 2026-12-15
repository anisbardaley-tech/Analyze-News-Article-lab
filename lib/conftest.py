import os
import sys

import pytest

# Make the project importable so tests can `import pythonAssessment`
# The module lives in lib/, so add both lib/ and the project root to sys.path.
LIB_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(LIB_DIR, ".."))
for p in (LIB_DIR, PROJECT_ROOT):
    if p not in sys.path:
        sys.path.insert(0, p)


SAMPLE_ARTICLE = (
    "Local officials announced a new transit plan on Monday. The plan adds three bus routes.\n\n"
    "Residents welcomed the news. Some remain skeptical!\n\n"
    "The full budget will be released next week?"
)


@pytest.fixture
def sample_article():
    """A short, multi-paragraph article with known counts."""
    return SAMPLE_ARTICLE


@pytest.fixture
def article_file(tmp_path, sample_article):
    """Write the sample article to a temporary .txt file and return its path."""
    path = tmp_path / "article.txt"
    path.write_text(sample_article, encoding="utf-8")
    return str(path)