# AI-Powered Social Media Marketing Assistant

A small prototype with three modules:

1. **Content Calendar Generator** (Gemini)
2. **Caption & Hashtag Generator** (Gemini)
3. **Sentiment Analysis** (TF-IDF + Logistic Regression, scikit-learn)

Backend: FastAPI. Dashboard: Streamlit. Database: SQLite. The app never posts anything. It only gives suggestions that a person must review.

## Setup (Windows, PowerShell)

1. `python -m venv .venv`
2. `.venv\Scripts\Activate.ps1`
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and put your real key in it:
   - `GEMINI_API_KEY` : free key from https://aistudio.google.com/apikey
   - `GEMINI_MODEL` : a current Gemini Flash model name (default `gemini-3.6-flash`). If you see "model not found", use the name shown in Google AI Studio.
5. Never upload `.env` to GitHub.

## Train the sentiment model

`python run.py train`

This reads `data/raw/sentiment.csv` (columns `comment`, `label`), trains the model, saves it to `artifacts/sentiment_model.joblib` and writes the evaluation to `artifacts/sentiment_evaluation.txt`.

## Run the app (two terminals)

1. Terminal 1: `python run.py api` (API at http://127.0.0.1:8000, docs at /docs)
2. Terminal 2: `python run.py dashboard` (dashboard opens in the browser)

## Run the tests

`python run.py test` (the Gemini calls are replaced by fake answers in the tests)

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/calendar/generate | Generate a content calendar |
| PUT | /api/calendar/{id} | Save an edited calendar |
| POST | /api/captions/generate | Generate caption and hashtag drafts |
| PUT | /api/captions/{id} | Save an edited caption (approve it) |
| POST | /api/sentiment/analyze | Analyze a list of comments |
| POST | /api/sentiment/analyze-csv | Analyze a CSV with a `comment` column |
| GET | /api/sentiment/evaluation | Model evaluation report |
| GET | /api/history/calendars | Saved calendars |
| GET | /api/history/captions | Saved caption drafts |
| GET | /api/history/sentiment | Previous sentiment runs |
| GET | /api/history/sentiment/{run_id} | Comments of one run |
| POST / GET | /api/profile | Save / load the business profile |

## Sentiment model: evaluation notes (please read)

The file `data/raw/sentiment.csv` that comes with this project is a **small SAMPLE dataset (360 comments) written for the demo and the tests**. Many comments share sentences, so the test score in `artifacts/sentiment_evaluation.txt` (1.00) is **not a real measure of quality**. On new hand-written comments the model is right most of the time, but it is unsure (confidence about 0.4 to 0.7) and it misreads sarcasm.

For real use: replace `data/raw/sentiment.csv` with a properly labelled dataset (for example a public covid tweets dataset with Positive, Negative and Neutral labels, columns renamed to `comment` and `label`), run `python run.py train` again and report the new precision, recall, F1 and confusion matrix.

## Limitations

- Generated calendars and captions can be generic or wrong. Check every fact before posting.
- Hashtags and ideas are suggestions, not a promise of reach.
- Sentiment models can fail on sarcasm, slang and mixed-language comments.
- Comments are saved in the local database. Do not upload personal data unless it is allowed.
- No publishing, scheduling, OAuth or live trend research in this version.
- The prompts tell Gemini not to invent offers or facts and not to give medical advice, but the output still needs a human review (especially for health topics).
