import os
from PIL import Image
import cairosvg

base = r'c:\Users\202507011065\Documents\Nike-landing-page\personal-landing\assets'

# Convert the small original JPEG to webp
jpgs = ['inst-1.jpg']
for name in jpgs:
    src = os.path.join(base, name)
    if not os.path.exists(src):
        print('MISSING:', src)
        continue
    out = os.path.splitext(src)[0] + '.webp'
    try:
        with Image.open(src) as im:
            im = im.convert('RGB')
            im.save(out, 'WEBP', quality=80, method=6)
        print('Saved:', out)
    except Exception as e:
        print('ERROR converting', src, e)

# Convert SVG placeholders to webp by rendering PNG via cairosvg then saving as WEBP
for filename in os.listdir(base):
    if filename.lower().endswith('.svg'):
        svg_path = os.path.join(base, filename)
        png_path = os.path.splitext(svg_path)[0] + '.png'
        webp_path = os.path.splitext(svg_path)[0] + '.webp'
        try:
            # render to PNG (default size) - cairosvg will render at intrinsic SVG size
            cairosvg.svg2png(url=svg_path, write_to=png_path)
            with Image.open(png_path) as im:
                im = im.convert('RGBA')
                im.save(webp_path, 'WEBP', quality=80, method=6)
            os.remove(png_path)
            print('Saved:', webp_path)
        except Exception as e:
            print('ERROR converting', svg_path, e)
