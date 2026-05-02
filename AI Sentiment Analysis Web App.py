import streamlit as st
from textblob import TextBlob

# Page title
st.title("AI Sentiment Analysis App")

# User input
text = st.text_area("Enter your text")

# Button
if st.button("Analyze"):

    if text != "":

        # Analyze sentiment
        analysis = TextBlob(text)

        # Get polarity
        score = analysis.sentiment.polarity

        # Positive
        if score > 0:
            st.success("Positive Sentiment")
            st.write("Polarity Score:", score)

        # Negative
        elif score < 0:
            st.error("Negative Sentiment")
            st.write("Polarity Score:", score)

        # Neutral
        else:
            st.info("Neutral Sentiment")
            st.write("Polarity Score:", score)

    else:
        st.warning("Please enter some text")