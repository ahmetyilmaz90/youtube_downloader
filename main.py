#Video indirmek için kod:

# from yt_dlp import YoutubeDL
#
# url = input("URL girin:")  # Buraya video linkini yapıştır
#
# ydl_opts = {
#     'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best',
#     'merge_output_format': 'mp4',
#     'outtmpl': '%(title)s.%(ext)s',
#     'noplaylist': True,
#     'postprocessors': [{
#         'key': 'FFmpegVideoConvertor',
#         'preferedformat': 'mp4'
#     }],
# }
#
# with YoutubeDL(ydl_opts) as ydl:
#     ydl.download([url])
#
# print("✅ Yüksek kalite video indirildi.")


# Bu kod sadece ses indirmek için var.
from yt_dlp import YoutubeDL

url = input("URL girin: ")  # YouTube linkini buraya gir

ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': '%(title)s.%(ext)s',
    'noplaylist': True,
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',   # mp3 olarak kaydeder
        'preferredquality': '192', # 192 kbps kalite
    }],
}

with YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

print("🎧 Ses başarıyla indirildi (MP3 formatında).")


