import pythonAssessment as pa


# --- Analysis functions, using the shared sample article ---

def test_count_specific_word_in_article(sample_article):
    # "the" appears as "The plan", "the news", and "The full budget"
    assert pa.count_specific_word(sample_article, "the") == 3


def test_count_specific_word_missing_from_article(sample_article):
    assert pa.count_specific_word(sample_article, "helicopter") == 0


def test_most_common_word_in_article(sample_article):
    assert pa.identify_most_common_word(sample_article) == "the"


def test_average_word_length_is_float(sample_article):
    result = pa.calculate_average_word_length(sample_article)
    assert isinstance(result, float)
    assert 3 < result < 10


def test_count_paragraphs_in_article(sample_article):
    assert pa.count_paragraphs(sample_article) == 3


def test_count_sentences_in_article(sample_article):
    assert pa.count_sentences(sample_article) == 5


# --- Loading the article from disk ---

def test_load_article_reads_file(article_file, sample_article):
    assert pa.load_article(article_file) == sample_article


def test_load_article_missing_file_raises(tmp_path):
    missing = tmp_path / "does_not_exist.txt"
    try:
        pa.load_article(str(missing))
    except FileNotFoundError:
        pass
    else:
        raise AssertionError("Expected FileNotFoundError")


# --- Interactive input (input() is mocked so no prompts appear) ---

def _mock_inputs(monkeypatch, responses):
    """Replace input() with a sequence of canned responses."""
    answers = iter(responses)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))


def test_get_article_text_from_file(monkeypatch, article_file, sample_article):
    _mock_inputs(monkeypatch, [article_file])
    assert pa.get_article_text() == sample_article


def test_get_article_text_missing_file_returns_empty(monkeypatch, tmp_path, capsys):
    _mock_inputs(monkeypatch, [str(tmp_path / "nope.txt")])
    assert pa.get_article_text() == ""
    assert "File not found." in capsys.readouterr().out


def test_get_article_text_pasted(monkeypatch):
    _mock_inputs(monkeypatch, ["", "Line one.", "Line two.", "END"])
    assert pa.get_article_text() == "Line one.\nLine two."


def test_main_runs_sentence_count_then_quits(monkeypatch, capsys):
    # Paste one sentence, choose option 5 (count sentences), then quit with 0
    _mock_inputs(monkeypatch, ["", "Hello there.", "END", "5", "0"])
    pa.main()
    output = capsys.readouterr().out
    assert "Number of sentences: 1" in output
    assert "Goodbye!" in output


def test_main_exits_on_empty_article(monkeypatch, capsys):
    _mock_inputs(monkeypatch, ["", "END"])
    pa.main()
    assert "No text to analyze. Exiting." in capsys.readouterr().out