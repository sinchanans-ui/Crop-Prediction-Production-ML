# quick_test.py
import qrcode
print(f"QR Code version: {qrcode.__version__}")

# Test creating a QR code
qr = qrcode.QRCode(version=1, box_size=10, border=4)
qr.add_data("Test")
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")
print("✓ QR code created successfully")