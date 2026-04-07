import pdfplumber

chunks = []

def load_pdf(file_path):
    global chunks
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            content = page.extract_text()
            if content:
                text += content

    # split into chunks
    chunks = [text[i:i+500] for i in range(0, len(text), 500)]

    print("✅ PDF loaded")
    print("Chunks:", len(chunks))


def retrieve_relevant(query):
    global chunks

    if not chunks:
        return ""

    results = []

    for chunk in chunks:
        if any(word.lower() in chunk.lower() for word in query.split()):
            results.append(chunk)

    # fallback
    if not results:
        results = chunks[:2]

    return "\n".join(results[:3])