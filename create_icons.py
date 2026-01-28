"""
Simple script to create placeholder icons for the launcher
"""
from PIL import Image, ImageDraw, ImageFont
import os

# Create icons directory if it doesn't exist
icons_dir = "ui/icons"
os.makedirs(icons_dir, exist_ok=True)

# Icon configurations (name, emoji, background_color)
icons = [
    ("vscode", "💻", "#007ACC"),
    ("whatsapp", "💬", "#25D366"),
    ("youtube", "📺", "#FF0000"),
    ("antigravity", "🤖", "#9C27B0"),
    ("excel", "📊", "#217346"),
    ("powerpoint", "📽️", "#D24726"),
    ("chrome", "🌐", "#4285F4"),
    ("brave", "🦁", "#FB542B"),
    ("downloads", "📥", "#2196F3"),
    ("folders", "📁", "#FFC107"),
    ("calculator", "🔢", "#607D8B"),
    ("settings", "⚙️", "#757575")
]

def create_icon(filename, emoji, bg_color, size=256):
    """Create a simple icon with emoji and background color"""
    # Create image with background color
    img = Image.new('RGB', (size, size), bg_color)
    draw = ImageDraw.Draw(img)
    
    # Try to add emoji text (may not work on all systems)
    try:
        # Use a large font size for the emoji
        font_size = int(size * 0.6)
        font = ImageFont.truetype("seguiemj.ttf", font_size)
    except:
        # Fallback to default font
        try:
            font = ImageFont.truetype("arial.ttf", int(size * 0.4))
        except:
            font = ImageFont.load_default()
    
    # Draw emoji in center
    bbox = draw.textbbox((0, 0), emoji, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (size - text_width) // 2 - bbox[0]
    y = (size - text_height) // 2 - bbox[1]
    
    draw.text((x, y), emoji, font=font, fill='white', embedded_color=True)
    
    # Add rounded corners
    mask = Image.new('L', (size, size), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle([(0, 0), (size, size)], radius=int(size*0.15), fill=255)
    
    # Apply mask
    output = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    output.paste(img, (0, 0))
    output.putalpha(mask)
    
    # Save icon
    filepath = os.path.join(icons_dir, f"{filename}.png")
    output.save(filepath)
    print(f"✅ Created: {filepath}")

# Generate all icons
print("🎨 Generating app icons...")
for filename, emoji, bg_color in icons:
    create_icon(filename, emoji, bg_color)

print("\n✨ All icons created successfully!")
