"""Generate the original four-scene garden lesson video and caption track."""
from pathlib import Path
import math
import subprocess

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
FONT_DIRECTORY = Path('/usr/share/fonts/opentype/noto')
REGULAR = str(FONT_DIRECTORY / 'NotoSansCJK-Regular.ttc')
BOLD = str(FONT_DIRECTORY / 'NotoSansCJK-Bold.ttc')
FRAMES_PER_SECOND = 12
SCENE_SECONDS = 5
FRAMES_PER_SCENE = FRAMES_PER_SECOND * SCENE_SECONDS
SCENES = [
    ('观察', '记录日期、单位、植株高度。', '#c7e8cf'),
    ('表达', '比较两组数据，说明测量误差。', '#c9dfec'),
    ('判断', '用对照区分光照与水分的影响。', '#e5d6f1'),
    ('服事', '写一份别人读得懂、能照做的说明。', '#f1d7b3'),
]
FONT_LABEL = ImageFont.truetype(REGULAR, 22, index=2)
FONT_TITLE = ImageFont.truetype(BOLD, 58, index=2)
FONT_TEXT = ImageFont.truetype(REGULAR, 26, index=2)
FONT_FIGURE = ImageFont.truetype(REGULAR, 19, index=2)
INK = '#f5f4e8'
MUTED = '#b2d6ce'

def plant(draw, cx, bottom, height, color, swing):
    draw.line((cx, bottom, cx + swing, bottom - height), fill=color, width=5)
    for side, progress in [(-1, .55), (1, .72), (-1, .91)]:
        x = cx + side * 29 + swing * progress
        y = bottom - height * progress
        draw.ellipse((x-18, y-8, x+18, y+8), fill=color)
        draw.line((x, y, cx + swing * progress, y + 12), fill=color, width=4)
    draw.rounded_rectangle((cx-27, bottom-6, cx+27, bottom+35), radius=11, fill='#c5916d')

def frame(index):
    scene, tick = divmod(index, FRAMES_PER_SCENE)
    title, text, accent = SCENES[scene]
    image = Image.new('RGB', (864, 486), '#163833')
    draw = ImageDraw.Draw(image)
    draw.text((47, 42), '花园课堂  /  从观察到服事', font=FONT_LABEL, fill=MUTED)
    draw.text((45, 117), title, font=FONT_TITLE, fill=INK)
    draw.text((48, 217), text, font=FONT_TEXT, fill=accent)
    draw.rounded_rectangle((496, 80, 820, 391), 24, fill='#214742', outline='#528474', width=2)
    draw.line((535,330,780,330), fill='#87a59c', width=2)
    wave = 5 * math.sin(tick / 13)
    if scene < 3:
        plant(draw, 600, 317, 82 if scene == 0 else 102, '#addcb8', wave)
        plant(draw, 715, 317, 123 if scene == 0 else 145, '#e5c999', -wave)
        if scene == 0:
            for y in range(171, 317, 18):
                draw.line((544, y, 556, y), fill=INK, width=2)
            draw.line((544, 168, 544, 317), fill=INK, width=2)
        elif scene == 1:
            draw.text((567,166), '12 cm', font=FONT_FIGURE, fill=INK)
            draw.text((683,117), '16 cm', font=FONT_FIGURE, fill=INK)
        else:
            draw.ellipse((740,110,765,135), fill='#e5c999')
            draw.polygon([(553,112),(541,134),(566,134)], fill='#a1d1e8')
            draw.text((570,113), '水量', font=FONT_FIGURE, fill=INK)
            draw.text((680,113), '光照', font=FONT_FIGURE, fill=INK)
    else:
        draw.rounded_rectangle((542,126,771,341), 16, fill=INK)
        for row, caption in enumerate(('先观察', '再测量', '记录变化')):
            y = 161 + row * 55
            draw.ellipse((571,y+4,588,y+21), outline='#246b56', width=3)
            draw.line((574,y+13,579,y+17,587,y+7), fill='#246b56', width=2)
            draw.text((608,y), caption, font=FONT_FIGURE, fill='#163833')
    for number, (label, _, color) in enumerate(SCENES):
        x = 48 + 195 * number
        draw.rounded_rectangle((x,420,x+172,428), 4, fill=color if number<=scene else '#3f625b')
        draw.text((x,438), label, font=FONT_FIGURE, fill=color if number==scene else MUTED)
    return image

frame(0).save(ROOT / 'garden-poster.webp', quality=82)
captions = ['WEBVTT', '']
for scene, (title, text, _) in enumerate(SCENES):
    captions += [f'00:00:{scene*5:02}.000 --> 00:00:{(scene+1)*5:02}.000', title+'。'+text, '']
(ROOT / 'garden-study.vtt').write_text('\n'.join(captions), encoding='utf-8')
subprocess.run([
    'ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
    '-s', '864x486', '-r', str(FRAMES_PER_SECOND), '-i', 'pipe:0',
    '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24',
    '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(ROOT / 'garden-study.mp4'),
], input=b''.join(frame(number).tobytes() for number in range(4 * FRAMES_PER_SCENE)), check=True)
