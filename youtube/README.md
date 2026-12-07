# Rushkar Technology – YouTube Shorts

Daily IT Shorts for the Rushkar Technology channel: AI voice (Kokoro, Apache-2.0), animated captions, Rushkar branding, generated music bed.

- `DAILY.md` – the daily procedure (research → script → render → private upload → owner approval → publish)
- `engine/make_short.py` – renders a script JSON into a 1080×1920 MP4
- `scripts/` – one JSON per Short (voice-over, on-screen text, title, description, tags)
- `videos/` – rendered Shorts (served to YouTube from this public branch)
- `history.json` – what was made, YouTube ids, replied comments
- `setup.sh` – installs the voice engine and downloads the model

Fonts: Inter (SIL Open Font License), DejaVu Sans Mono (Bitstream Vera license).
