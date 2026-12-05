"""
Predict whether an email resembles phishing or legitimate examples.
Run: python predict.py
"""
from pathlib import Path
import joblib

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "model" / "phishing_model.pkl"

def main():
    if not MODEL_PATH.exists():
        print("Trained model not found. First run: python train_model.py")
        return

    model = joblib.load(MODEL_PATH)
    print("=== Phishing Email Detection ===")
    email = input("Paste email text: ").strip()

    if not email:
        print("Please enter some email text.")
        return

    prediction = model.predict([email])[0]
    probabilities = model.predict_proba([email])[0]
    classes = model.named_steps["classifier"].classes_
    scores = dict(zip(classes, probabilities))

    print("\nPrediction:", prediction.upper())
    print(f"Model score for phishing: {scores.get('phishing', 0):.1%}")
    print(f"Model score for legitimate: {scores.get('legitimate', 0):.1%}")

    print("\nReminder: This is an educational text classifier, not a security guarantee.")
    print("Do not click suspicious links or share passwords/OTPs. Verify through official channels.")

if __name__ == "__main__":
    main()
