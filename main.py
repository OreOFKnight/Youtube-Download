from pytubefix import YouTube
from pytubefix.cli import on_progress

try:
    url = input("Enter the video URL: ")
    yt = YouTube(url, on_progress_callback=on_progress)

    print(yt.title)

    ys = yt.streams.get_highest_resolution()
    ys.download()

except Exception as error:
    print(f"Error downloading video: {error}")
