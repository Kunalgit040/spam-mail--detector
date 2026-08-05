# 📧 Spam Mail Detector

A Machine Learning web application that detects whether an email or SMS message is **Spam** or **Not Spam** using the **Multinomial Naive Bayes** algorithm.

The project is built with **Python**, **Flask**, and **Scikit-learn**, and is deployed online using **Render**.

---

## 🚀 Live Demo

🔗 https://spam-mail-detector-j02s.onrender.com

---

## 💻 GitHub Repository

🔗 https://github.com/Kunalgit040/spam-mail--detector

---


---

## ✅ Not Spam Detection

> *(Add screenshot here)*

```markdown
![Not Spam Prediction](screenshots/not_spam_prediction.png)
```

---

# ✨ Features

- Detects Spam and Not Spam messages instantly
- Built using **Multinomial Naive Bayes**
- Text preprocessing using **CountVectorizer**
- Interactive Flask web application
- REST API for predictions
- Responsive and clean user interface
- Deployed online using Render
- Easy to run locally

---

# 🛠️ Tech Stack

### Programming Language

- Python

### Machine Learning

- Scikit-learn
- Multinomial Naive Bayes
- CountVectorizer

### Backend

- Flask

### Frontend

- HTML5
- CSS3

### Deployment

- Render

### Version Control

- Git
- GitHub

---

# 📂 Project Structure

```
spam-detector/
│
├── app.py                 # Flask application
├── train_model.py         # Model training script
├── model.pkl             # Trained ML model
├── spam.csv              # Dataset
├── requirements.txt
├── render.yaml
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── screenshots/
    ├── home.png
    ├── spam_prediction.png
    └── not_spam_prediction.png
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Kunalgit040/spam-mail--detector.git
```

Move into the project

```bash
cd spam-detector
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

# 🤖 Machine Learning Model

| Property | Value |
|----------|-------|
| Algorithm | Multinomial Naive Bayes |
| Text Vectorizer | CountVectorizer |
| Dataset | SMS Spam Collection Dataset |
| Library | Scikit-learn |
| Model File | model.pkl |

---

# 🌐 API Endpoint

### POST `/predict`

Request

```json
{
  "email": "Congratulations! You have won a free prize."
}
```

Response

```json
{
  "spam": true,
  "label": "SPAM EMAIL"
}
```

---

# 📊 Dataset

This project uses the **SMS Spam Collection Dataset**, containing approximately **5,500 labeled SMS messages** classified as **Spam** or **Ham (Not Spam)**.

---

# 🚀 Deployment

The application is deployed on **Render**.

Build Command

```bash
pip install -r requirements.txt
```

Start Command

```bash
gunicorn app:app
```

---

# 🔮 Future Improvements

- Compare multiple Machine Learning algorithms
- Add TF-IDF Vectorizer
- Show prediction confidence score
- Support email file uploads
- Maintain prediction history
- Improve mobile responsiveness
- Docker support
- CI/CD with GitHub Actions

---

# 👨‍💻 Author

**Kunal Das**

GitHub: https://github.com/Kunalgit040

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
