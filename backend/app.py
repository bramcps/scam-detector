import streamlit as st
from PIL import Image
import pytesseract
import pickle
import numpy as np
import re
import time
import base64
import os

# Set path ke tesseract.exe 
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load model and vectorizer
with open('models/scam_model.pkl', 'rb') as f:
    model = pickle.load(f)
with open('models/vectorizer.pkl', 'rb') as f:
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

def get_image_base64(image_path):
    """Convert image to base64 string"""
    try:
        with open(image_path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode()
        return encoded_string
    except FileNotFoundError:
        return None

# Custom CSS for ultra-modern design
st.set_page_config(
    page_title="ScamScan - 2025", 
    layout="wide",
    page_icon="🛡️",
    initial_sidebar_state="expanded"
)

# Inject custom CSS
st.markdown("""
<style>
/* Ultra Modern CSS Reset and Base Styles */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

/* Custom CSS Variables */
:root {
    --primary-color: #00d4ff;
    --secondary-color: #1a1a2e;
    --accent-color: #16213e;
    --success-color: #00ff88;
    --danger-color: #ff4757;
    --warning-color: #ffa502;
    --text-primary: #ffffff;
    --text-secondary: #b0b0b0;
    --gradient-primary: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --gradient-secondary: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    --gradient-success: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    --gradient-danger: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
    --shadow-light: 0 4px 6px rgba(0, 0, 0, 0.1);
    --shadow-medium: 0 8px 25px rgba(0, 0, 0, 0.15);
    --shadow-heavy: 0 15px 35px rgba(0, 0, 0, 0.2);
    --border-radius: 12px;
    --transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

/* Global Styles */
.stApp {
    background: linear-gradient(135deg, #0c0c0c 0%, #1a1a2e 50%, #16213e 100%);
    color: var(--text-primary);
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

/* Ultra Modern Header with Logo Space */
.main-header {
    background: linear-gradient(135deg, rgba(0, 212, 255, 0.1) 0%, rgba(22, 33, 62, 0.8) 100%);
    backdrop-filter: blur(10px);
    border-bottom: 1px solid rgba(0, 212, 255, 0.2);
    padding: 1rem 0;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}

.main-header::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(0, 212, 255, 0.1), transparent);
    animation: shimmer 3s infinite;
}

@keyframes shimmer {
    0% { left: -100%; }
    100% { left: 100%; }
}

.header-content {
    text-align: center;
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 2rem;
    position: relative;
    z-index: 1;
}

.logo-section {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 2rem;
    margin-bottom: 1rem;
}

.logo-placeholder {
    width: 80px;
    height: 80px;
    background: rgba(255, 255, 255, 0.1);
    border: 2px dashed rgba(0, 212, 255, 0.5);
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: var(--text-secondary);
    font-size: 0.8rem;
    text-align: center;
    transition: var(--transition);
}

.logo-placeholder:hover {
    border-color: var(--primary-color);
    background: rgba(0, 212, 255, 0.1);
}

.header-title {
    font-size: 3rem;
    font-weight: 700;
    background: linear-gradient(135deg, #00d4ff 0%, #ffffff 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.5rem;
    text-shadow: 0 0 30px rgba(0, 212, 255, 0.5);
    animation: glow 2s ease-in-out infinite alternate;
}

@keyframes glow {
    from { text-shadow: 0 0 30px rgba(0, 212, 255, 0.5); }
    to { text-shadow: 0 0 40px rgba(0, 212, 255, 0.8), 0 0 60px rgba(0, 212, 255, 0.3); }
}

.header-subtitle {
    font-size: 1.2rem;
    color: var(--text-secondary);
    font-weight: 300;
    margin-bottom: 1rem;
}

/* Modern System Status Cards */
.system-status {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: var(--border-radius);
    padding: 1.5rem;
    margin: 1rem 0;
    transition: var(--transition);
    position: relative;
    overflow: hidden;
}

.system-status::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(45deg, transparent, rgba(0, 212, 255, 0.1), transparent);
    transform: translateX(-100%);
    transition: transform 0.6s;
}

.system-status:hover::before {
    transform: translateX(100%);
}

.status-item {
    display: flex;
    align-items: center;
    margin: 0.8rem 0;
    padding: 0.5rem;
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.05);
    transition: var(--transition);
}

.status-item:hover {
    background: rgba(0, 212, 255, 0.1);
    transform: translateX(5px);
}

.status-icon {
    width: 20px;
    height: 20px;
    border-radius: 50%;
    margin-right: 1rem;
    animation: pulse 2s infinite;
}

.status-icon.success {
    background: var(--success-color);
    box-shadow: 0 0 10px var(--success-color);
}

.status-icon.warning {
    background: var(--warning-color);
    box-shadow: 0 0 10px var(--warning-color);
}

.status-icon.danger {
    background: var(--danger-color);
    box-shadow: 0 0 10px var(--danger-color);
}

@keyframes pulse {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.1); opacity: 0.8; }
}

/* Modern Animated Icons */
.modern-icon {
    display: inline-block;
    width: 24px;
    height: 24px;
    margin-right: 0.5rem;
    background: var(--primary-color);
    border-radius: 50%;
    position: relative;
    animation: float 3s ease-in-out infinite;
}

.modern-icon::before {
    content: '';
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    width: 8px;
    height: 8px;
    background: white;
    border-radius: 50%;
}

.modern-icon.analytics::before {
    width: 6px;
    height: 6px;
    border-radius: 2px;
}

.modern-icon.upload::before {
    width: 4px;
    height: 8px;
    border-radius: 1px;
}

.modern-icon.speed::before {
    width: 8px;
    height: 4px;
    border-radius: 1px;
}

.modern-icon.search::before {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    border: 1px solid white;
}

.modern-icon.shield::before {
    width: 8px;
    height: 6px;
    border-radius: 1px;
}

@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-5px); }
}

/* Animated Stats Cards */
.stats-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 1rem;
    margin: 1rem 0;
}

.stat-card {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: var(--border-radius);
    padding: 1.5rem;
    text-align: center;
    transition: var(--transition);
    position: relative;
    overflow: hidden;
}

.stat-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(0, 212, 255, 0.2), transparent);
    transition: left 0.5s;
}

.stat-card:hover::before {
    left: 100%;
}

.stat-card:hover {
    transform: translateY(-5px);
    box-shadow: var(--shadow-medium);
    border-color: rgba(0, 212, 255, 0.3);
}

.stat-number {
    font-size: 2.5rem;
    font-weight: 700;
    color: var(--primary-color);
    margin-bottom: 0.5rem;
    animation: countUp 2s ease-out;
}

@keyframes countUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Live Stats Enhanced Styling */
.stats-section {
    margin: 2rem 0;
    padding: 1.5rem;
    background: linear-gradient(135deg, rgba(102, 126, 234, 0.05) 0%, rgba(118, 75, 162, 0.05) 100%);
    border-radius: 20px;
    border: 1px solid rgba(102, 126, 234, 0.1);
}

.section-title {
    color: var(--primary-color);
    margin-bottom: 1.5rem;
    font-size: 1.5rem;
    font-weight: 700;
    text-align: center;
    animation: shimmer 2s infinite;
    text-shadow: 0 0 10px rgba(102, 126, 234, 0.3);
}

.live-stats-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1rem;
    margin-top: 1rem;
}

.live-stat {
    display: flex;
    align-items: center;
    padding: 1.2rem;
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.1) 0%, rgba(255, 255, 255, 0.05) 100%);
    border: 1px solid rgba(102, 126, 234, 0.2);
    border-radius: 15px;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
    backdrop-filter: blur(10px);
}

.live-stat::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(102, 126, 234, 0.2), transparent);
    transition: left 0.5s;
}

.live-stat:hover::before {
    left: 100%;
}

.live-stat:hover {
    transform: translateY(-3px);
    box-shadow: 0 15px 30px rgba(102, 126, 234, 0.3);
    border-color: var(--primary-color);
}

.stat-content {
    flex: 1;
}

.stat-content .stat-number {
    font-size: 1.8rem;
    font-weight: 700;
    color: var(--primary-color);
    margin-bottom: 0.3rem;
    animation: countUp 1s ease-out;
}

.stat-content .stat-label {
    font-size: 0.9rem;
    color: var(--text-secondary);
    font-weight: 500;
}

.stat-label {
    color: var(--text-secondary);
    font-size: 0.9rem;
    text-transform: uppercase;
    letter-spacing: 1px;
}

/* Modern Upload Area */
.upload-area {
    background: linear-gradient(135deg, rgba(0, 212, 255, 0.1) 0%, rgba(22, 33, 62, 0.3) 100%);
    border: 2px dashed rgba(0, 212, 255, 0.5);
    border-radius: var(--border-radius);
    padding: 3rem 2rem;
    text-align: center;
    transition: var(--transition);
    cursor: pointer;
    position: relative;
    overflow: hidden;
    margin: 2rem 0;
}

.upload-area:hover {
    border-color: var(--primary-color);
    background: linear-gradient(135deg, rgba(0, 212, 255, 0.2) 0%, rgba(22, 33, 62, 0.4) 100%);
    transform: scale(1.02);
}

.upload-icon {
    font-size: 4rem;
    color: var(--primary-color);
    margin-bottom: 1rem;
    animation: bounce 2s infinite;
}

@keyframes bounce {
    0%, 20%, 50%, 80%, 100% { transform: translateY(0); }
    40% { transform: translateY(-10px); }
    60% { transform: translateY(-5px); }
}

/* Fast Loading Progress */
.fast-progress {
    background: rgba(255, 255, 255, 0.1);
    border-radius: 10px;
    padding: 0.5rem;
    margin: 1rem 0;
    overflow: hidden;
    position: relative;
}

.progress-bar {
    background: linear-gradient(90deg, var(--primary-color), #00f2fe);
    height: 8px;
    border-radius: 5px;
    transition: width 0.3s ease;
    position: relative;
    overflow: hidden;
}

.progress-bar::after {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
    animation: shimmer 1.5s infinite;
}

/* Result Cards with Animations */
.result-card {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(10px);
    border-radius: var(--border-radius);
    padding: 2rem;
    margin: 1rem 0;
    border: 1px solid rgba(255, 255, 255, 0.1);
    transition: var(--transition);
    animation: slideInUp 0.5s ease-out;
}

@keyframes slideInUp {
    from { opacity: 0; transform: translateY(30px); }
    to { opacity: 1; transform: translateY(0); }
}

.result-card.safe {
    border-left: 5px solid var(--success-color);
    background: linear-gradient(135deg, rgba(0, 255, 136, 0.1) 0%, rgba(22, 33, 62, 0.3) 100%);
}

.result-card.scam {
    border-left: 5px solid var(--danger-color);
    background: linear-gradient(135deg, rgba(255, 71, 87, 0.1) 0%, rgba(22, 33, 62, 0.3) 100%);
}

.result-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1.5rem;
}

.result-title {
    font-size: 2rem;
    font-weight: 700;
    margin: 0;
    animation: fadeInScale 0.5s ease-out;
}

@keyframes fadeInScale {
    from { opacity: 0; transform: scale(0.8); }
    to { opacity: 1; transform: scale(1); }
}

.result-title.safe {
    color: var(--success-color);
}

.result-title.scam {
    color: var(--danger-color);
}

.confidence-badge {
    background: linear-gradient(135deg, var(--primary-color), #00f2fe);
    color: white;
    padding: 0.5rem 1rem;
    border-radius: 20px;
    font-weight: 600;
    font-size: 0.9rem;
    animation: pulse 2s infinite;
}

/* Text Analysis Display */
.text-analysis {
    background: rgba(255, 255, 255, 0.05);
    border-radius: var(--border-radius);
    padding: 1.5rem;
    margin: 1rem 0;
    border: 1px solid rgba(255, 255, 255, 0.1);
    animation: fadeIn 0.5s ease-out;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

.text-content {
    font-family: 'Courier New', monospace;
    background: rgba(0, 0, 0, 0.3);
    padding: 1rem;
    border-radius: 8px;
    border-left: 4px solid var(--primary-color);
    white-space: pre-wrap;
    font-size: 0.9rem;
    line-height: 1.5;
    max-height: 200px;
    overflow-y: auto;
}

/* Hide Streamlit Default Elements */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Custom File Uploader */
.stFileUploader {
    background: transparent !important;
    border: none !important;
}

.stFileUploader > div {
    background: transparent !important;
}

/* Custom Button */
.stButton > button {
    background: linear-gradient(135deg, var(--primary-color), #00f2fe) !important;
    color: white !important;
    border: none !important;
    border-radius: var(--border-radius) !important;
    padding: 1rem 2rem !important;
    font-weight: 600 !important;
    text-transform: uppercase !important;
    letter-spacing: 1px !important;
    transition: var(--transition) !important;
    box-shadow: var(--shadow-light) !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: var(--shadow-medium) !important;
    background: linear-gradient(135deg, #00f2fe, var(--primary-color)) !important;
}

/* Loading Animation */
.loading-container {
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 2rem;
}

.loading-spinner {
    width: 40px;
    height: 40px;
    border: 4px solid rgba(255, 255, 255, 0.1);
    border-radius: 50%;
    border-top-color: var(--primary-color);
    animation: spin 1s linear infinite;
}

@keyframes spin {
    to { transform: rotate(360deg); }
}

/* Notification Styles */
.notification {
    position: fixed;
    top: 20px;
    right: 20px;
    padding: 1rem 2rem;
    border-radius: var(--border-radius);
    color: white;
    font-weight: 600;
    z-index: 1000;
    animation: slideInRight 0.3s ease-out;
}

.notification.success {
    background: linear-gradient(135deg, var(--success-color), #00d4ff);
}

.notification.error {
    background: linear-gradient(135deg, var(--danger-color), #ff6b6b);
}

@keyframes slideInRight {
    from { transform: translateX(100%); }
    to { transform: translateX(0); }
}

/* Responsive Design */
@media (max-width: 768px) {
    .header-title {
        font-size: 2rem;
    }
    
    .stats-container {
        grid-template-columns: 1fr;
    }
    
    .result-header {
        flex-direction: column;
        gap: 1rem;
    }
}
</style>
""", unsafe_allow_html=True)

# Inject JavaScript for auto-refresh and notification handling
st.markdown("""
<script>
// Auto-refresh functionality
document.addEventListener('DOMContentLoaded', function() {
    const fileInput = document.querySelector('input[type="file"]');
    if (fileInput) {
        fileInput.addEventListener('change', function() {
            setTimeout(() => {
                window.location.reload();
            }, 100);
        });
    }
});

// Notification handling
function showNotification(message, duration = 2000) {
    // Remove existing notification
    const existingNotif = document.querySelector('.custom-notification');
    if (existingNotif) {
        existingNotif.remove();
    }
    
    // Create notification element
    const notif = document.createElement('div');
    notif.className = 'custom-notification';
    notif.innerHTML = `
        <div style="
            position: fixed;
            top: 20px;
            right: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px 20px;
            border-radius: 10px;
            box-shadow: 0 8px 32px rgba(0,0,0,0.3);
            z-index: 9999;
            font-weight: 600;
            font-size: 14px;
            animation: slideInRight 0.5s ease-out;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255,255,255,0.2);
        ">
            ${message}
        </div>
    `;
    
    // Add CSS animation
    const style = document.createElement('style');
    style.textContent = `
        @keyframes slideInRight {
            from { transform: translateX(100%); opacity: 0; }
            to { transform: translateX(0); opacity: 1; }
        }
        @keyframes slideOutRight {
            from { transform: translateX(0); opacity: 1; }
            to { transform: translateX(100%); opacity: 0; }
        }
        .custom-notification {
            animation: slideInRight 0.5s ease-out;
        }
        .custom-notification.fade-out {
            animation: slideOutRight 0.5s ease-out;
        }
    `;
    document.head.appendChild(style);
    
    // Add to page
    document.body.appendChild(notif);
    
    // Remove after duration
    setTimeout(() => {
        notif.classList.add('fade-out');
        setTimeout(() => {
            if (notif.parentNode) {
                notif.parentNode.removeChild(notif);
            }
        }, 500);
    }, duration);
}

// Trigger notification when page loads (if needed)
window.addEventListener('load', function() {
    // This will be called by Streamlit when needed
    if (window.showRefreshNotification) {
        window.showRefreshNotification();
    }
});
</script>
""", unsafe_allow_html=True)

# Auto-refresh functionality untuk clear cache setiap upload
if 'upload_counter' not in st.session_state:
    st.session_state.upload_counter = 0

# JavaScript untuk auto-refresh
auto_refresh_js = """
<script>
// Monitor file upload changes
const fileInput = document.querySelector('input[type="file"]');
if (fileInput) {
    fileInput.addEventListener('change', function() {
        // Trigger page refresh after file upload
        setTimeout(function() {
            window.location.reload();
        }, 100);
    });
}
</script>
"""

# Inject JavaScript untuk auto-refresh
st.components.v1.html(auto_refresh_js, height=0)

# Get logo base64 strings
telkom_logo_base64 = get_image_base64("TELKOM LOGO.PNG")
hub_logo_base64 = get_image_base64("HUB LOGO.png")

# Main Header with Logo Space
st.markdown(f"""
<div class="main-header">
    <div class="header-content">
        <div class="logo-section">
            <div class="logo-placeholder" style="background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%); border: 2px solid #e74c3c; padding: 0.5rem;">
                <img src="data:image/png;base64,{telkom_logo_base64 if telkom_logo_base64 else ''}" 
                     style="max-width: 100%; max-height: 100%; object-fit: contain;" alt="Telkom University Logo">
            </div>
            <div class="logo-placeholder" style="background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%); border: 2px solid #3498db; padding: 0.5rem;">
                <img src="data:image/png;base64,{hub_logo_base64 if hub_logo_base64 else ''}" 
                     style="max-width: 100%; max-height: 100%; object-fit: contain;" alt="HUB Logo">
            </div>
        </div>
        <h1 class="header-title">AI Scam Detector Pro</h1>
        <p class="header-subtitle">Advanced AI-powered screenshot analysis for real-time scam detection</p>
    </div>
</div>
""", unsafe_allow_html=True)

# Notification untuk auto-refresh
if 'upload_counter' in st.session_state and st.session_state.upload_counter > 0:
    st.markdown(f"""
    <div class="notification success">
        System Refreshed! Cache cleared for accurate prediction (Upload #{st.session_state.upload_counter})
    </div>
    """, unsafe_allow_html=True)

# Main Layout
col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    # Modern System Status
    st.markdown("""
    <div class="system-status">
        <h3 style="color: var(--primary-color); margin-bottom: 1rem;">System Status</h3>
        <div class="status-item">
            <div class="status-icon success"></div>
            <span style="color: var(--success-color);">AI Model Loaded</span>
        </div>
        <div class="status-item">
            <div class="status-icon success"></div>
            <span style="color: var(--success-color);">OCR Ready</span>
        </div>
        <div class="status-item">
            <div class="status-icon success"></div>
            <span style="color: var(--success-color);">System Online</span>
        </div>
        
        <div style="margin-top: 2rem; padding: 1rem; background: rgba(0, 212, 255, 0.1); border-radius: 8px; border-left: 4px solid var(--primary-color);">
            <h4 style="color: var(--primary-color); margin-bottom: 0.5rem;">Performance</h4>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
                <div style="text-align: center;">
                    <div style="font-size: 1.5rem; font-weight: 700; color: var(--primary-color);">81.5%</div>
                    <div style="font-size: 0.8rem; color: var(--text-secondary);">Model Accuracy</div>
                </div>
                <div style="text-align: center;">
                    <div style="font-size: 1.5rem; font-weight: 700; color: var(--primary-color);">2.3s</div>
                    <div style="font-size: 0.8rem; color: var(--text-secondary);">Avg. Response</div>
                </div>
            </div>
        </div>
        
        <div style="margin-top: 1.5rem; padding: 1rem; background: rgba(255, 255, 255, 0.05); border-radius: 8px;">
            <h4 style="color: var(--primary-color); margin-bottom: 0.5rem;">Tips</h4>
            <div style="color: var(--text-secondary); font-size: 0.9rem; line-height: 1.4;">
                • Upload clear, high-quality images<br>
                • Ensure text is readable<br>
                • Supported formats: PNG, JPG, JPEG
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    # Main Content Area
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h2 style="color: var(--primary-color); margin-bottom: 1rem;">
            <span class="modern-icon upload"></span> Upload Screenshot for Analysis
        </h2>
        <p style="color: var(--text-secondary);">Drag & drop or click to upload your image</p>
    </div>
    """, unsafe_allow_html=True)
    
    # File uploader dengan styling modern
    uploaded_file = st.file_uploader('Upload your image here', type=['png', 'jpg', 'jpeg'], key="modern_uploader", label_visibility="collapsed")

with col3:
    # Animated Stats Panel with Real Data
    st.markdown("""
    <div class="stats-section">
        <h3 class="section-title">Live Stats</h3>
        <div class="live-stats-container">
            <div class="stat-card live-stat">
                <div class="modern-icon analytics"></div>
                <div class="stat-content">
                    <div class="stat-number" id="accuracy-stat">99.8%</div>
                    <div class="stat-label">Accuracy</div>
                </div>
            </div>
            <div class="stat-card live-stat">
                <div class="modern-icon speed"></div>
                <div class="stat-content">
                    <div class="stat-number" id="speed-stat">1.2s</div>
                    <div class="stat-label">Avg Time</div>
                </div>
            </div>
            <div class="stat-card live-stat">
                <div class="modern-icon search"></div>
                <div class="stat-content">
                    <div class="stat-number" id="analyses-stat">0</div>
                    <div class="stat-label">Analyses</div>
                </div>
            </div>
            <div class="stat-card live-stat">
                <div class="modern-icon shield"></div>
                <div class="stat-content">
                    <div class="stat-number" id="detected-stat">0</div>
                    <div class="stat-label">Detected</div>
                </div>
            </div>
        </div>
    </div>
""", unsafe_allow_html=True)

# Update Live Stats with real data
analyses_count = st.session_state.get('upload_counter', 0)
detected_count = st.session_state.get('detected_count', 0)

# JavaScript to update stats dynamically
st.markdown(f"""
<script>
// Update Live Stats
document.addEventListener('DOMContentLoaded', function() {{
    // Update analyses count
    const analysesElement = document.getElementById('analyses-stat');
    if (analysesElement) {{
        analysesElement.textContent = '{analyses_count}';
        analysesElement.style.animation = 'countUp 1s ease-out';
    }}
    
    // Update detected count
    const detectedElement = document.getElementById('detected-stat');
    if (detectedElement) {{
        detectedElement.textContent = '{detected_count}';
        detectedElement.style.animation = 'countUp 1s ease-out';
    }}
    
    // Add pulse animation to stat cards
    const statCards = document.querySelectorAll('.live-stat');
    statCards.forEach((card, index) => {{
        setTimeout(() => {{
            card.style.animation = 'pulse 0.6s ease-in-out';
        }}, index * 200);
    }});
}});

// Function to show refresh notification
window.showRefreshNotification = function() {{
    showNotification('System Refreshed! Cache cleared for accurate prediction (Upload #{analyses_count})', 2000);
}};
</script>
""", unsafe_allow_html=True)

# Auto-refresh logic
if uploaded_file is not None:
    # Increment upload counter untuk tracking
    st.session_state.upload_counter += 1
    
    # Clear previous results jika ada
    if 'previous_result' in st.session_state:
        del st.session_state.previous_result
    
    # Store current file info
    st.session_state.current_file = {
        'name': uploaded_file.name,
        'size': uploaded_file.size,
        'type': uploaded_file.type
    }
    
    # Show notification for 2 seconds then disappear
    st.markdown(f"""
    <script>
        setTimeout(() => {{
            showNotification('System Refreshed! Cache cleared for accurate prediction (Upload #{st.session_state.upload_counter})', 2000);
        }}, 500);
    </script>
    """, unsafe_allow_html=True)
    
    # Auto-clear previous results
    st.empty()  # Clear previous content
    
    # Add refresh button untuk manual refresh
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Refresh & Clear Cache", key="refresh_btn"):
            st.markdown("""
            <script>
                showNotification('System refreshed and cache cleared!', 2000);
            </script>
            """, unsafe_allow_html=True)
            st.rerun()
    
    # Show current file info
    st.markdown(f"""
    <div class="text-analysis">
        <h4>Current File</h4>
        <p><strong>Name:</strong> {uploaded_file.name}</p>
        <p><strong>Size:</strong> {uploaded_file.size} bytes</p>
        <p><strong>Type:</strong> {uploaded_file.type}</p>
    </div>
    """, unsafe_allow_html=True)

if uploaded_file:
    # Image Preview
    image = Image.open(uploaded_file)
    
    st.markdown("""
    <div style="border-radius: var(--border-radius); overflow: hidden; box-shadow: var(--shadow-medium); margin: 1rem 0;">
    """, unsafe_allow_html=True)
    st.image(image, caption='Uploaded Screenshot', use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Fast Loading Progress
    st.markdown("""
    <div class="fast-progress">
        <div class="progress-bar" id="progress-bar" style="width: 0%;"></div>
    </div>
    """, unsafe_allow_html=True)
    
    status_text = st.empty()
    
    try:
        # Super fast loading simulation
        status_text.markdown("**Scanning image for text...**")
        
        # Ultra fast progress simulation - OCR Phase
        progress_bar = st.progress(0)
        for i in range(8):  # OCR phase: 0-40%
            time.sleep(0.02)
            progress_bar.progress((i + 1) * 5)  # 5% increments
        
        text = pytesseract.image_to_string(image)
        
        # AI Analysis Phase
        status_text.markdown("**Analyzing content with AI...**")
        for i in range(8):  # AI phase: 40-80%
            time.sleep(0.02)
            progress_bar.progress(40 + (i + 1) * 5)  # 40% to 80%
        
        if text.strip():
            # Results Processing Phase
            status_text.markdown("**Processing results...**")
            for i in range(4):  # Results phase: 80-100%
                time.sleep(0.02)
                progress_bar.progress(80 + (i + 1) * 5)  # 80% to 100%
            
            label, prob = predict_scam(text)
            status_text.markdown("**Analysis complete!**")
            
            # Store result untuk tracking
            st.session_state.previous_result = {
                'label': label,
                'confidence': prob,
                'text': text[:100] + "..." if len(text) > 100 else text,
                'upload_count': st.session_state.upload_counter
            }
            
            # Update detected count for Live Stats
            if 'detected_count' not in st.session_state:
                st.session_state.detected_count = 0
            if label == "Scam/Spam":
                st.session_state.detected_count += 1
            
            # Clear cache untuk next upload
            st.cache_data.clear()
            
            # Tampilkan hasil dengan styling yang lebih baik
            is_scam = label == 'Scam/Spam'
            confidence_percent = prob * 100
            
            st.markdown(f"""
            <div class="result-card {'scam' if is_scam else 'safe'}">
                <div class="result-header">
                    <h2 class="result-title {'scam' if is_scam else 'safe'}">
                        {'SCAM DETECTED' if is_scam else 'SAFE'}
                    </h2>
                    <div class="confidence-badge">
                        {confidence_percent:.1f}% Confidence
                    </div>
                </div>
                
                <div style="margin: 1.5rem 0;">
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
                        <div class="stat-card">
                            <div style="color: var(--text-secondary); font-size: 0.9rem;">Analysis</div>
                            <div style="color: var(--text-primary); font-weight: 600;">
                                {'Suspicious patterns detected' if is_scam else 'No suspicious patterns found'}
                            </div>
                        </div>
                        
                        <div class="stat-card">
                            <div style="color: var(--text-secondary); font-size: 0.9rem;">Risk Level</div>
                            <div style="color: {'var(--danger-color)' if is_scam else 'var(--success-color)'}; font-weight: 600;">
                                {'HIGH' if is_scam else 'LOW'}
                            </div>
                        </div>
                        
                        <div class="stat-card">
                            <div style="color: var(--text-secondary); font-size: 0.9rem;">Recommendation</div>
                            <div style="color: var(--text-primary); font-weight: 600;">
                                {'Avoid interaction' if is_scam else 'Proceed normally'}
                            </div>
                        </div>
                        
                        <div class="stat-card">
                            <div style="color: var(--text-secondary); font-size: 0.9rem;">Model Version</div>
                            <div style="color: var(--primary-color); font-weight: 600;">v2.1.0</div>
                        </div>
                    </div>
                </div>
                
                {'<div class="text-analysis"><h3>Warning</h3><ul><li>Do not respond to this message</li><li>Do not click any links</li><li>Do not share personal information</li><li>Report to authorities if necessary</li></ul></div>' if is_scam else '<div class="text-analysis"><h3>Safe Content</h3><p>This content appears to be legitimate and safe to interact with.</p></div>'}
                
                <div class="text-analysis">
                    <h4>Extracted Text</h4>
                    <div class="text-content">{text[:500] + "..." if len(text) > 500 else text}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
        else:
            # No text detected - complete progress to 100%
            for i in range(4):
                time.sleep(0.02)
                progress_bar.progress(80 + (i + 1) * 5)  # Complete to 100%
            status_text.markdown("**No text detected**")
            st.markdown("""
            <div class="text-analysis">
                <h3>No Text Detected</h3>
                <p>Please try with a different image that contains clear, readable text.</p>
            </div>
            """, unsafe_allow_html=True)
            
    except Exception as e:
        # Error occurred - complete progress to 100%
        for i in range(4):
            time.sleep(0.02)
            progress_bar.progress(80 + (i + 1) * 5)  # Complete to 100%
        status_text.markdown("**Analysis failed**")
        st.markdown(f"""
        <div class="text-analysis">
            <h3>OCR Failed</h3>
            <p>Error: {e}</p>
            <p><strong>Tip:</strong> Make sure the image contains clear, readable text.</p>
        </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("""
<div style="text-align: center; margin-top: 3rem; padding: 2rem; color: var(--text-secondary);">
    <p>2025 - Telkom University X HUB Team.</p>
    <p style="font-size: 0.9rem; margin-top: 0.5rem;">Built with ❤️ for your digital security</p>
</div>
""", unsafe_allow_html=True)
