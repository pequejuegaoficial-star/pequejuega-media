#!/usr/bin/env python3
"""Carrusel → vídeo vertical para TikTok y YouTube Shorts (1080x1920, 30 fps).
Uso: python3 carruseles/video.py <carpeta-con-01.jpg...> <estilo-n de music/> <salida.mp4>
Cada imagen 1080x1350 se centra sobre su propio color de fondo; 2,6 s por imagen (la 1.ª 3 s), fundido de 0,3 s."""
import sys, glob, subprocess
from PIL import Image
carpeta, musica, salida = sys.argv[1:4]
imgs = sorted(glob.glob(f'{carpeta}/[0-9][0-9].jpg'))
D, X = [3.0] + [2.6] * (len(imgs) - 1), 0.3
cmd, filt = ['ffmpeg', '-loglevel', 'error', '-y'], []
for i, (f, d) in enumerate(zip(imgs, D)):
    r, g, b = Image.open(f).convert('RGB').getpixel((5, 5))
    cmd += ['-loop', '1', '-t', str(d + X), '-i', f]
    filt.append(f'[{i}:v]scale=1080:1350,pad=1080:1920:0:285:0x{r:02x}{g:02x}{b:02x},setsar=1,fps=30,format=yuv420p[v{i}]')
prev, t = 'v0', D[0]
for i in range(1, len(imgs)):
    filt.append(f'[{prev}][v{i}]xfade=transition=fade:duration={X}:offset={t - X:.2f}[x{i}]'); prev = f'x{i}'; t += D[i] - X + X
total = sum(D)
cmd += ['-i', f'music/{musica}.m4a', '-filter_complex', ';'.join(filt) + f';[{len(imgs)}:a]atrim=0:{total},afade=t=out:st={total-1.2}:d=1.2[a]',
        '-map', f'[{prev}]', '-map', '[a]', '-t', str(total), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', salida]
subprocess.run(cmd, check=True)
