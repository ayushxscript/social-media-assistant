import io

import pandas as pd
from fastapi import APIRouter, File, HTTPException, UploadFile

from app.config import EVALUATION_PATH, MAX_COMMENTS, MAX_CSV_MB
from app.database import repository
from app.modules.sentiment_analysis.predict import (
    ModelNotTrainedError,
    predict_comments,
    summarize,
)
from app.modules.sentiment_analysis.schemas import SentimentRequest, SentimentResponse

router = APIRouter()


def run_analysis(comments, source):
    """Predict, summarize, save and build the response."""
    try:
        results = predict_comments(comments)
    except ModelNotTrainedError as error:
        raise HTTPException(status_code=503, detail=str(error))

    if not results:
        raise HTTPException(status_code=400, detail="There are no comments to analyze.")

    counts, observation = summarize(results)
    run_id = repository.save_sentiment_run(source, results, counts, observation)
    return SentimentResponse(
        run_id=run_id, total=len(results), positive=counts["Positive"],
        negative=counts["Negative"], neutral=counts["Neutral"],
        observation=observation, results=results,
    )


@router.post("/analyze", response_model=SentimentResponse)
def analyze(request: SentimentRequest):
    return run_analysis(request.comments, "pasted")


@router.post("/analyze-csv", response_model=SentimentResponse)
async def analyze_csv(file: UploadFile = File(...)):
    # 1. file type
    if not (file.filename or "").lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Please upload a .csv file.")

    # 2. file size
    content = await file.read()
    if len(content) > MAX_CSV_MB * 1024 * 1024:
        raise HTTPException(status_code=413, detail=f"The file is bigger than {MAX_CSV_MB} MB.")

    # 3. readable CSV with a 'comment' column
    try:
        df = pd.read_csv(io.BytesIO(content))
    except Exception:
        raise HTTPException(status_code=400, detail="Could not read the CSV file.")
    if "comment" not in df.columns:
        raise HTTPException(status_code=400, detail="The CSV must have a column named 'comment'.")

    # 4. remove empty rows
    comments = df["comment"].dropna().astype(str).str.strip()
    comments = [c[:1000] for c in comments if c]
    if not comments:
        raise HTTPException(status_code=400, detail="The 'comment' column has no text.")
    if len(comments) > MAX_COMMENTS:
        raise HTTPException(status_code=400, detail=f"Please upload at most {MAX_COMMENTS} comments.")

    return run_analysis(comments, "csv")


@router.get("/evaluation")
def evaluation():
    if not EVALUATION_PATH.exists():
        raise HTTPException(status_code=404, detail="No evaluation report yet. Train the model first.")
    return {"report": EVALUATION_PATH.read_text(encoding="utf-8")}
