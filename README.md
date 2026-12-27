# kyd

the sweetest mp3/mp4 youtube downloader built with yt-dlp, designed to work as a Raycast script or as a cli command.

## requirements
- [ffmpeg](https://www.ffmpeg.org/download.html)
  can be installed using winget: `winget install Gyan.FFmpeg`
- [deno](https://docs.deno.com/runtime/getting_started/installation/)
  can be installed using winget: `winget install DenoLand.Deno`
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
  the first run installs the dependencies:
  `uv run kyd <url> mp3`
- point raycast to the scripts kyd src directory (settings -> scripts commands -> script folders -> kyd src directory)

## usage (raycast)
1. run command `kyd`
2. provide
    - url -> youtube URL
    - format -> `mp3` or `mp4`

## usage (uv)
1. clone the repo
2. go into the project folder
3. run `uv run kyd <url> mp3`

### uv cli options:
```
required arguments:
  url              url to the video
  extension        video format

optional arguments:
  -h, --help           show help message and exit
  -f, --ffmpeg <path>  path to ffmpeg
                       (note that paths with spaces don't work without quotes)
  -o, --output <path>  path to output directory
  --version            show kyd version number and exit
```

example:
`uv run kyd https://www.youtube.com/watch?v=dQw4w9WgXcQ mp3`

## output directory
- files are saved by default to: `~/Videos/kyd_output` or provided directory if -o/--output was given


> [!NOTE]
> tested on win11 26h2

> [!WARNING]
> only download content you're allowed to