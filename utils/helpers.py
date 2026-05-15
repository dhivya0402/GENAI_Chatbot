# utils/helpers.py

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


def build_context(docs):
    return "\n\n".join(doc.page_content for doc in docs)


def clean_text(text):
    return text.replace("\n", " ").strip()


def validate_input(user_input):
    return user_input is not None and user_input.strip() != ""


def print_chunks(docs):
    for i, doc in enumerate(docs):
        print(f"Chunk {i}:\n{doc.page_content}\n")