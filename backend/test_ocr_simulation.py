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

# Simulate different OCR extraction results
ocr_variations = [
    # Perfect OCR extraction
    """Unusual Sign-In Activity
We have detected unusual sign-in activity on your account.
Suspend your account?
Confirm your identity to prevent suspension.
VERIFY NOW
Your account is at risk of unexpected loss of funds. It is urgent to take action immediately to secure your account!
Sincerely, K Bank Security Team""",
    
    # OCR with some errors
    """Unusual Sign-In Activity
We have detected unusual sign-in activity on your account
Suspend your account
Confirm your identity to prevent suspension
VERIFY NOW
Your account is at risk of unexpected loss of funds It is urgent to take action immediately to secure your account
Sincerely K Bank Security Team""",
    
    # OCR with missing punctuation
    """Unusual Sign In Activity
We have detected unusual sign in activity on your account
Suspend your account
Confirm your identity to prevent suspension
VERIFY NOW
Your account is at risk of unexpected loss of funds It is urgent to take action immediately to secure your account
Sincerely K Bank Security Team""",
    
    # OCR with extra spaces
    """Unusual  Sign-In  Activity
We  have  detected  unusual  sign-in  activity  on  your  account
Suspend  your  account
Confirm  your  identity  to  prevent  suspension
VERIFY  NOW
Your  account  is  at  risk  of  unexpected  loss  of  funds
Sincerely  K  Bank  Security  Team""",
    
    # OCR with mixed case
    """UNUSUAL SIGN-IN ACTIVITY
We have detected UNUSUAL sign-in activity on your account
SUSPEND your account
Confirm your identity to PREVENT suspension
VERIFY NOW
Your account is at RISK of unexpected loss of funds
Sincerely K Bank Security Team""",
    
    # Minimal text (worst case OCR)
    """Unusual Sign In Activity
We have detected unusual sign in activity on your account
Suspend your account
Confirm your identity to prevent suspension
VERIFY NOW
Your account is at risk of unexpected loss of funds
Sincerely K Bank Security Team"""
]

print("🧪 Testing OCR Variations of Phishing Email")
print("=" * 60)

for i, ocr_text in enumerate(ocr_variations):
    print(f"\n--- OCR Variation {i+1} ---")
    print("Original OCR text:")
    print(ocr_text[:100] + "..." if len(ocr_text) > 100 else ocr_text)
    
    # Test the prediction
    label, confidence = predict_scam(ocr_text)
    print(f"\nPrediction: {label} (confidence: {confidence:.1%})")
    
    # Show preprocessed text
    processed = preprocess_text(ocr_text)
    print(f"Preprocessed: {processed[:100]}{'...' if len(processed) > 100 else ''}")
    print("-" * 40)

# Test with just key phrases that should definitely be detected as scam
key_phrases = [
    "unusual sign in activity",
    "suspend your account", 
    "verify now",
    "urgent action",
    "secure your account",
    "unexpected loss of funds",
    "bank security team"
]

print("\n🔍 Testing Key Scam Phrases:")
for phrase in key_phrases:
    label, confidence = predict_scam(phrase)
    print(f"'{phrase}' -> {label} (confidence: {confidence:.1%})") 