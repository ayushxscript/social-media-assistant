from typing import List

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.database.repository import save_history
from app.modules.sentiment_analysis.predict import (
    ModelNotTrainedError,
    predict_comments,
    summarize,
)

router = APIRouter(prefix="/sentiment", tags=["Sentiment Analysis"])


class SentimentRequest(BaseModel):
    comments: List[str]


@router.post("/predict")
def predict(request: SentimentRequest):
    if len(request.comments) > 1000:
        raise HTTPException(status_code=422, detail="Please send 1000 comments or fewer.")

    try:
        results = predict_comments(request.comments)
    except ModelNotTrainedError as error:
        raise HTTPException(status_code=503, detail=str(error))

    if not results:
        raise HTTPException(status_code=422, detail="Please send at least one comment.")

    counts, observation = summarize(results)
    output = {"results": results, "counts": counts, "observation": observation}
    save_history("sentiment", {"comment_count": len(results)}, output)
    return output