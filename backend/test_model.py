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

# Test cases
test_cases = [
    # Safe messages
    "Hi mom, can you pick me up from school?",
    "Your package has been delivered to your doorstep",
    "Your bank statement is ready for review",
    "Meeting tomorrow at 10 AM in conference room",
    "Your order #12345 has been shipped",
    "Happy birthday! Hope you have a great day",
    "Your appointment is confirmed for next week",
    "Thank you for your payment",
    "Your account has been updated successfully",
    "Your flight has been confirmed",
    
    # Scam messages
    "CONGRATULATIONS! You've won $1,000,000! Click here to claim",
    "URGENT: Your bank account has been suspended. Call immediately",
    "FREE iPhone 15! Click here to claim your prize",
    "Your package is stuck at customs. Pay $50 to release",
    "You've inherited $500,000 from a distant relative",
    "Your Netflix account has been suspended. Verify now",
    "Your Amazon account has been locked. Click to unlock",
    "You've won a free vacation! Claim now",
    "Your PayPal account needs verification. Click here",
    "Your Social Security number has been compromised",
    "Your credit card has been charged $999. Call now",
    "Your email account will be deleted in 24 hours",
    "Your phone has been infected with a virus",
    "Your computer has been hacked. Call immediately",
    "You've been selected for a secret government program",
    "Your inheritance is waiting. Contact lawyer now",
    "Your lottery ticket has won! Claim your prize",
    "Your insurance claim has been denied. Appeal now",
    "Your tax refund is ready. Click to claim",
    "Your student loan has been forgiven",
    "Your mortgage payment is overdue. Pay now",
    "Your car warranty is expiring. Extend now",
    "Your medical bill is past due. Pay immediately",
    "Your utility service will be disconnected",
    "Your credit score has dropped. Check now",
    "Your identity has been stolen. Act now",
    "Your account has been compromised. Secure now",
    "Your device has been infected. Scan now",
    "Your subscription has been cancelled. Renew now",
    "Your payment failed. Try again",
    "Your account is locked. Unlock now"
]

print("🧪 Testing AI Scam Detector Model")
print("=" * 50)

safe_count = 0
scam_count = 0
correct_predictions = 0

for i, text in enumerate(test_cases):
    label, confidence = predict_scam(text)
    
    # Determine expected result (first 10 are safe, rest are scams)
    expected = "SAFE" if i < 10 else "SCAM"
    predicted = "SAFE" if label == "Not Scam (Ham)" else "SCAM"
    
    if expected == predicted:
        correct_predictions += 1
        status = "✅ CORRECT"
    else:
        status = "❌ WRONG"
    
    if predicted == "SAFE":
        safe_count += 1
    else:
        scam_count += 1
    
    print(f"{status} | {predicted} ({confidence:.1%}) | '{text[:50]}{'...' if len(text) > 50 else ''}'")

print("\n" + "=" * 50)
print(f"📊 Results Summary:")
print(f"✅ Correct predictions: {correct_predictions}/{len(test_cases)} ({correct_predictions/len(test_cases)*100:.1%})")
print(f"🟢 Classified as SAFE: {safe_count}")
print(f"🔴 Classified as SCAM: {scam_count}")

# Test with some edge cases
print("\n🔍 Edge Case Testing:")
edge_cases = [
    "Your account balance is $1,234.56",  # Should be safe (normal banking)
    "Your account has been charged $999",  # Should be scam (suspicious charge)
    "Your package has been delivered",     # Should be safe
    "Your package is stuck at customs",    # Should be scam
    "Your login was successful",           # Should be safe
    "Your account is locked",              # Should be scam
    "Your password has been changed",      # Should be safe
    "Your password has been compromised",  # Should be scam
]

for text in edge_cases:
    label, confidence = predict_scam(text)
    print(f"'{text}' -> {label} ({confidence:.1%})") 