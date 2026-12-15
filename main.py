from pytubefix import YouTube
import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def downloadVideo(url):
    try:
        yt = YouTube(url, 'ANDROID')
        ys = yt.streams.get_highest_resolution(progressive=False)

        if ys is None:
            resultLabelUpdate("No video stream found.")
            return 

        resultLabelUpdate(f"Downloading video {yt.title}...")
        
        ys.download()
        resultLabelUpdate("Video downloaded successfully!")
        
    except Exception as e:
        resultLabelUpdate(f"Error downloading video. Please check the URL and try again. {str(e)}")

def startDownload():
    url = urlEntry.get()
    downloadVideo(url)

def resultLabelUpdate(message):
    resultLabel.configure(text=message)

root = ctk.CTk()
root.title("YouTube Downloader")
root.geometry("500x400")

titleLabel = ctk.CTkLabel(root, text="YouTube Downloader", font=("Arial", 20))
urlLabel = ctk.CTkLabel(root, text="Enter YouTube URL:", font=("Arial", 14))
urlEntry = ctk.CTkEntry(root, width=300)
downloadButton = ctk.CTkButton(root, text="Download", command=startDownload)
resultLabel = ctk.CTkLabel(root, text="", font=("Arial", 12))

titleLabel.pack(pady=20)
urlLabel.pack(pady=5)
urlEntry.pack(pady=5)
downloadButton.pack(pady=10)
resultLabel.pack(pady=5)

root.mainloop()