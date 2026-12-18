# AI Social Media Marketing Assistant

An app that helps a business plan its social media. It only gives suggestions for a person to review. It never posts anything online.

## What it does

1. **Content Calendar:** the user enters business details, platform, goal and dates. Gemini makes a day-by-day posting plan.
2. **Caption and Hashtag Generator:** the user picks a topic and a tone. Gemini writes caption options with hashtags.
3. **Sentiment Analysis:** the user pastes comments or uploads a CSV. A trained model labels each comment Positive, Negative or Neutral.
4. **History:** every result is saved in a database and can be viewed again.

## Tools

- Python, pandas
- Gemini API (calendar and captions)
- scikit-learn: TF-IDF and Logistic Regression (sentiment)
- FastAPI (backend)
- Streamlit (dashboard)
- SQLite and SQLAlchemy (history)
- Pytest (tests)

## How to run

1. Make a virtual environment and install the packages:
   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and add your own Gemini API key:
   ```
   GEMINI_API_KEY=your_key_here
   GEMINI_MODEL=gemini-3.5-flash-lite
   ```
   The `.env` file is private and is not uploaded to GitHub.
3. Train the sentiment model (once):
   ```
   python -m app.modules.sentiment_analysis.train
   ```
4. Start the API in one terminal:
   ```
   uvicorn app.main:app --reload
   ```
   Test page: http://127.0.0.1:8000/docs
5. Start the dashboard in a second terminal:
   ```
   streamlit run app/dashboard/Home.py
   ```
   Dashboard: http://localhost:8501

## API routes

- `POST /calendar/generate`
- `POST /captions/generate`
- `POST /sentiment/predict`
- `GET /history`

## Tests

```
python -m pytest -q
```

The tests use a fake Gemini, so they run fast and do not use the API quota. They cover input checks, clear error messages when Gemini fails, and the sentiment labels.

## Sentiment model results

- Data: 360 comments (120 Positive, 120 Negative, 120 Neutral). 80% for training and 20% (72 comments) for testing.
- Test set: precision, recall and F1 are all 1.000, and the confusion matrix has no mistakes. The full report is in `artifacts/sentiment_evaluation.txt`.
- **This result is not realistic.** The dataset is small and very similar, so the model memorised its patterns.
- On 8 new comments written by hand, it got 6 right and 2 wrong. For example, "Absolutely terrible, I will never come back" was labelled Positive. Its confidence scores were low (0.40 to 0.61).
- To improve it, train on a bigger, real labelled dataset.

## Limits and safety

- The API key is only in `.env`, never in the code or on GitHub.
- The app checks the input and shows a clear error message if Gemini fails. Gemini calls are retried when the service is busy.
- Gemini can make mistakes, so a person must review every calendar and caption before posting.