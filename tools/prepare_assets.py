"""Prepare the photos used by source/index.html from the images of the original brochure.

Usage:
  pdfimages -all -p 原版项目书.pdf img/im        # poppler; gives img/im-PPP-NNN.jpg
  python prepare_assets.py img source/assets

Every crop is a fraction of the extracted image (x0, y0, x1, y1), except the library photo,
which is cut inside its white ring. Two admission letters get a mosaic over personal data.
"""
import sys
from PIL import Image, ImageFilter

I, A = sys.argv[1], sys.argv[2]


def load(n):
    return Image.open(f'{I}/im-{n}.jpg').convert('RGB')


def save(im, name, maxw=2000, q=90):
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(f'{A}/{name}.jpg', quality=q, optimize=True, progressive=True)
    print(name, im.size)


def frac(im, x0, y0, x1, y1):
    w, h = im.size
    return im.crop((round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)))


def mosaic(im, box, cell=9):
    r = im.crop(box)
    w, h = r.size
    r = r.resize((max(1, w // cell), max(1, h // cell)), Image.BILINEAR)
    r = r.resize((w, h), Image.NEAREST).filter(ImageFilter.GaussianBlur(2))
    im.paste(r, box)


# whole photos
PLAIN = [('015-127', 'cover'),
         ('005-038', 'dorm1'), ('005-039', 'dorm2'), ('005-040', 'dorm3'), ('005-041', 'dorm4'), ('005-042', 'dorm5'),
         ('006-045', 'life1'), ('006-047', 'life3'), ('006-048', 'life4'), ('006-049', 'life5'),
         ('006-050', 'life6'), ('006-052', 'life7'),
         ('010-071', 'online2'), ('010-072', 'online3'), ('010-074', 'online5'), ('010-075', 'online6'),
         ('014-126', 'avila'), ('018-136', 'peniscola'),
         ('023-169', 'market1'), ('023-170', 'market2'), ('023-171', 'market3'), ('023-172', 'market4'),
         ('022-166', 'cert1'), ('022-167', 'cert2'), ('022-168', 'cert3'),
         ('021-148', 'letter_tecno'), ('021-149', 'letter_usc'), ('021-150', 'letter_usc2'), ('021-152', 'letter_uah')]
for n, name in PLAIN:
    save(load(n), name)
save(load('006-046').rotate(-90, expand=True), 'life2')

# Alicante: the original photo is tilted, its top-left corner is black
save(frac(load('003-020'), 0.012, 0.1505, 1.0, 0.70), 'alicante')

# library: inside the white ring of the round cut-out (ring centre 428.5, 466; inner radius about 365 px)
save(load('017-134').crop((73, 111, 783, 821)), 'library')

# university photos cut out of the original profile pages, without the page's title bar or white margins
UNI = [('016-128', 'sal_patio', 0.523, 0.637, 0.922, 0.978),
       ('019-139', 'uah', 0.06, 0.637, 0.51, 0.947),
       ('019-140', 'uam', 0.535, 0.1393, 0.922, 0.312),
       ('019-141', 'ugr', 0.535, 0.1393, 0.922, 0.312),
       ('019-142', 'us', 0.06, 0.68, 0.51, 0.955),
       ('020-143', 'upm', 0.535, 0.1393, 0.922, 0.312),
       ('020-144', 'ucm', 0.06, 0.60, 0.51, 0.948),
       ('020-145', 'uc3m', 0.523, 0.6768, 0.918, 0.9852),
       ('020-146', 'ub', 0.527, 0.6615, 0.922, 0.99)]
for n, name, *f in UNI:
    save(frac(load(n), *f), name)

# admission letters: hide the student's name (UAB) and the activation code (UCM)
im = load('021-147')
mosaic(im, (534, 700, 724, 733))
save(im, 'letter_uab')
im = load('021-153')
mosaic(im, (474, 1444, 596, 1478))
save(im, 'letter_ucm')

# WeChat QR code: pixels kept exactly, lossless
Image.open(f'{I}/im-025-188.jpg').save(f'{A}/qr.png')
print('qr', Image.open(f'{A}/qr.png').size)
