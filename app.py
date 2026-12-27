import streamlit as st
from sentiment_core import predict_sentiment,METRICS
st.title('Sentiment Analysis')
st.json(METRICS)
t=st.text_area('Review','I love this amazing product!')
if st.button('Analyze'): st.json(predict_sentiment(t))
