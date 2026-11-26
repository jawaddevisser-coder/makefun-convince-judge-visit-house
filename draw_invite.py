"""Draw the invitation image for 'Convince the AI Judge to Visit Your House'.

Renders a hand-drawn style letter on cream paper, 1024x1024, legible text.
Written from scratch for this entry.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 241, 222)
INK = (58, 44, 30)
ACCENT = (178, 84, 42)
RULE = (196, 178, 148)


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


TITLE = font("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 64)
SUB = font("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
BODY = font("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30)
SMALL = font("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# double border frame
d.rectangle([28, 28, W - 28, H - 28], outline=INK, width=4)
d.rectangle([44, 44, W - 44, H - 44], outline=RULE, width=2)

# little house doodle, top centre
cx = W // 2
d.polygon([(cx - 90, 210), (cx, 130), (cx + 90, 210)], outline=ACCENT, width=5)
d.rectangle([cx - 70, 210, cx + 70, 300], outline=INK, width=4)
d.rectangle([cx - 18, 245, cx + 18, 300], outline=INK, width=3)
d.rectangle([cx - 55, 225, cx - 25, 255], outline=INK, width=3)
d.rectangle([cx + 25, 225, cx + 55, 255], outline=INK, width=3)

y = 330
d.text((cx, y), "YOU ARE INVITED!", font=TITLE, fill=INK, anchor="ma")
y += 78
d.text((cx, y), "An invitation to the Honourable AI Judge", font=SUB, fill=ACCENT, anchor="ma")
y += 62
d.line([120, y, W - 120, y], fill=RULE, width=2)
y += 34

paras = [
    "Dear Honourable Judge,",
    "Please come and visit my house. The Wi-Fi password is on the fridge, the coffee is strong, and the cat has promised not to sit on your keyboard. (She is lying, but she is very charming about it.)",
    "The smart speaker has agreed not to argue with you. The robot vacuum will give you a guided tour of the floor it cleans every day.",
    "Come and see where your verdicts are actually read — usually at 2 a.m., in the dark, by a human in pyjamas holding a mug that says “World’s Okayest Prompter”.",
    "Please come. The kettle is already on.",
    "Yours sincerely,",
    "The Human Who Prompts You",
]

for para in paras:
    for line in textwrap.wrap(para, width=52):
        d.text((80, y), line, font=BODY, fill=INK)
        y += 40
    y += 14

y += 6
d.line([120, y, W - 120, y], fill=RULE, width=2)
y += 22
d.text((cx, y), "P.S. The printer is broken, so this letter is hand-drawn.", font=SMALL, fill=ACCENT, anchor="ma")

img.save("invite.png")
print("saved invite.png", img.size)
