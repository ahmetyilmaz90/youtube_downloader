from yt_dlp import YoutubeDL

url = input("URL girin:")  # Buraya video linkini yapıştır

ydl_opts = {
    'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best',
    'merge_output_format': 'mp4',
    'outtmpl': '%(title)s.%(ext)s',
    'noplaylist': True,
    'postprocessors': [{
        'key': 'FFmpegVideoConvertor',
        'preferedformat': 'mp4'
    }],
}

with YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

print("✅ Yüksek kalite video indirildi.")