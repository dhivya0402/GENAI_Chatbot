from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from config.settings import API_KEY, BASE_URL

def build_rag_chain(retriever):

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    system_prompt = (
        "You are a helpful assistant.\n"
        "Answer ONLY using the context.\n"
        "If not found, say 'Not found in document'.\n\n"
        "{context}"
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}")
    ])

    llm = ChatOpenAI(
        model="us.anthropic.claude-sonnet-4-5-20250929-v1:0",
        temperature=0,
        api_key=API_KEY,
        base_url=BASE_URL,
    )

    chain = (
        {"context": retriever | format_docs, "input": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain