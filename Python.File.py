import asyncio
import os
import uuid
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from yt_dlp import YoutubeDL

# --- SOZLAMALAR ---
# BotFather'dan olgan tokenni pastdagi qo'shtirnoq ichiga yozing:
API_TOKEN = '8682416643:AAGmv0sHbpogKvw9sOiUDcLFK6IIpG7L13M' 

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

def download_video(url):
    # Har bir video uchun alohida nom beramiz
    unique_name = str(uuid.uuid4())[:8]
    file_path = f"{unique_name}.mp4"
    
    ydl_opts = {
        # Eng yaxshi sifatli video va audioni birlashtirish
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': file_path,
        'merge_output_format': 'mp4',
        'noplaylist': True,
        # Siz ko'chirib o'tgan ffmpeg.exe shu papkada ekanligini bildiramiz:
        'ffmpeg_location': '.' 
    }
    
    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return file_path

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Salom! Menga YouTube yoki Instagram linkini yuboring, men uni yuklab beraman.")

@dp.message()
async def handle_message(message: types.Message):
    # Agar xabar ichida havola (link) bo'lsa
    if "http" in message.text:
        wait_msg = await message.answer("Video yuklanyapti, iltimos kuting... ⏳")
        try:
            # Videoni yuklab olish funksiyasini chaqiramiz
            path = download_video(message.text)
            
            # Faylni Telegramga yuborish
            video_file = types.FSInputFile(path)
            await message.answer_video(video_file, caption="Tayyor! ✅")
            
            # Kompyuterda joy band qilmasligi uchun o'chirib tashlaymiz
            os.remove(path)
            await wait_msg.delete()
        except Exception as e:
            await message.answer(f"Xatolik yuz berdi: {e}")
    else:
        await message.answer("Iltimos, video havolasini yuboring.")

async def main():
    print("Bot hozirgina ishga tushdi... Telegramda tekshirib ko'ring!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Bot to'xtatildi.")