import re


def chunk_text(text: str, chunk_size: int = 450, overlap: int = 70):
    """Split text into word chunks while keeping PDF page markers attached."""
    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("chunk_size must be positive and overlap smaller than chunk_size")

    pages = re.split(r"(?=\[Page \d+\])", text)
    chunks = []
    step = chunk_size - overlap
    for page_text in pages:
        page_text = page_text.strip()
        if not page_text:
            continue
        match = re.match(r"^\[Page (\d+)\]\s*", page_text)
        marker = match.group(0).strip() if match else ""
        content = page_text[match.end():] if match else page_text
        words = content.split()
        for start in range(0, len(words), step):
            passage = " ".join(words[start:start + chunk_size]).strip()
            if passage:
                chunks.append(f"{marker}\n{passage}".strip() if marker else passage)
    return chunks
