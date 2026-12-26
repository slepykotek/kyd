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

import os
import argparse
import shutil
from yt_dlp import YoutubeDL

def main():
    parser = argparse.ArgumentParser(prog="kyd",
                                     description="the sweetest mp3/mp4 youtube downloader",
                                     allow_abbrev=False,
                                     color=False)
    
    parser.add_argument('url', help='url to the video')
    parser.add_argument('ext', choices=["mp3", "mp4"], help='video format', metavar='extension')
    parser.add_argument('--ffmpeg', help="ffmpegs path", metavar="<path>")
    parser.add_argument('--version', help="show %(prog)s version number", action='version', version='%(prog)s 0.1.0')

    args = parser.parse_args()

    download_data(args.url, args.ext, args.ffmpeg)

def check_ffmpeg(ffmpeg_path = None):
    if ffmpeg_path is not None:
        if os.path.isfile(ffmpeg_path):
            return ffmpeg_path
        else:
            print(f"[!] couldn't find ffmpeg binary in {ffmpeg_path}")
            return None
        
    print("[!] checking if ffmpeg is installed...")
    ffmpeg_location = shutil.which("ffmpeg") 
    if ffmpeg_location is not None:
        print(f"[+] found ffmpeg: {ffmpeg_location}")
        return ffmpeg_location
    else:
        print("[!] couldn't find ffmpeg")
        print("[*] install it")
        return None

def download_data(url, ext, ffmpeg):
    ffmpeg_path = check_ffmpeg(ffmpeg)

    if ffmpeg_path is None:
        return
    
    out_path = os.path.expanduser("~/Videos/kyd_output")

    if ext == "mp3":
        ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'noprogress': True,
                'format': "bestaudio/best",
                'outtmpl':{'default': '%(title)s.%(ext)s'},
                'paths': {'home': out_path},
                'ffmpeg_location': ffmpeg_path,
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
                'ffmpeg_location': ffmpeg_path,
                'paths': {'home': out_path } 
        }
            
    print("[+] downloading...", flush=True)

    with YoutubeDL(ydl_opts) as ydl:
        res = ydl.extract_info(url, download=True)
        title = res.get("title")
        print(f"[+] done downloading: {title}")
        print(f"\\-> out: ~/Videos/kyd_output")


if __name__ == "__main__":
    main()