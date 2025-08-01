import pickle
import re

# Load the trained model and vectorizer
with open('../models/scam_model.pkl', 'rb') as f:
    model = pickle.load(f)
with open('../models/vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)

def preprocess_text(text):
    """Clean and preprocess text (same as training)"""
    # Convert to lowercase
    text = text.lower()
    # Remove special characters but keep spaces
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    # Remove extra whitespace
    text = ' '.join(text.split())
    return text

def predict_scam(text):
    # Preprocess the text
    processed_text = preprocess_text(text)
    
    # Vectorize the text
    X = vectorizer.transform([processed_text])
    
    # Make prediction
    pred = model.predict(X)[0]
    prob = model.predict_proba(X)[0][pred]
    
    return 'Scam/Spam' if pred == 1 else 'Not Scam (Ham)', prob

# Test the specific phishing email from the image
phishing_text = """
Unusual Sign-In Activity
We have detected unusual sign-in activity on your account.
Suspend your account?
Confirm your identity to prevent suspension.
VERIFY NOW
Your account is at risk of unexpected loss of funds. It is urgent to take action immediately to secure your account!
Sincerely, K Bank Security Team
"""

print("🧪 Testing Phishing Email from Image")
print("=" * 50)
print("Original text:")
print(phishing_text)
print("=" * 50)

# Test different parts of the email
test_parts = [
    "Unusual Sign-In Activity",
    "We have detected unusual sign-in activity on your account",
    "Suspend your account",
    "Confirm your identity to prevent suspension",
    "VERIFY NOW",
    "Your account is at risk of unexpected loss of funds",
    "It is urgent to take action immediately to secure your account",
    "K Bank Security Team",
    phishing_text  # Full text
]

for i, text in enumerate(test_parts):
    label, confidence = predict_scam(text)
    print(f"Part {i+1}: '{text[:50]}{'...' if len(text) > 50 else ''}'")
    print(f"  -> {label} (confidence: {confidence:.1%})")
    print()

# Test with some obvious scam keywords
scam_keywords = [
    "unusual activity",
    "suspend account",
    "verify now",
    "urgent action",
    "secure account",
    "unexpected loss",
    "bank security",
    "sign in activity",
    "prevent suspension"
]

print("🔍 Testing Scam Keywords:")
for keyword in scam_keywords:
    label, confidence = predict_scam(keyword)
    print(f"'{keyword}' -> {label} (confidence: {confidence:.1%})") 