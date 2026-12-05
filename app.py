
import streamlit as st  # type: ignore[import-not-found]
import joblib

model = joblib.load("model/phishing_model.pkl")

st.set_page_config(
    page_title="Phishing Email Detector",
    page_icon="🛡️"
)

st.title("🛡️ Phishing Email Detection")
st.write("Machine Learning Based Email Security System")

st.info("Paste an email message below to check it.")

email = st.text_area("Enter Email Text", height=180)

if st.button("Detect Email"):
    if email.strip():
        prediction = model.predict([email])[0]
        scores = model.predict_proba([email])[0]
        classes = model.classes_

        if prediction == "phishing":
            st.error("⚠️ PHISHING EMAIL DETECTED!")
        else:
            st.success("✅ LEGITIMATE EMAIL")

        st.subheader("Prediction Scores")
        for label, score in zip(classes, scores):
            st.write(f"{label}: {score * 100:.2f}%")
    else:
        st.warning("Please enter an email first.")

st.caption("Educational project - predictions are not a security guarantee.")
