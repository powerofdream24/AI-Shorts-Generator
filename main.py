
import os
import random
import subprocess

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1080
HEIGHT = 1920

jokes = [
    ("Ketika ditanya kapan nikah...",
     "Jawab saja: tunggu ekonomi negara stabil dulu! 😂"),
    ("Katanya mau hidup hemat...",
     "Tapi setiap lihat diskon, dompet langsung menyerah! 🤣"),
    ("Bangun pagi ingin sukses...",
     "Tapi kasur punya rencana lain! 😂")
]

title, joke = random.choice(jokes)

img = Image.new("RGB", (WIDTH, HEIGHT), (20, 25, 40))
draw = ImageDraw.Draw(img)

font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
font = ImageFont.truetype(font_path, 65)

draw.text((70, 650), title, font=font, fill="white")
draw.text((70, 900), joke, font=font, fill=(50, 230, 150))

img.save("short.png")

subprocess.run([
    "ffmpeg", "-y",
    "-loop", "1",
    "-i", "short.png",
    "-f", "lavfi",
    "-i", "anullsrc=r=44100:cl=stereo",
    "-t", "15",
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    "-c:a", "aac",
    "-shortest",
    "shorts.mp4"
], check=True)

print("Video Shorts berhasil dibuat!")
