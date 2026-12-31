from pathlib import Path
import subprocess
import tempfile
from pytube import YouTube
import imageio_ffmpeg

def download_video(url, save_path):
    output_dir = Path(save_path)
    output_dir.mkdir(parents=True, exist_ok=True)

    yt = YouTube(url)

    print("Wait a minute we are downloading the video from youtube.....")

    video = (
        yt.streams
        .filter(adaptive=True, only_video=True, file_extension="mp4")
        .order_by("resolution")
        .desc()
        .first()
    )
    audio = (
        yt.streams
        .filter(adaptive=True, only_audio=True, file_extension="mp4")
        .order_by("abr")
        .desc()
        .first()
    )

    if video is None or audio is None:   
        print("Couldn't find both an MP4 video stream and audio stream.")
        return

    output_path = output_dir / "video_with_audio.mp4"
    with tempfile.TemporaryDirectory(dir=output_dir) as temp_dir:
        video_path = video.download(
            output_path=temp_dir,
            filename="video_only.mp4",
        )
        audio_path = audio.download(
            output_path=temp_dir,
            filename="audio_only.mp4",
        )

        subprocess.run(
            [
                imageio_ffmpeg.get_ffmpeg_exe(),
                "-hide_banner", "-loglevel", "error", "-nostats",
                "-y", "-i", video_path, "-i", audio_path,
                "-c", "copy", str(output_path),
            ],
            check=True,
        )
        
    print(f"Video saved to: {output_path}")


url = 'https://www.youtube.com/watch?v=d95PPykB2vE'
save_path =  "D:\\Projects\\project-based-learning-python\\Youtube_downloader\\sample_video_downloads"

download_video(url, save_path)

print("Done")