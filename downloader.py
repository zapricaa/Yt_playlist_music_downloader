import yt_dlp

playlist_url = input("Enter playlist URL: ")

ydl_opts = {
    'format': 'bestaudio',
    'downloader': 'aria2c',
    'downloader_args': {
            'aria2c': [
            '--parallel=16',
            '--max-connection-per-server=16', 
            '--split=16', 
            '--min-split-size=1M'
        ]
    },
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
    }],
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([playlist_url]) 