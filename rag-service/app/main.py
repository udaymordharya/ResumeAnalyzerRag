from fastapi import FastAPI, UploadFile, File
import shutil
import os
import re

from app.rag.pipeline import build_pipeline
from app.services.pdf_service import load_pdf
from app.services.ats_service import calculate_ats_score
from app.utils.text_utils import clean_text

app = FastAPI()

qa_chain = None
os.makedirs("data", exist_ok=True)



@app.post("/process")
async def process(file: UploadFile = File(...)):
    global qa_chain

    filename = file.filename.replace(" ", "_")
    path = os.path.join(os.getcwd(), "data", filename)

    # Save file
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    print("Saved file at:", path)

    # Load PDF
    docs = load_pdf(path)

    # Extract text
    raw_text = " ".join([doc.page_content for doc in docs])

    # Clean text
    text = clean_text(raw_text)

    print("\n--- CLEAN TEXT PREVIEW ---")
    print(text[:300])
    print("\n--------------------------")

    # ATS score
    score = calculate_ats_score(text)

    # Build RAG pipeline
    qa_chain = build_pipeline(path)

    return {
        "message": "Processed",
        "ats_score": score
    }


@app.get("/ask")
def ask(query: str):
    global qa_chain

    if not qa_chain:
        return {"error": "Upload resume first"}

    result = qa_chain.invoke({"query": query})

    answer = result.get("result") or result.get("output_text") or str(result)

    return {"answer": answer}


@app.get("/analyze")
def analyze():
    global qa_chain

    if not qa_chain:
        return {"error": "Upload resume first"}

    query = """
    Analyze this resume fully and provide:

    - Overall summary
    - Key strengths
    - Weaknesses
    - Missing skills
    - Suggestions
    """

    result = qa_chain.invoke({"query": query})

    analysis = result.get("result") or result.get("output_text") or str(result)

    return {"analysis": analysis}



@app.post("/job-match")
async def job_match(job_desc: str):
    global qa_chain

    if not qa_chain:
        return {"error": "Upload resume first"}

    query = f"""
    Compare this resume with the job description.

    Job Description:
    {job_desc}

    Return:
    - Match percentage
    - Matching skills
    - Missing skills
    - Final recommendation
    """

    result = qa_chain.invoke({"query": query})

    analysis = result.get("result") or result.get("output_text") or str(result)

    return {"analysis": analysis}