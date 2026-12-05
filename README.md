# Phishing Email Detection Using Python

A beginner-friendly educational cybersecurity project that uses machine learning to classify the text of an email as **phishing** or **legitimate**.

> **Important:** This is a learning demonstration built with a small, hand-written sample dataset. It is not a production email security gateway and cannot guarantee that an email is safe. Never use its result as the only basis for trusting an email.

## Project objective

Phishing messages try to trick people into revealing passwords, OTPs, banking details, or other sensitive information. This project demonstrates how a text-classification model can learn patterns from example email text and classify new text.

## Features

- Train a text classifier from a CSV dataset.
- Convert email text into numerical features using TF-IDF.
- Classify text using Logistic Regression.
- Display model scores for both classes.
- Save the trained model locally with Joblib.
- Run predictions from the terminal.

## Tech stack

- Python 3.9+
- Pandas
- Scikit-learn
- TF-IDF Vectorizer
- Logistic Regression
- Joblib

## Folder structure

```text
Phishing-Email-Detection/
├── dataset/
│   └── emails.csv
├── model/
│   └── phishing_model.pkl     # created after training
├── train_model.py
├── predict.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and execution

### 1. Install Python

Install Python 3.9 or newer from https://www.python.org/downloads/. During Windows installation, select **Add Python to PATH**.

Check the installation:

```bash
python --version
```

### 2. Open the project folder

Open a terminal (Command Prompt, PowerShell, or VS Code terminal) in this project directory.

### 3. Create and activate a virtual environment (recommended)

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Train the model

```bash
python train_model.py
```

The script reads `dataset/emails.csv`, splits the examples into training and test sets, trains the pipeline, prints evaluation metrics, and saves the model to `model/phishing_model.pkl`.

### 6. Predict an email

```bash
python predict.py
```

Paste an email message when prompted. The program prints the predicted class and the model's scores for each class.

## Example test input

```text
URGENT: Your account is locked. Click this link and enter your password to restore access.
```

Illustrative output format:

```text
=== Phishing Email Detection ===
Paste email text: URGENT: Your account is locked...

Prediction: PHISHING
Model score for phishing: <model-dependent score>
Model score for legitimate: <model-dependent score>

Reminder: This is an educational text classifier, not a security guarantee.
```

The exact scores and even predictions depend on the training data and installed scikit-learn version. Do not treat the illustrative label as a guarantee.

## How it works

1. **Dataset:** `emails.csv` contains two columns: `email_text` and `label`. Labels are `phishing` or `legitimate`.
2. **Train/test split:** The examples are split into training and test subsets so that evaluation uses examples not used for fitting.
3. **TF-IDF:** `TfidfVectorizer` turns words and two-word phrases into weighted numeric features. Common but less informative terms receive lower weights.
4. **Logistic Regression:** The classifier learns associations between text features and the two labels.
5. **Evaluation:** Accuracy, precision, recall, F1-score, and a confusion matrix are printed.
6. **Model saving:** Joblib saves the complete preprocessing-and-classification pipeline so predictions use the same text transformation.

## Dataset

The included CSV is a small synthetic teaching dataset created for this repository. It is not a real-world benchmark and is too small to establish reliable detection performance. For a stronger project, replace or extend it with a properly licensed, representative dataset. Remove personal information and keep a separate test set that is not used for model tuning.

## Limitations and responsible use

- The model looks at email text only; it does not inspect sender authentication, headers, attachments, URLs, or domain reputation.
- Attackers can change wording, so unfamiliar or carefully written phishing emails may be missed.
- Legitimate emails can contain urgent wording and may be incorrectly flagged.
- The sample dataset is small and synthetic; its evaluation metrics are not evidence of real-world accuracy.
- Do not paste real confidential emails, passwords, OTPs, or personal information into this demo.
- Test only with text you own or are authorized to analyze. Verify unexpected requests through a known official channel.

## Future improvements

- Add a larger, carefully sourced and licensed dataset.
- Evaluate with cross-validation and a held-out test set.
- Add URL and sender-domain feature analysis (without opening suspicious links).
- Build a Streamlit interface.
- Add explainability showing which words influenced a prediction.
- Track false positives and false negatives.

## GitHub upload

1. Create a new public repository named `Phishing-Email-Detection`.
2. Add this project folder's files.
3. Commit with a message such as `Add phishing email detection ML project`.
4. Include screenshots of the training output and prediction demo in a `screenshots/` folder.
5. Update this README with your own screenshots and measured evaluation results.

## License

Choose and add an open-source license before inviting reuse. If you do not add one, others do not automatically receive permission to reuse the code.
## 🎯 Project Overview

Phishing Email Detection is a machine learning-based application developed using Python. It analyzes email text and predicts whether an email is phishing or legitimate.

## ⚙️ Technologies Used
- Python
- Scikit-learn
- Pandas
- TF-IDF Vectorization
- Logistic Regression
- Streamlit

## ✨ Features
- Detects phishing emails
- Identifies legitimate emails
- Displays prediction results
- Shows phishing and legitimate scores
- Interactive web interface using Streamlit

## 🚀 How to Run the Project

**1. Clone the repository**
```bash
git clone https://github.com/rakshithayalla10/Phishing-Email-Detection.git
```

**2. Open the project folder**
```bash
cd Phishing-Email-Detection
```

**3. Install dependencies**
```bash
python -m pip install -r requirements.txt
```

**4. Train the model**
```bash
python train_model.py
```

**5. Run the application**
```bash
python -m streamlit run app.py
```

## ⚠️ Disclaimer
This is an educational project using a small synthetic dataset. Predictions are not a guarantee of email safety. Always verify suspicious emails independently.
## 📸 Application Screenshots

### Phishing Email Detection
![Phishing Detection](./screenshots/phishing-detection.png.jpeg)

### Legitimate Email Detection
![Legitimate Email](./screenshots/legitimate-email.png.jpeg)
