from PIL import Image, ImageDraw, ImageFont
import os

base = r'c:\Users\202507011065\Documents\Nike-landing-page\personal-landing\assets'

# target size for placeholders
size = (400, 400)

for filename in os.listdir(base):
    if filename.lower().endswith('.svg'):
        name = os.path.splitext(filename)[0]
        webp_path = os.path.join(base, name + '.webp')
        if os.path.exists(webp_path):
            print('Exists:', webp_path)
            continue
        # create simple placeholder
        img = Image.new('RGBA', size, (240, 240, 240, 255))
        draw = ImageDraw.Draw(img)
        # draw a rounded rectangle or circle
        # center text
        text = 'IMAGE'
        try:
            font = ImageFont.truetype('arial.ttf', 40)
        except Exception:
            font = ImageFont.load_default()
        try:
            w, h = font.getsize(text)
        except Exception:
            bbox = draw.textbbox((0,0), text, font=font)
            w = bbox[2]-bbox[0]; h = bbox[3]-bbox[1]
        draw.text(((size[0]-w)/2, (size[1]-h)/2), text, fill=(100,100,100), font=font)
        img.save(webp_path, 'WEBP', quality=80)
        print('Created placeholder webp:', webp_path)
