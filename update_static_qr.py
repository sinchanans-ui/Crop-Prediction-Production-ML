# update_static_qr.py
import qrcode
import os

# Create the static/images folder if it doesn't exist
os.makedirs('static/images', exist_ok=True)

# Create QR code with network IP
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

# Use your network IP
qr.add_data('http://192.168.49.45:5000')
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save('static/images/qr-code.png')

print("✅ Static QR code updated with network IP: http://192.168.49.45:5000")
print("📁 Saved to: static/images/qr-code.png")