# create_simple_flags.py
from PIL import Image, ImageDraw
import os

# Create flags directory
os.makedirs('static/flags', exist_ok=True)

# Flag colors (simplified representations)
flag_colors = {
    'us': ('#3C3B6E', '#B22234', '#FFFFFF'),  # USA - Blue, Red, White
    'in': ('#FF9933', '#FFFFFF', '#138808'),  # India - Orange, White, Green
    'es': ('#AA151B', '#F1BF00'),            # Spain - Red, Yellow
    'fr': ('#002395', '#FFFFFF', '#ED2939'), # France - Blue, White, Red
    'de': ('#000000', '#DD0000', '#FFCE00'), # Germany - Black, Red, Yellow
    'it': ('#009246', '#FFFFFF', '#CE2B37'), # Italy - Green, White, Red
    'pt': ('#006600', '#FF0000'),            # Portugal - Green, Red
    'ru': ('#FFFFFF', '#0039A6', '#D52B1E'), # Russia - White, Blue, Red
    'cn': ('#DE2910', '#FFDE00'),            # China - Red, Yellow
    'jp': ('#FFFFFF', '#BC002D'),            # Japan - White, Red
    'kr': ('#FFFFFF', '#000000', '#CD2E3A', '#0047A0'), # Korea
    'sa': ('#006C35', '#FFFFFF'),            # Saudi Arabia - Green, White
    'bd': ('#006A4E', '#F42A41')             # Bangladesh - Green, Red
}

# Flag patterns
flag_patterns = {
    'us': 'stripes',      # Stripes
    'in': 'tricolor',     # Three horizontal stripes
    'es': 'tricolor',     # Three horizontal stripes
    'fr': 'vertical',     # Three vertical stripes
    'de': 'horizontal',   # Three horizontal stripes
    'it': 'vertical',     # Three vertical stripes
    'pt': 'vertical',     # Two vertical stripes
    'ru': 'horizontal',   # Three horizontal stripes
    'cn': 'solid',        # Solid with star (simplified)
    'jp': 'circle',       # Circle on solid
    'kr': 'symbol',       # Complex (simplified)
    'sa': 'solid',        # Solid with text (simplified)
    'bd': 'circle'        # Circle on solid
}

print("Creating simple flag icons...")

for country_code, colors in flag_colors.items():
    # Create image
    img = Image.new('RGB', (20, 15), color='#FFFFFF')
    draw = ImageDraw.Draw(img)
    
    pattern = flag_patterns.get(country_code, 'solid')
    
    if pattern == 'solid':
        # Solid color flag
        draw.rectangle([0, 0, 20, 15], fill=colors[0])
        
    elif pattern == 'horizontal':
        # Horizontal stripes
        stripe_height = 15 // len(colors)
        for i, color in enumerate(colors):
            y1 = i * stripe_height
            y2 = (i + 1) * stripe_height
            draw.rectangle([0, y1, 20, y2], fill=color)
            
    elif pattern == 'vertical':
        # Vertical stripes
        stripe_width = 20 // len(colors)
        for i, color in enumerate(colors):
            x1 = i * stripe_width
            x2 = (i + 1) * stripe_width
            draw.rectangle([x1, 0, x2, 15], fill=color)
            
    elif pattern == 'stripes':
        # USA-style stripes (13 stripes)
        stripe_height = 15 // 13
        for i in range(13):
            color = colors[0] if i % 2 == 0 else colors[1]  # Red and white stripes
            y1 = i * stripe_height
            y2 = (i + 1) * stripe_height
            draw.rectangle([0, y1, 20, y2], fill=color)
        # Blue canton
        draw.rectangle([0, 0, 8, 7], fill=colors[2])
        
    elif pattern == 'circle':
        # Japan-style circle flag
        draw.rectangle([0, 0, 20, 15], fill=colors[0])
        draw.ellipse([5, 3, 15, 13], fill=colors[1])
        
    elif pattern == 'tricolor':
        # Three equal stripes
        for i, color in enumerate(colors):
            y1 = i * 5
            y2 = (i + 1) * 5
            draw.rectangle([0, y1, 20, y2], fill=color)
    
    # Save image
    filepath = f'static/flags/{country_code}.png'
    img.save(filepath, 'PNG')
    print(f"✓ Created: {country_code}.png")

print("\nDone! Simple flags created in static/flags/")