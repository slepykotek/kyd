#!/usr/bin/env python3

# Required parameters:
# @raycast.schemaVersion 1
# @raycast.title kyd
# @raycast.mode fullOutput

# Optional parameters:
# @raycast.icon 😸
# @raycast.packageName kitty youtube downloader
# @raycast.description 🐾 the sweetest mp3/mp4 youtube downloader
# @raycast.argument1 { "type": "text", "placeholder": "URL" }
# @raycast.argument2 { "type": "text", "placeholder": "MP3/MP4" }

import sys
import os
import shutil
from yt_dlp import YoutubeDL

def main():
    url = sys.argv[1]
    ext = sys.argv[2]

    download_data(url, ext)

def check_ffmpeg():
    print("[!] Checking if ffmpeg is installed...")
    ffmpeg_location = shutil.which("ffmpeg") 
    if ffmpeg_location is not None:
        print(f"[+] Found ffmpeg: {ffmpeg_location}")
        return ffmpeg_location
    else:
        print("[!] Couldn't find ffmpeg")
        print("[*] install it")
        return None

def download_data(url, ext):
    ffmpeg = check_ffmpeg()

    if ffmpeg is None:
        return
    
    out_path = os.path.expanduser("~/Videos/kyd_output")

    ext = ext.lower()

    if ext == "mp3":
        ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'noprogress': True,
                'format': "bestaudio/best",
                'outtmpl':{'default': '%(title)s.%(ext)s'},
                'paths': {'home': out_path},
                'ffmpeg_location': ffmpeg,
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': ext
                }]
        }
        

    elif ext == "mp4": 
        ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'noprogress': True,
                'format': "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best",
                'outtmpl':{'default': '%(title)s.%(ext)s'},
                'merge_output_format': ext,
                'ffmpeg_location': ffmpeg,
                'paths': {'home': out_path } 
        }
            
    else:
        print("[!] Unknown format")
        return

    print("[+] downloading...", flush=True)

    with YoutubeDL(ydl_opts) as ydl:
        res = ydl.extract_info(url, download=True)
        title = res.get("title")
        print(f"[+] done downloading: {title}")
        print(f"\\-> out: ~/Videos/kyd_output")


if __name__ == "__main__":
    main()