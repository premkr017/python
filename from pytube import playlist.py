from pytube import Playlist, YouTube

# Playlist URL
p = Playlist("https://www.youtube.com/playlist?list=PLu0W_9lII9agq5TrH9XLIKQvv0iaF2X3w")

print("Downloading playlist...")

for url in p.video_urls:
    try:
        yt = YouTube(url)
        print(f"Downloading: {yt.title.encode('utf-8', errors='ignore').decode()}")
        yt.streams.get_highest_resolution().download()
    except Exception as e:
        print(f"Error downloading {url}: {e}")
