# download_flags.py
import os
import requests
from PIL import Image
from io import BytesIO

# Create flags directory
os.makedirs('static/flags', exist_ok=True)

# Flag configurations
flags = {
    'us': 'United States',
    'in': 'India',
    'es': 'Spain',
    'fr': 'France',
    'de': 'Germany',
    'it': 'Italy',
    'pt': 'Portugal',
    'ru': 'Russia',
    'cn': 'China',
    'jp': 'Japan',
    'kr': 'South Korea',
    'sa': 'Saudi Arabia',
    'bd': 'Bangladesh'
}

print("Downloading flag icons...")

for country_code, country_name in flags.items():
    try:
        # URL for flag image (using countryflags.io)
        url = f'https://www.countryflags.io/{country_code}/flat/64.png'
        
        # Download image
        response = requests.get(url)
        
        if response.status_code == 200:
            # Open image and resize to 20x15 for compact display
            img = Image.open(BytesIO(response.content))
            img = img.resize((20, 15), Image.Resampling.LANCZOS)
            
            # Save to file
            filepath = f'static/flags/{country_code}.png'
            img.save(filepath, 'PNG')
            print(f"✓ Downloaded: {country_code}.png ({country_name})")
        else:
            print(f"✗ Failed: {country_code}.png")
            
    except Exception as e:
        print(f"✗ Error downloading {country_code}.png: {e}")

print("\nDone! Flags saved to static/flags/")