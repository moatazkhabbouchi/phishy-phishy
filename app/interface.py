import streamlit as st
import pickle
from parser import LinkParser
import re

st.title("Phishing Website Detection")
st.write("This application detects whether a website is phishing or legitimate based on its URL features.")

with st.form("url_features_form"):
    url = st.text_input("Enter the website URL:")
    submitted = st.form_submit_button("Analyze URL")

    if submitted:
        if url:
            parser = LinkParser(url)
            input_features = parser.createInput()

            model = pickle.load(open("phishing_model.pkl", "rb"))
            prediction = model.predict([input_features])[0]

            if prediction == "phishing":
                st.error("The website is predicted to be a Phishing site.")
            else:
                st.success("The website is predicted to be a Legitimate site.")
        else:
            st.warning("Please enter a valid URL.")