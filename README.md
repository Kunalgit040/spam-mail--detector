# Spam Mail Detector

A Naive Bayes spam classifier (`CountVectorizer` + `MultinomialNB`, scikit-learn) trained on the
classic SMS Spam Collection dataset (~5,500 messages, ~98% test accuracy), served as a small
Flask web app.

## Project structure

```
spam-detector/
├── app.py              # Flask app (web UI + JSON API)
├── train_model.py       # Trains the model from spam.csv, saves model.pkl
├── model.pkl            # Pre-trained model (committed, so the app loads instantly)
├── spam.csv              # Training data
├── requirements.txt
├── render.yaml           # Render Blueprint config
├── templates/
│   └── index.html
└── static/
```

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# (optional) retrain the model
python train_model.py

python app.py
```

Visit http://127.0.0.1:5000

## JSON API

```bash
curl -X POST http://127.0.0.1:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"email": "Congratulations! You have WON a free prize"}'
```

```json
{ "spam": true, "label": "SPAM EMAIL" }
```

## Deploy

See deployment steps in the accompanying guide — push this folder to GitHub, then create a
new Web Service on [Render](https://render.com) pointing at the repo. Render will pick up
`render.yaml` automatically, or you can set:

- **Build command:** `pip install -r requirements.txt`
- **Start command:** `gunicorn app:app`
