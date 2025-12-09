def retrieve_relevant_chunks(pdf_doc, question, top_k=5):
    return list(pdf_doc.pdf.chunks.all()[:top_k])


def build_prompt(chunks, question):
    context = "\n\n".join([c.text for c in chunks])

    return f"""
Document content:
{context}

User question:
{question}

Reply based only on the document.
"""


def ask_llm(prompt):
    return "This is a placeholder reply. AI is disabled because no API key is set."
