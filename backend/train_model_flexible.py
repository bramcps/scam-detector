import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import pickle
import re

# Create flexible text dataset for scam detection
def create_flexible_dataset():
    """Create a dataset that includes legitimate sign-in confirmations"""
    
    # Safe messages (ham) - including legitimate sign-in confirmations
    safe_messages = [
        # Personal messages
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
        
        # Legitimate bank emails with names
        "Dear John Smith, Your account statement is ready for review",
        "Dear Sarah Johnson, Your monthly statement has been generated",
        "Dear Michael Brown, Your transaction has been completed successfully",
        "Dear Lisa Davis, Your account balance is $1,234.56",
        "Dear Robert Wilson, Your payment has been received",
        "Dear Jennifer Taylor, Your account is in good standing",
        "Dear David Anderson, Your login was successful",
        "Dear Maria Garcia, Your profile has been updated",
        "Dear James Martinez, Your settings have been saved",
        "Dear Patricia Robinson, Your account is secure",
        
        # Legitimate sign-in confirmations (what the user wants)
        "Dear John Smith, A sign-in to your K Bank account was detected",
        "Dear Sarah Johnson, We detected a sign-in to your account",
        "Dear Michael Brown, Your account was accessed from a new device",
        "Dear Lisa Davis, A sign-in was detected on your account",
        "Dear Robert Wilson, We noticed a sign-in to your account",
        "Dear Jennifer Taylor, Your account was accessed recently",
        "Dear David Anderson, A sign-in was detected on your K Bank account",
        "Dear Maria Garcia, We detected activity on your account",
        "Dear James Martinez, Your account was accessed from a new location",
        "Dear Patricia Robinson, A sign-in was detected on your account",
        
        # Legitimate notifications
        "Welcome to our service",
        "Your subscription has been renewed",
        "Your password has been changed successfully",
        "Your insurance claim has been processed",
        "Your tax return has been filed",
        "Your credit card payment is due",
        "Your utility bill is ready",
        "Your prescription is ready for pickup",
        "Your reservation is confirmed",
        "Your membership has been activated",
        "Your warranty has been extended",
        "Your refund has been processed",
        "Your delivery is scheduled for tomorrow",
        "Your login was successful",
        "Your profile has been updated",
        "Your settings have been saved",
        "Your backup is complete",
        "Your system is up to date",
        "Your payment has been received",
        "Your order is being processed",
        "Your account is in good standing",
        "Your service has been activated",
        "Your request has been approved",
        "Your information has been updated",
        "Your ticket has been confirmed",
        "Your application has been submitted",
        "Your request is being reviewed",
        "Your account is secure",
        "Your data has been backed up",
        "Your service is active",
        "Your order is ready for pickup",
        "Your account is verified",
        "Your payment is confirmed",
        "Your order has been processed",
        "Your account is active",
        "Your service is running",
        "Your order is complete",
        "Your account is protected"
    ]
    
    # Scam messages (spam) - clear phishing attempts
    scam_messages = [
        # Obvious scams
        "CONGRATULATIONS! You've won $1,000,000! Click here to claim NOW!",
        "URGENT: Bank account SUSPENDED! Call immediately!",
        "FREE iPhone 15! Click here to claim your prize NOW!",
        "Your package is stuck at customs. Pay $50 to release IMMEDIATELY!",
        "You've inherited $500,000 from a distant relative! Contact NOW!",
        "Your Netflix account has been SUSPENDED! Verify now or lose access!",
        "Your Amazon account has been LOCKED! Click to unlock NOW!",
        "You've won a FREE vacation! Claim now before it expires!",
        "Your PayPal account needs verification! Click here URGENTLY!",
        "Your Social Security number has been COMPROMISED! Act now!",
        "Your credit card has been charged $999! Call now to stop!",
        "Your email account will be DELETED in 24 hours! Verify now!",
        "Your phone has been INFECTED with a virus! Scan now!",
        "Your computer has been HACKED! Call immediately!",
        "You've been selected for a SECRET government program! Contact now!",
        "Your inheritance is waiting! Contact lawyer NOW!",
        "Your lottery ticket has WON! Claim your prize immediately!",
        "Your insurance claim has been DENIED! Appeal now!",
        "Your tax refund is ready! Click to claim NOW!",
        "Your student loan has been FORGIVEN! Click here!",
        "Your mortgage payment is OVERDUE! Pay now or lose home!",
        "Your car warranty is EXPIRING! Extend now!",
        "Your medical bill is PAST DUE! Pay immediately!",
        "Your utility service will be DISCONNECTED! Pay now!",
        "Your credit score has DROPPED! Check now!",
        "Your identity has been STOLEN! Act now!",
        "Your account has been COMPROMISED! Secure now!",
        "Your device has been INFECTED! Scan now!",
        "Your subscription has been CANCELLED! Renew now!",
        "Your payment FAILED! Try again now!",
        "Your account is LOCKED! Unlock now!",
        
        # Suspicious bank-like emails (but clearly scams)
        "Dear Customer, URGENT: Your account has been SUSPENDED!",
        "Dear Customer, Your account will be CLOSED! Verify now!",
        "Dear Customer, WARNING: Your data has been BREACHED!",
        "Dear Customer, ALERT: Your account is COMPROMISED!",
        "Dear Customer, CRITICAL: Your device is INFECTED!",
        "Dear Customer, EMERGENCY: Your account is SUSPENDED!",
        "Dear Customer, IMMEDIATE ACTION REQUIRED: Your account is LOCKED!",
        "Dear Customer, URGENT NOTICE: Your account has been HACKED!",
        "Dear Customer, SECURITY ALERT: Your account is COMPROMISED!",
        "Dear Customer, CRITICAL WARNING: Your device is INFECTED!",
        "Dear Customer, EMERGENCY ALERT: Your account is SUSPENDED!",
        "Dear Customer, URGENT SECURITY: Your account is LOCKED!",
        "Dear Customer, IMMEDIATE WARNING: Your account is COMPROMISED!",
        "Dear Customer, CRITICAL NOTICE: Your device is INFECTED!",
        "Dear Customer, EMERGENCY NOTICE: Your account is SUSPENDED!",
        "Dear Customer, URGENT ALERT: Your account is LOCKED!",
        "Dear Customer, SECURITY WARNING: Your account is COMPROMISED!",
        "Dear Customer, CRITICAL ALERT: Your device is INFECTED!",
        "Dear Customer, EMERGENCY WARNING: Your account is SUSPENDED!",
        "Dear Customer, URGENT NOTICE: Your account is LOCKED!",
        "Dear Customer, IMMEDIATE ALERT: Your account is COMPROMISED!",
        "Dear Customer, CRITICAL WARNING: Your device is INFECTED!",
        "Dear Customer, EMERGENCY ALERT: Your account is SUSPENDED!",
        
        # Generic sign-in confirmations (suspicious)
        "Dear Customer, A sign-in to your account was detected",
        "Dear Customer, We detected a sign-in to your account",
        "Dear Customer, Your account was accessed from a new device",
        "Dear Customer, A sign-in was detected on your account",
        "Dear Customer, We noticed a sign-in to your account",
        "Dear Customer, Your account was accessed recently",
        "Dear Customer, A sign-in was detected on your account",
        "Dear Customer, We detected activity on your account",
        "Dear Customer, Your account was accessed from a new location",
        "Dear Customer, A sign-in was detected on your account"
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
print("Creating flexible text dataset...")
df = create_flexible_dataset()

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

def predict_scam(text):
    # Preprocess the text
    processed_text = preprocess_text(text)
    
    # Vectorize the text
    X = vectorizer.transform([processed_text])
    
    # Make prediction
    pred = model.predict(X)[0]
    prob = model.predict_proba(X)[0][pred]
    
    return 'Scam/Spam' if pred == 1 else 'Not Scam (Ham)', prob

# Test with the problematic email
print("\n🧪 Testing with the problematic email:")
problematic_email = """
Sign-In Confirmation
Dear Customer,
A sign-in to your K Bank account was detected.
If this was you, please confirm your sign-in below.
CONFIRM SIGN-IN
If you didn't sign in, please change your password immediately.
Sincerely, K Bank
"""

label, confidence = predict_scam(problematic_email)
print(f"Problematic email -> {label} (confidence: {confidence:.1%})")

# Test with legitimate sign-in confirmation
print("\n🧪 Testing with legitimate sign-in confirmation:")
legitimate_signin = """
Dear John Smith,
A sign-in to your K Bank account was detected.
If this was you, please confirm your sign-in below.
CONFIRM SIGN-IN
If you didn't sign in, please change your password immediately.
Sincerely, K Bank
"""

label, confidence = predict_scam(legitimate_signin)
print(f"Legitimate sign-in -> {label} (confidence: {confidence:.1%})")

# Test with legitimate bank email
print("\n🧪 Testing with legitimate bank email:")
legitimate_email = """
Dear John Smith,
Your account statement is ready for review.
Your balance is $1,234.56
Thank you for banking with us.
Best regards, K Bank Team
"""

label, confidence = predict_scam(legitimate_email)
print(f"Legitimate email -> {label} (confidence: {confidence:.1%})") 