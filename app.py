import streamlit as st
import pickle
from string import punctuation
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
from nltk.corpus import stopwords

ps = PorterStemmer()

tfidf=pickle.load(open('vectorizer.pkl','rb'))
model =pickle.load(open('model.pkl','rb'))

st.title("Email/SMS spam classifier")

input_text = st.text_input("Enter the message")


def transform_text(text):
    text = text.lower()
    text = word_tokenize(text)
    y = []
    for i in text:
        if i.isalnum():
            y.append(i)
    text = y[:]
    y.clear()
    specs = stopwords.words('english') + list(punctuation)
    for i in text:
        if i not in specs:
            y.append(i)
    text = y[:]
    y.clear()
    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)

# 1. preprocessing of text
transformed_text = transform_text(input_text)
# 2. vectorize
vectorized_text = tfidf.transform([transformed_text])
# 3. predict
result=model.predict(vectorized_text)[0]
# 4. display
if result==1:
    st.header("Spam ")
else:
    st.header("Not Spam ")

import streamlit as st
import pickle
from string import punctuation
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
from nltk.corpus import stopwords

ps = PorterStemmer()

tfidf=pickle.load(open('vectorizer.pkl','rb'))
model =pickle.load(open('model.pkl','rb'))

st.title("Email/SMS spam classifier")

input_text = st.text_input("Enter the message")


def transform_text(text):
    text = text.lower()
    text = word_tokenize(text)
    y = []
    for i in text:
        if i.isalnum():
            y.append(i)
    text = y[:]
    y.clear()
    specs = stopwords.words('english') + list(punctuation)
    for i in text:
        if i not in specs:
            y.append(i)
    text = y[:]
    y.clear()
    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)

# 1. preprocessing of text
transformed_text = transform_text(input_text)
# 2. vectorize
vectorized_text = tfidf.transform([transformed_text])
# 3. predict
result=model.predict(vectorized_text)[0]
# 4. display
if result==1:
    st.header("Spam ")
else:
    st.header("Not Spam ")

