# Video2Text

Extract audio from video files and transcribe them to text using Whisper and MoviePy.

## Features

- Supports multiple video formats: mp4, mov, mkv, avi, flv, webm
- Extracts audio automatically
- Transcribes using Whisper (English, Chinese, etc.)
- Saves transcript to a `.txt` file with the same name as the video

## Installation

1. Clone the repository:

```bash
  git clone https://github.com/HanZhang222/video2text
  cd video2text
```

2. Install dependencies (Python 3.10+ recommended):

```bash
  python -m pip install --upgrade pip
  python -m pip install -r requirements.txt
```


## Usage

1. Place your video files in the same folder as v2t.py.
2. Run the script:
   
```bash
  python v2t.py
```

3. Follow the prompts to choose a video. The transcript will be saved as a .txt file.
