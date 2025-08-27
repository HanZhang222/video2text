import os
import subprocess

try:
    from moviepy.video.io.VideoFileClip import VideoFileClip
except ModuleNotFoundError:
    print("MoviePy is not installed. Please run: pip install -r requirements.txt")
    raise

try:
    import whisper
except ModuleNotFoundError:
    print("Whisper is not installed. Please run: pip install -r requirements.txt")
    raise

import moviepy.config as config
import imageio_ffmpeg

print(f"Current FFmpeg path: {config.FFMPEG_BINARY}")
print(f"imageio_ffmpeg FFmpeg path: {imageio_ffmpeg.get_ffmpeg_exe()}")

def list_videos(folder="."):
    video_extensions = [".mp4", ".mov", ".mkv", ".avi", ".flv", ".webm"]
    return [f for f in os.listdir(folder) if os.path.splitext(f)[1].lower() in video_extensions]

def choose_video(videos):
    print("Found the following video files:")
    for i, v in enumerate(videos):
        print(f"{i+1}. {v}")
    while True:
        choice = input("Enter the number of the video you want to process: ")
        if choice.isdigit() and 1 <= int(choice) <= len(videos):
            return videos[int(choice)-1]
        print("Invalid input, please try again.")

def extract_audio(video_path, audio_path="temp_audio.wav"):
    print(f"\nAttempting to extract audio from: {video_path}")
    print(f"Output audio path: {audio_path}")
    try:
        ffmpeg_cmd = [
            config.FFMPEG_BINARY,
            "-i", video_path,
            "-vn",
            "-acodec", "pcm_s16le",
            "-ar", "44100",
            "-ac", "1",
            audio_path
        ]
        print(f"Executing FFmpeg command: {' '.join(ffmpeg_cmd)}")
        result = subprocess.run(ffmpeg_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if result.returncode != 0:
            print("FFmpeg failed, using moviepy as fallback...")
            clip = VideoFileClip(video_path)
            clip.audio.write_audiofile(audio_path, verbose=True)
        else:
            print("Audio extraction succeeded!")
        return audio_path
    except Exception as e:
        print(f"Error extracting audio: {e}")
        raise

def transcribe_audio(audio_path):
    model = whisper.load_model("base")
    result = model.transcribe(audio_path, language=None)
    return result["text"]

def save_transcript(text, video_path):
    txt_path = os.path.splitext(video_path)[0] + ".txt"
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Transcript saved to: {txt_path}")

def main():
    videos = list_videos()
    if not videos:
        print("No video files found in the current folder.")
        return
    video_path = choose_video(videos)
    print(f"Processing video: {video_path}")
    audio_path = extract_audio(video_path)
    print("Audio extraction complete. Starting transcription...")
    text = transcribe_audio(audio_path)
    save_transcript(text, video_path)
    print("Processing complete!")

if __name__ == "__main__":
    main()
