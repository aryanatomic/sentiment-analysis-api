# Sentiment Analysis API

NLP sentiment classifier for reviews/support tickets: TF-IDF + Logistic Regression, metrics, Streamlit demo. Real use: brands monitor customer feedback automatically.

## Architecture
```
User -> Streamlit app.py -> sentiment_core.py (tested core logic) -> result/charts/score
```

## Setup
```bash
pip install -r requirements.txt
streamlit run app.py
python tests/test_project.py
```
Deploy free on Streamlit Cloud: connect repo, main file app.py.

## Limitations
Demo data realistic but synthetic; swap real dataset same schema. Add auth/DB/monitoring for production.

## Interview pitch
I built an NLP sentiment classifier using TF-IDF and Logistic Regression, evaluated with accuracy/precision/recall/F1 on held-out data, deployed in Streamlit, with Naive Bayes fallback.

## Author
Aryan, B.Tech CSE (AI/ML) MRIIRS, github.com/aryanatomic
