FROM python:3.10-slim

# FFmpeg o'rnatish
RUN apt-get update && apt-get install -y ffmpeg

WORKDIR /app
COPY . .

# Kutubxonalarni o'rnatish
RUN pip install --no-cache-dir -r requirements.txt

# Botni ishga tushirish
CMD ["python", "Python.File.py"]