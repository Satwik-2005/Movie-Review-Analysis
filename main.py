import numpy as np
import tensorflow as tf

from tensorflow.keras.datasets import imdb  #type: ignore
from tensorflow.keras.preprocessing import sequence  #type: ignore
from tensorflow.keras.models import load_model  #type: ignore

## load the datasets
word_index = imdb.get_word_index()
reverse_word_index = {value: key for key, value in word_index.items()}

## load the pretrained model with relu activation
model = load_model('simple_model_rnn.h5')

## step 2 Helper functions
# function to decode reviews

def decode_reviews(encoded_review):
    return ' '.join([reverse_word_index.get(i - 3, "?") for i in encoded_review])

# function to process user request

def preprocess_text(text):
    words = text.lower().split()
    encoded_review = [word_index.get(word, 2) + 3 for word in words]
    padded_review = sequence.pad_sequences([encoded_review], maxlen=500)
    return padded_review

## step 3: prediction function
## prediction function

def predict_sentiment(review):
    preprocessed_input = preprocess_text(review)

    prediction = model.predict(preprocessed_input)

    sentiment = 'positive' if prediction[0][0] > 0.5 else 'Negative'

    return sentiment, prediction[0][0]

## streamlit app
import streamlit as st

st.title('IMDB Movie review sentiment Analysis')
st.write('Enter movie review to classify it as positive or negative.')

#user input
user_input = st.text_area('Movie Review')

if st.button('Classify'):
    preprocessed_input = preprocess_text(user_input)
    ## make prediction
    prediction_model = model.predict(preprocessed_input)
    sentiment = 'Positive' if prediction_model[0][0] > 0.5 else 'Negative'

    ## display the result
    st.write(f'Sentiment: {sentiment}')
    st.write(f'Prediction Score: {prediction_model[0][0]}')
else:
    st.write('Please enter a movie review')