from PIL import Image
import os

base = r'c:\Users\202507011065\Documents\Nike-landing-page\personal-landing\assets'
names = ['inst-1-400.jpg','inst-1-800.jpg']

for name in names:
    src = os.path.join(base, name)
    if not os.path.exists(src):
        print('MISSING:', src)
        continue
    out_name = os.path.splitext(name)[0] + '.webp'
    out = os.path.join(base, out_name)
    try:
        with Image.open(src) as im:
            im = im.convert('RGB')
            im.save(out, 'WEBP', quality=80, method=6)
        print('Saved:', out)
    except Exception as e:
        print('ERROR converting', src, e)
