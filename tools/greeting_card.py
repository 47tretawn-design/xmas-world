import json, boto3
from PIL import Image, ImageDraw, ImageFont, ImageFilter
# Builds the Christmas/New Year greeting image from a London night wallpaper and uploads it to the CDN.
B = '/srv/etsylister/'
src = Image.open(B + 'work/london2/wall05.jpg').convert('RGB')
W, H = 1080, 1350
s = max(W / src.width, H / src.height)
im = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
ov = Image.new('L', (W, H))
d = ImageDraw.Draw(ov)
for y in range(H):
    d.line([(0, y), (W, y)], fill=int(120 + 90 * abs(y - H * 0.55) / (H * 0.55)))
im = Image.composite(Image.new('RGB', (W, H), (8, 14, 40)), im, ov)
d = ImageDraw.Draw(im)
gv = lambda n: ImageFont.truetype(B + 'fonts/GreatVibes-Regular.ttf', n)
pp = lambda n: ImageFont.truetype(B + 'fonts/Poppins-Bold.ttf', n)
GOLD = (232, 196, 92)

def c(y, t, f, fill=(255, 255, 255), sh=True):
    w = d.textlength(t, font=f)
    if sh: d.text(((W - w) / 2 + 3, y + 3), t, font=f, fill=(0, 0, 0))
    d.text(((W - w) / 2, y), t, font=f, fill=fill)

c(250, 'Merry Christmas', gv(150), GOLD)
c(450, '& a Happy New Year', gv(96), (255, 255, 255))
c(620, '2027', pp(130), GOLD)
lines = ['Thank you for being part of Xmas-world.', 'Watch our website for special offers,', 'unique ornaments and souvenirs', 'from around the globe.']
for i, t in enumerate(lines):
    c(860 + i * 58, t, pp(38))
c(1180, 'www.xmas-world.com', pp(46), GOLD)
im.save('/tmp/greeting_2027.jpg', quality=92)
cf = json.load(open(B + 's3.json'))
s3 = boto3.client('s3', endpoint_url=cf['endpoint'], aws_access_key_id=cf['key'], aws_secret_access_key=cf['secret'], region_name='auto',
                  config=boto3.session.Config(s3={'addressing_style': 'path'}))
k = 'social/greeting_2027.jpg'
s3.upload_file('/tmp/greeting_2027.jpg', cf['bucket'], k, ExtraArgs={'ContentType': 'image/jpeg'})
print(cf['cdn'] + '/' + k)
