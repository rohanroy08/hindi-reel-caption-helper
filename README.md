# Hindi Reel Caption Helper

A free, open-source tool that turns a Hindi/Hinglish story script into timed captions (SRT) for Instagram Reels and YouTube Shorts.

Many small Hindi story creators write their script first and then struggle to split it into short, readable caption lines with timings. This tool does that automatically: give it your script and the total video length, and it produces an `.srt` file you can import into your editor.

## Features

- Splits long Hindi/Hinglish sentences into short caption lines
- Spreads captions evenly across the video duration
- Outputs standard SRT format (works with CapCut, Premiere, DaVinci Resolve, ffmpeg)
- No dependencies — pure Python 3

## Usage

```bash
python3 caption_helper.py script.txt --duration 40 --output captions.srt
```

- `script.txt` — your story script, one scene per line
- `--duration` — total video length in seconds
- `--output` — where to save the SRT file

## Example

Input (`examples/script.txt`):

```
Pari ne Misha se kaha, aaj raat ghar mat jaana.
Diary mein kal ki date thi, aur usme Misha ki photo thi.
```

Run:

```bash
python3 caption_helper.py examples/script.txt --duration 30
```

## Contributing

Issues and pull requests are welcome. Ideas: word-by-word karaoke timing, Devanagari-to-Roman transliteration, and direct ffmpeg burn-in.

## License

MIT
