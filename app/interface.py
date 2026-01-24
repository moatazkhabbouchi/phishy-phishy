import time
import streamlit as st
import pandas as pd
import pickle
from parser import LinkParser
from llm import url_analysis
import logging



logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s') 

st.set_page_config(layout="wide")
st.title("Phishing Website Detection")
st.write("This application detects whether a website is phishing or legitimate based on its URL features.")

col1, col2 = st.columns(2)

logging.info("Application started.")

with col1:
    with st.form("url_features_form"):
        url = st.text_input("Enter the website URL:")
        submitted = st.form_submit_button("Analyze URL")

if submitted:
    if url:
        logging.info(f"URL submitted for analysis: {url}")
        parser = LinkParser(url)

        if not parser.isValidUrl():
            st.error("❌ The URL provided is not valid")
            logging.warning("Invalid URL format.")
            st.stop()

        input_features = parser.createInput()

        with col1:

            # rand forest
            with st.container(border = True):
                st.subheader("🌳 Random Forest Prediction:")

                model = pickle.load(open("app/models/random_forest.pkl", "rb"))
                X = pd.DataFrame([input_features], columns=model.feature_names_in_)
                prediction = model.predict(X)[0]

                with st.spinner("Analyzing the URL..."):
                    time.sleep(2)

                if prediction == "phishing":
                    st.error("⚠️ The website is predicted to be a Phishing site.")

                else:
                    st.success("✅ The website is predicted to be a Legitimate site.")


                logging.info(f"Prediction result: {prediction}")

            # xgboost
            with st.container(border = True):
                st.subheader("⚡XGBoost Prediction:")

                model = pickle.load(open("app/models/xgboost_model.pkl", "rb"))
                X = pd.DataFrame([input_features], columns=model.feature_names_in_)
                prediction = model.predict(X)[0]

                with st.spinner("Analyzing the URL..."):
                    time.sleep(2)
                if prediction == 1:
                    st.error("⚠️ The website is predicted to be a Phishing site.")
                else:
                    st.success("✅ The website is predicted to be a Legitimate site.")

                logging.info(f"Prediction result: {prediction}")


            # logistic regression
            with st.container(border = True):
                st.subheader("📉 Logistic Regression Prediction:")

                model = pickle.load(open("app/models/logistic_regression.pkl", "rb"))
                X = pd.DataFrame([input_features], columns=model.feature_names_in_)
                prediction = model.predict(X)[0]

                with st.spinner("Analyzing the URL..."):
                    time.sleep(2)
                if prediction == 1:
                    st.error("⚠️ The website is predicted to be a Phishing site.")
                else:
                    st.success("✅ The website is predicted to be a Legitimate site.")

                logging.info(f"Prediction result: {prediction}")

        with col2:
            with st.container(border = True):
                st.subheader("🤖 Detailed LLM Analysis:")
                with st.spinner("Analyzing the URL..."):
                    time.sleep(2)
                llm_result = url_analysis(url)
                st.write(llm_result)
                logging.info("LLM analysis completed.")

    else:
        st.warning("Please enter a valid URL.")