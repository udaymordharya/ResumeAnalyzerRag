from app.services.pdf_service import load_pdf
from app.services.chunk_service import split_docs
from app.services.vector_store import create_vector_store

from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

from langchain_community.llms import Ollama
from app.utils.text_utils import clean_text


def build_pipeline(file_path):

    # 1. Load PDF
    docs = load_pdf(file_path)

    # 2. Split into chunks
    for doc in docs:
      doc.page_content = clean_text(doc.page_content)

    chunks = split_docs(docs)
    
    # 3. Create vector DB
    vectorstore = create_vector_store(chunks)

    # 4. Retriever
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    # 5. LLM (model)
    llm = Ollama(model="mistral")

    # 6. Prompt (IMPORTANT)
    template = """
    You are a professional resume reviewer.

    Use ONLY the given context to answer.

    Context:
    {context}

    Question:
    {question}

    STRICT RULES:
    - Do NOT repeat points
    - Do NOT generate random text
    - Keep answer clean and structured
    - Max 5 bullet points per section

    Format:

   Strengths:
   - ...

   Weaknesses:
   - ...

   Suggestions:
   - ...
   """

    PROMPT = PromptTemplate(
        template=template,
        input_variables=["context", "question"]
    )

    # 7. RAG Chain
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type_kwargs={"prompt": PROMPT}
    )

    return qa_chain