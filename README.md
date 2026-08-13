# Audio & Video Transcriber

A Streamlit app that transcribes audio and video files to text using OpenAI's Whisper model, with export to DOCX and PDF.

## Features

- Upload audio (`mp3`, `wav`, `m4a`, `aac`) or video (`mp4`, `mov`, `avi`) files
- Automatically extracts audio from video files (via MoviePy)
- Transcribes speech to text using Whisper (`base` model)
- Preview the transcription in-browser
- Download the transcript as `.docx` or `.pdf`

## Requirements

- Python 3 (a virtualenv is already set up in `env/`)
- [ffmpeg](https://ffmpeg.org/) installed on your system — required by both Whisper and MoviePy to decode audio/video

Install ffmpeg if you don't have it:

```bash
# Debian/Ubuntu
sudo apt install ffmpeg
```

## Setup

Activate the existing virtual environment and install dependencies:

```bash
source env/bin/activate
pip install -r requirements.txt
```

## Running the app

```bash
source env/bin/activate
streamlit run app.py
```

Streamlit will print a local URL (usually `http://localhost:8501`) — open it in your browser.

## Usage

1. Upload a file using the file picker.
2. If it's a video, the app extracts the audio track automatically.
3. Click **Start Transcription** and wait for Whisper to process the file (first run also downloads the `base` model).
4. Preview the transcript, then download it as DOCX or PDF.

## Project structure

- `app.py` — the entire Streamlit app: UI, transcription, and export logic
- `requirements.txt` — Python dependencies
- `env/` — local virtual environment (not portable, not committed)
