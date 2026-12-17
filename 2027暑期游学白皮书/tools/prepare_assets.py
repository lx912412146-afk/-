"""Prepare the photos used by source/index.html.

Usage:
  pdfimages -all -p 西班牙夏令营.pdf img/im          # poppler; gives img/im-PPP-NNN.jpg / .tif
  python prepare_assets.py img source/assets commons

img/      images extracted from the original camp brochure (most are CMYK JPEGs stored inverted)
commons/  four photos from Wikimedia Commons, saved under these names:
  salcap.jpg  "Salamanca Capital - 131 (31407273045).jpg"                    Luis Rogelio HM, CC BY-SA 2.0
  facade.jpg  "Portugal e Espanha DSC04626 (25943461962).jpg"                Bernardo Baggio, CC BY 2.0
  puente.jpg  "Salamanca, Puente Romano - 54013231433.jpg"                   liakada-web, CC BY 2.0
  avila.jpg   "Avila with its 11th - 14th cent. walls (4) (29278899612).jpg" Richard Mortel, CC BY 2.0
"""
import sys
from PIL import Image, ImageChops

I, A, C = sys.argv[1], sys.argv[2], sys.argv[3]


def load(n, ext='jpg'):
    im = Image.open(f'{I}/im-{n}.{ext}')
    if im.mode == 'CMYK' and ext == 'jpg':      # Adobe CMYK JPEG: channels are stored inverted
        im = ImageChops.invert(im)
    return im.convert('RGB')


def save(im, name, maxw=2000, q=88):
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(f'{A}/{name}.jpg', quality=q, optimize=True, progressive=True)
    print(name, im.size, end='  ')


def frac(im, x0, y0, x1, y1):
    w, h = im.size
    return im.crop((round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)))


ORIG = {
    # classroom and students
    '003-005': 'group', '007-103': 'class1', '007-105': 'class2', '007-106': 'riverside', '007-107': 'class3',
    '004-070': 'whiteboard', '004-071': 'piano', '004-072': 'dance',
    # arrival
    '004-055': 'air_passport', '004-053': 'air_belt', '004-052': 'air_exit', '004-054': 'bus_salamanca',
    # Salamanca
    '004-062': 'sal_uni', '004-063': 'sal_catin', '004-064': 'sal_plaza', '004-065': 'sal_esteban',
    '004-066': 'sal_bridge', '004-067': 'sal_garden', '004-068': 'sal_conchas', '004-069': 'sal_library',
    '004-074': 'sal_cat_ext', '004-075': 'sal_carving', '006-097': 'sal_cat',
    # excursions and Madrid
    '005-082': 'golf', '005-083': 'stage', '005-084': 'seg_alcazar', '005-085': 'toledo_view', '005-086': 'avila_tram',
    '003-009': 'aqueduct', '006-100': 'aqueduct2', '006-098': 'toledo_cat', '006-101': 'palace',
    '005-087': 'mad_palace', '005-088': 'mad_plaza', '005-092': 'mad_sol', '005-093': 'mad_retiro',
    # culture and food
    '005-078': 'flamenco', '005-077': 'paella', '005-080': 'churros', '005-081': 'arroz',
    '005-095': 'bacalao', '005-096': 'zarzuela',
}
for n, name in ORIG.items():
    save(load(n), name)

# Wikimedia Commons photos
save(Image.open(f'{C}/salcap.jpg').convert('RGB'), 'cover', maxw=2600)
save(frac(Image.open(f'{C}/avila.jpg').convert('RGB'), 0.0, 0.25, 1.0, 0.96), 'avila', maxw=2600)
save(Image.open(f'{C}/facade.jpg').convert('RGB'), 'sal_facade', maxw=2000)
save(Image.open(f'{C}/puente.jpg').convert('RGB'), 'sal_night', maxw=2400)

# WeChat QR code: a CMYK TIFF (not inverted); converted to RGB pixel for pixel, saved lossless
Image.open(f'{I}/im-008-111.tif').convert('RGB').save(f'{A}/qr.png')
print('qr', Image.open(f'{A}/qr.png').size)
