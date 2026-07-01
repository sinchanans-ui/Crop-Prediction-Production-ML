# test_location.py
import sys
import os

print("Searching for qrcode module...")
found = False

for path in sys.path:
    qrcode_path = os.path.join(path, 'qrcode.py')
    if os.path.exists(qrcode_path):
        print(f"Found: {qrcode_path}")
        found = True

if not found:
    print("No qrcode.py file found in sys.path")
    
# Try to import
try:
    import qrcode
    print(f"\n✓ Successfully imported qrcode from: {qrcode.__file__}")
except Exception as e:
    print(f"\n✗ Import failed: {e}")