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
from yt_dlp.utils import DownloadError 

def main():
    parser = argparse.ArgumentParser(prog="kyd",
                                     description="the sweetest mp3/mp4 youtube downloader",
                                     allow_abbrev=False,
                                     color=False)
    
    parser.add_argument('url', help='url to the video')
    parser.add_argument('ext', choices=["mp3", "mp4"], help='video format', metavar='extension')
    parser.add_argument('-f', '--ffmpeg', help="path to ffmpeg", metavar="<path>")
    parser.add_argument('-o', '--output', default="~/Videos/kyd_output", type=os.path.expanduser, help="path to output directory", metavar="<path>")
    parser.add_argument('--version', help="show %(prog)s version number", action='version', version='%(prog)s 0.2.0')

    args = parser.parse_args()

    download_data(args.url, args.ext, args.ffmpeg, args.output)

def find_ffmpeg(custom_path = None):
    if custom_path is not None:
        if os.path.isfile(custom_path):
            return custom_path
        else:
            print(f"[!] couldn't find ffmpeg binary in {custom_path}")
            return None
        
    print("[!] checking if ffmpeg is installed...")
    ffmpeg_path = shutil.which("ffmpeg") 
    if ffmpeg_path is not None:
        print(f"[+] found ffmpeg: {ffmpeg_path}")
        return ffmpeg_path
    else:
        print("[!] couldn't find ffmpeg")
        print("[*] install it")
        return None

def download_data(url, ext, custom_path, output):
    ffmpeg_path = find_ffmpeg(custom_path)

    if ffmpeg_path is None:
        return

    if ext == "mp3":
        ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'noprogress': True,
                'format': "bestaudio/best",
                'outtmpl':{'default': '%(title)s.%(ext)s'},
                'paths': {'home': output},
                'ffmpeg_path': ffmpeg_path,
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
                'ffmpeg_path': ffmpeg_path,
                'paths': {'home': output } 
        }
            
    print("[+] downloading...", flush=True)

    for attempt in range(2):
        with YoutubeDL(ydl_opts) as ydl:
            try:
                res = ydl.extract_info(url, download=True)
                title = res.get("title")
                print(f"[+] done downloading: {title}")
                print(f"\\-> out: {output}")
                break
            except DownloadError as de:
                if "403" in str(de) and attempt == 0:
                    print("[!] error 403, clearing cache and retrying...")
                    ydl.cache.remove()
                    continue
                elif "403" in str(de):
                    print("[!] error 403 again, please update your yt-dlp instance.")
                    print("                     (uv lock --upgrade-package yt-dlp)")
                    break
                else:
                    break

if __name__ == "__main__":
    main()