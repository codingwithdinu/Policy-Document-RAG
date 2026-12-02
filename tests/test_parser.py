from app.services.parser import extract_text


def test_txt_extraction(tmp_path):
    source = tmp_path / "policy.txt"
    source.write_text("Coverage begins after the waiting period.", encoding="utf-8")
    assert extract_text(str(source)) == "Coverage begins after the waiting period."


def test_unsupported_file_type(tmp_path):
    source = tmp_path / "policy.csv"
    source.write_text("a,b", encoding="utf-8")
    try:
        extract_text(str(source))
    except ValueError as exc:
        assert "Unsupported file type" in str(exc)
    else:
        raise AssertionError("Expected unsupported file error")
