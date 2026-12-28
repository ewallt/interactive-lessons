"""Render a JSON scene list with Pillow and FFmpeg. See docs/workflows/in-chat-video.md."""
import argparse, json, random, subprocess
from pathlib import Path
import math as m
from PIL import Image, ImageDraw, ImageFont

G, T, W, N = '#ffcf82', '#80e3de', '#fff7e9', '#081b35'
FPS = 15

def label(d, y, text, size, color, limit):
    title = y == 280
    path = Path('/usr/share/fonts/truetype/artifacts') / (
        'playfair-display/PlayfairDisplay_400Regular_Italic.ttf' if title else 'lato/Lato_400Regular.ttf')
    fallback = 'DejaVuSerif-Italic.ttf' if title else 'DejaVuSans.ttf'
    for px in range(size, int(size*.8)-1, -1):
        font = ImageFont.truetype(str(path) if path.exists() else fallback, px)
        lines = []
        for paragraph in text.split('|'):
            line = ''
            for word in paragraph.split(' '):
                candidate = (line+' '+word).lstrip()
                if line and font.getlength(candidate)>646:
                    lines.append(line)
                    line = word
                else:
                    line = candidate
            lines.append(line)
        if len(lines)<=limit and all(font.getlength(line)<=646 for line in lines):
            for i,line in enumerate(lines):
                d.text((360,y+(i-(len(lines)-1)/2)*px*1.33),line,font=font,fill=color,anchor='mm')
            return
    raise ValueError('Shorten this text: '+text)

def draw(d, scene, u, t):
    """u is scene progress, t is elapsed seconds. Keep graphics between y=400 and 830."""
    kind = scene.get('visual','steps')
    if kind == 'steps':
        steps = scene['steps']
        if not 1 <= len(steps) <= 4:
            raise ValueError('Use 1–4 steps')
        for i, step in enumerate(steps):
            progress = min(1,max(0,u*len(steps)-i)*3)
            if progress:
                y = [442,520,735,813][i]
                d.line((50,y+30,50+620*progress,y+30),T,2)
                label(d,y,step,32,G,1)
    elif kind == 'bowls':
        for i in range(7):
            x = 96 + i * 88
            y = 515 + int(45 * m.cos(i * m.pi / 3))
            on = i <= int(u * 7)
            col = G if on else '#57718c'
            d.chord((x - 34, y - 34, x + 34, y + 34), 0, 180, fill=col)
            d.ellipse((x - 34, y - 8, x + 34, y + 8), N, col, 3)
            if on:
                for j in range(4):
                    h = y + 42 + int((t * 0.7 + j / 4) % 1 * (780 - y - 42))
                    d.line((x, h, x, h + 11), col, 3)
        for j in range(3):
            d.line([(x, 792 + 12 * j + 6 * m.sin(x / 28 + t * 2 + j)) for x in range(50, 671)], T, 3)
    elif kind in ('held','release','free','restore'):
        q = {'held':0,'release':min(1,u*2),'free':1,'restore':max(0,1-u*2)}[kind]
        for i in range(4):
            A = i * m.pi / 2
            for j in range(-3, 4):
                pts = []
                for z in range(155):
                    r = 165 + z - 142 * q
                    h = j * 13 + (6 + 12 * q) * m.sin(z / 23 + t * 3 + j * 0.3)
                    pts.append((360 + r * m.cos(A) - h * m.sin(A), 630 + 0.69 * (r * m.sin(A) + h * m.cos(A))))
                d.line(pts, '#ea896b' if q > 0.5 else '#548daa', 3)
            if q < 1:
                d.arc((210, 523, 510, 737), i * 90 - 42 * (1 - q), i * 90 + 42 * (1 - q), T, 7)
        d.ellipse((290, 560, 430, 700), '#103754', G, 3)
        for w in [27, 51]:
            d.ellipse((360 - w, 560, 360 + w, 700), '#103754', T, 2)
        for h in [-34, 0, 34]:
            w = m.sqrt(4900 - h * h)
            d.line((360 - w, 630 + h, 360 + w, 630 + h), T, 2)
    else:
        raise ValueError('Unknown visual: '+kind)

def render(args):
    data = json.loads(args.script.read_text(encoding='utf8'))
    scenes = data['scenes']
    counts = [round(s.get('seconds', data.get('seconds',7))*FPS) for s in scenes]
    if not counts or min(counts)<FPS:
        raise ValueError('Supply scenes of at least one second each')
    duration = sum(counts)/FPS
    bg = Image.new('RGB',(720,1280),N)
    rng = random.Random(2)
    for _ in range(225):
        bg.putpixel((rng.randrange(720),rng.randrange(1280)),(64,96,120))
    cards = []
    for scene in scenes:
        card = bg.copy()
        d = ImageDraw.Draw(card)
        label(d,110,data.get('series',''),22,T,1)
        label(d,280,scene['title'],62,G,2)
        label(d,950,scene['body'],37,W,4)
        label(d,1120,scene.get('source',''),23,T,1)
        draw(ImageDraw.Draw(card.copy()),scene,1,0)
        cards.append(card)
    cmd = 'ffmpeg -nostdin -loglevel error -n -f rawvideo -pix_fmt rgb24 -s 720x1280 -r 15 -i -'.split()
    if not args.silent:
        fade = min(3,duration/2)
        cmd += ['-stream_loop','-1','-i',args.music,'-af',f'volume=10dB,afade=t=out:st={duration-fade}:d={fade}','-c:a','aac']
    cmd += ['-t',str(duration),'-c:v','libx264','-threads','4','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',args.output]
    n = 0
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for scene,card,count in zip(scenes,cards,counts):
            for frame in range(count):
                im = card.copy()
                d = ImageDraw.Draw(im)
                draw(d,scene,frame/count,n/FPS)
                d.line((62,1180,658,1180),'#345069',3)
                d.line((62,1180,62+596*n/(sum(counts)-1),1180),G,4)
                if n>frame and frame<6:
                    im = Image.blend(previous,im,frame/6)
                proc.stdin.write(im.tobytes())
                n += 1
            previous = im
    if proc.returncode:
        raise subprocess.CalledProcessError(proc.returncode,cmd)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('script',type=Path)
    parser.add_argument('output')
    parser.add_argument('--music',default='loop.mp3',help='Repository loop only (+10 dB)')
    parser.add_argument('--silent',action='store_true')
    render(parser.parse_args())
