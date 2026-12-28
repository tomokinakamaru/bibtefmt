from io import StringIO

from bibtefmt import api, bibtex, checker


def test_format_preserves_entries_with_the_same_fixed_key(tmp_path, monkeypatch):
    source = "@misc{_same,title={First}}\n@misc{_same,title={Second}}\n"
    path = tmp_path / "refs.bib"
    path.write_text(source)
    warnings = StringIO()
    monkeypatch.setattr(checker, "stderr", warnings)

    api.format([str(path)])

    formatted = path.read_text()
    assert bibtex.parse(formatted) == bibtex.parse(source)
    assert warnings.getvalue() == 'duplicate entry "_same"\n'

    api.format([str(path)])
    assert path.read_text() == formatted
