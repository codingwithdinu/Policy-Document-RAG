import pytest

from app.services.chunker import chunk_text


def test_chunk_text_preserves_pdf_page_markers():
    chunks = chunk_text("[Page 1]\n" + "alpha " * 500 + "\n\n[Page 2]\n" + "beta " * 20)
    assert chunks
    assert all(chunk.startswith("[Page 1]") for chunk in chunks[:-1])
    assert chunks[-1].startswith("[Page 2]")


def test_chunk_text_validates_parameters():
    with pytest.raises(ValueError):
        chunk_text("hello", chunk_size=10, overlap=10)


def test_chunk_text_empty_text():
    assert chunk_text("") == []
