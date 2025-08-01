
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import pickle
import re

# Create synthetic text data for scam detection
def create_text_dataset():
    """Create a synthetic dataset with text messages and their labels"""
    
    # Safe messages (ham) - diverse and natural
    safe_messages = [
        "Hi mom, can you pick me up from school?",
        "Package delivered to your doorstep",
        "Bank statement ready for review",
        "Meeting tomorrow at 10 AM in conference room",
        "Order #12345 has been shipped",
        "Happy birthday! Hope you have a great day",
        "Appointment confirmed for next week",
        "Thank you for your payment",
        "Account updated successfully",
        "Flight confirmed",
        "Welcome to our service",
        "Subscription renewed",
        "Password changed successfully",
        "Insurance claim processed",
        "Tax return filed",
        "Credit card payment due",
        "Utility bill ready",
        "Prescription ready for pickup",
        "Reservation confirmed",
        "Membership activated",
        "Warranty extended",
        "Refund processed",
        "Delivery scheduled for tomorrow",
        "Account balance is $1,234.56",
        "Login successful",
        "Profile updated",
        "Settings saved",
        "Backup complete",
        "System up to date",
        "Payment received",
        "Order being processed",
        "Account in good standing",
        "Service activated",
        "Request approved",
        "Information updated",
        "Ticket confirmed",
        "Application submitted",
        "Request being reviewed",
        "Account secure",
        "Data backed up",
        "Service active",
        "Order ready for pickup",
        "Account verified",
        "Payment confirmed",
        "Order processed",
        "Account active",
        "Service running",
        "Order complete",
        "Account protected"
    ]
    
    # Scam messages (spam) - distinctive and urgent
    scam_messages = [
        "CONGRATULATIONS! You've won $1,000,000! Click here to claim NOW!",
        "URGENT: Bank account SUSPENDED! Call immediately!",
        "FREE iPhone 15! Click here to claim your prize NOW!",
        "Package stuck at customs. Pay $50 to release IMMEDIATELY!",
        "Inherited $500,000 from distant relative! Contact NOW!",
        "Netflix account SUSPENDED! Verify now or lose access!",
        "Amazon account LOCKED! Click to unlock NOW!",
        "Won FREE vacation! Claim now before it expires!",
        "PayPal account needs verification! Click here URGENTLY!",
        "Social Security number COMPROMISED! Act now!",
        "Credit card charged $999! Call now to stop!",
        "Email account will be DELETED in 24 hours! Verify now!",
        "Phone INFECTED with virus! Scan now!",
        "Computer HACKED! Call immediately!",
        "Selected for SECRET government program! Contact now!",
        "Inheritance waiting! Contact lawyer NOW!",
        "Lottery ticket WON! Claim prize immediately!",
        "Insurance claim DENIED! Appeal now!",
        "Tax refund ready! Click to claim NOW!",
        "Student loan FORGIVEN! Click here!",
        "Mortgage payment OVERDUE! Pay now or lose home!",
        "Car warranty EXPIRING! Extend now!",
        "Medical bill PAST DUE! Pay immediately!",
        "Utility service will be DISCONNECTED! Pay now!",
        "Credit score DROPPED! Check now!",
        "Identity STOLEN! Act now!",
        "Account COMPROMISED! Secure now!",
        "Device INFECTED! Scan now!",
        "Subscription CANCELLED! Renew now!",
        "Payment FAILED! Try again now!",
        "Account LOCKED! Unlock now!",
        "URGENT: Account will be CLOSED! Verify now!",
        "WARNING: Data BREACHED! Secure now!",
        "ALERT: Account COMPROMISED! Act immediately!",
        "CRITICAL: Device INFECTED! Scan immediately!",
        "EMERGENCY: Account SUSPENDED! Call now!",
        "IMMEDIATE ACTION REQUIRED: Account LOCKED!",
        "URGENT NOTICE: Account HACKED!",
        "SECURITY ALERT: Account COMPROMISED!",
        "CRITICAL WARNING: Device INFECTED!",
        "EMERGENCY ALERT: Account SUSPENDED!",
        "URGENT SECURITY: Account LOCKED!",
        "IMMEDIATE WARNING: Account COMPROMISED!",
        "CRITICAL NOTICE: Device INFECTED!",
        "EMERGENCY NOTICE: Account SUSPENDED!",
        "URGENT ALERT: Account LOCKED!",
        "SECURITY WARNING: Account COMPROMISED!",
        "CRITICAL ALERT: Device INFECTED!",
        "EMERGENCY WARNING: Account SUSPENDED!",
        "URGENT NOTICE: Account LOCKED!",
        "IMMEDIATE ALERT: Account COMPROMISED!",
        "CRITICAL WARNING: Device INFECTED!",
        "EMERGENCY ALERT: Account SUSPENDED!"
    ]
    
    # Create DataFrame
    data = []
    for msg in safe_messages:
        data.append({'text': msg, 'label': 0})  # 0 for safe/ham
    for msg in scam_messages:
        data.append({'text': msg, 'label': 1})  # 1 for scam/spam
    
    return pd.DataFrame(data)

def preprocess_text(text):
    """Clean and preprocess text"""
    # Convert to lowercase
    text = text.lower()
    # Remove special characters but keep spaces
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    # Remove extra whitespace
    text = ' '.join(text.split())
    return text

# Create dataset
print("Creating text dataset...")
df = create_text_dataset()

# Preprocess text
df['processed_text'] = df['text'].apply(preprocess_text)

# Split features and target
X = df['processed_text']
y = df['label']

# Split into train/test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create TF-IDF vectorizer
print("Creating TF-IDF vectorizer...")
vectorizer = TfidfVectorizer(
    max_features=2000,
    ngram_range=(1, 3),
    stop_words='english',
    min_df=1,
    max_df=0.95
)

# Fit and transform training data
X_train_vectorized = vectorizer.fit_transform(X_train)
X_test_vectorized = vectorizer.transform(X_test)

# Train the model
print("Training Multinomial Naive Bayes model...")
model = MultinomialNB(alpha=0.01)
model.fit(X_train_vectorized, y_train)

# Evaluate the model
y_pred = model.predict(X_test_vectorized)
accuracy = accuracy_score(y_test, y_pred)

print(f"Model Accuracy: {accuracy:.2%}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=['Safe', 'Scam']))

# Save the model and vectorizer
print("Saving model and vectorizer...")
pickle.dump(model, open('../models/scam_model.pkl', 'wb'))
pickle.dump(vectorizer, open('../models/vectorizer.pkl', 'wb'))

print("✅ Model training completed successfully!")
print(f"✅ Model saved to: ../models/scam_model.pkl")
print(f"✅ Vectorizer saved to: ../models/vectorizer.pkl")
print(f"✅ Model accuracy: {accuracy:.2%}")

# Test with some examples
print("\n🧪 Testing with examples:")
test_examples = [
    "Hi mom, can you pick me up?",
    "CONGRATULATIONS! You've won $1,000,000!",
    "Package delivered",
    "URGENT: Bank account suspended",
    "Account balance is $1,234.56",
    "Credit card charged $999",
    "Login successful",
    "Account locked"
]

for example in test_examples:
    processed = preprocess_text(example)
    vectorized = vectorizer.transform([processed])
    prediction = model.predict(vectorized)[0]
    probability = model.predict_proba(vectorized)[0][prediction]
    label = "SCAM" if prediction == 1 else "SAFE"
    print(f"'{example}' -> {label} (confidence: {probability:.1%})")
