from PIL import Image, ImageDraw, ImageFont
import os

def create_test_image(text, filename, bg_color=(255, 255, 255), text_color=(0, 0, 0), size=(800, 400)):
    """Create a test image with specified text"""
    # Create image
    img = Image.new('RGB', size, bg_color)
    draw = ImageDraw.Draw(img)
    
    # Try to use a default font, fallback to basic if not available
    try:
        font = ImageFont.truetype("arial.ttf", 24)
    except:
        font = ImageFont.load_default()
    
    # Calculate text position (center)
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (size[0] - text_width) // 2
    y = (size[1] - text_height) // 2
    
    # Draw text
    draw.text((x, y), text, fill=text_color, font=font)
    
    # Save image
    img.save(f"test-images/{filename}")
    print(f"✅ Created: {filename}")

def main():
    # Create test-images directory if it doesn't exist
    os.makedirs("test-images", exist_ok=True)
    
    # Test Case 1: Legitimate Bank Email
    legitimate_text = """Dear John Smith,

Your monthly statement is ready for review.
Account: ****1234
Balance: $2,450.67

This is a legitimate notification from your bank.
No action required.

Best regards,
Your Bank Team"""
    
    create_test_image(legitimate_text, "legitimate_bank_email.png", 
                     bg_color=(240, 248, 255), text_color=(25, 25, 112))
    
    # Test Case 2: Scam Email
    scam_text = """URGENT: Account Suspension Notice

Dear Customer,

We have detected unusual activity on your account.
Your account has been temporarily suspended.

CLICK HERE TO VERIFY NOW
⚠️ IMMEDIATE ACTION REQUIRED ⚠️

If you don't verify within 24 hours,
your account will be permanently closed."""
    
    create_test_image(scam_text, "scam_email.png", 
                     bg_color=(255, 240, 240), text_color=(139, 0, 0))
    
    # Test Case 3: Sign-In Confirmation (Safe)
    signin_text = """Sign-In Confirmation

Dear John Smith,

A sign-in to your account was detected.
If this was you, please confirm below.

CONFIRM SIGN-IN

If you didn't sign in, please contact support.

Sincerely,
Your Bank Team"""
    
    create_test_image(signin_text, "signin_confirmation_safe.png", 
                     bg_color=(240, 255, 240), text_color=(0, 100, 0))
    
    # Test Case 4: Generic Scam
    generic_scam_text = """🎉 CONGRATULATIONS! 🎉

You've won $1,000,000!

Click here to claim your prize:
👉 CLAIM NOW 👈

Limited time offer!
Don't miss this opportunity!"""
    
    create_test_image(generic_scam_text, "generic_scam.png", 
                     bg_color=(255, 255, 200), text_color=(255, 69, 0))
    
    # Test Case 5: Legitimate Notification
    legitimate_notif_text = """Your Order Has Been Shipped

Order #12345
Estimated Delivery: 3-5 business days

Track your package:
https://legitimate-tracking.com

Thank you for your purchase!"""
    
    create_test_image(legitimate_notif_text, "legitimate_notification.png", 
                     bg_color=(255, 255, 255), text_color=(0, 0, 0))
    
    print("\n🎯 Test Images Created Successfully!")
    print("📁 Check the 'test-images' folder for:")
    print("   • legitimate_bank_email.png")
    print("   • scam_email.png") 
    print("   • signin_confirmation_safe.png")
    print("   • generic_scam.png")
    print("   • legitimate_notification.png")
    print("\n🚀 You can now upload these images to test your scam detector!")

if __name__ == "__main__":
    main() 