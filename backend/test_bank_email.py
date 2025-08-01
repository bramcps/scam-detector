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

# Test the bank sign-in confirmation email
bank_email = """
Sign-In Confirmation
Dear Customer,
A sign-in to your K Bank account was detected.
If this was you, please confirm your sign-in below.
CONFIRM SIGN-IN
If you didn't sign in, please change your password immediately.
Sincerely, K Bank
"""

print("🧪 Testing Bank Sign-In Confirmation Email")
print("=" * 60)
print("Original email:")
print(bank_email)
print("=" * 60)

# Test the full email
label, confidence = predict_scam(bank_email)
print(f"Full email prediction: {label} (confidence: {confidence:.1%})")

# Test individual parts
parts = [
    "Sign-In Confirmation",
    "Dear Customer",
    "A sign-in to your K Bank account was detected",
    "If this was you, please confirm your sign-in below",
    "CONFIRM SIGN-IN",
    "If you didn't sign in, please change your password immediately",
    "K Bank"
]

print("\n🔍 Testing Individual Parts:")
for i, part in enumerate(parts):
    label, confidence = predict_scam(part)
    print(f"Part {i+1}: '{part}' -> {label} (confidence: {confidence:.1%})")

# Compare with legitimate vs scam patterns
print("\n🔍 Comparing with Different Patterns:")

legitimate_bank = """
Dear John Smith,
Your account statement is ready for review.
Your balance is $1,234.56
Thank you for banking with us.
Best regards, K Bank Team
"""

scam_bank = """
Dear Customer,
URGENT: Your account has been SUSPENDED!
Click here to VERIFY your identity NOW!
Your account is at RISK!
CONFIRM NOW
"""

print("\nLegitimate bank email:")
leg_label, leg_conf = predict_scam(legitimate_bank)
print(f"'{legitimate_bank[:50]}...' -> {leg_label} (confidence: {leg_conf:.1%})")

print("\nScam bank email:")
scam_label, scam_conf = predict_scam(scam_bank)
print(f"'{scam_bank[:50]}...' -> {scam_label} (confidence: {scam_conf:.1%})")

print("\nYour bank email:")
your_label, your_conf = predict_scam(bank_email)
print(f"'{bank_email[:50]}...' -> {your_label} (confidence: {your_conf:.1%})")

# Show why it's classified as scam
print("\n🔍 Analysis:")
scam_indicators = [
    "dear customer",  # Generic greeting
    "sign in detected",  # Urgency
    "confirm sign in",  # Call to action
    "change password immediately",  # Fear tactics
    "sign in confirmation"  # Suspicious title
]

print("Scam indicators found:")
for indicator in scam_indicators:
    if indicator in preprocess_text(bank_email):
        print(f"✅ '{indicator}' - detected")
    else:
        print(f"❌ '{indicator}' - not found") 