import yt_dlp
from sys import argv

link = argv[1]

opts = {
    'format': 'best',
    'outtmpl': '%(title)s.%(ext)s'
}

with yt_dlp.YoutubeDL() as ydl:
    info = ydl.extract_info(link, download=False)
    print("Title: ", info['title'])
    print("View: ", info['view_count'])
    ydl.download([link])

##yt = YouTube(link)

##print("Title: ", yt.title)

##print("View: ", yt.views)