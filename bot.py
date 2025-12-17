import datetime
import pytz
import asyncio
from telegram import Bot
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from config import BOT_TOKEN, GROUP_ID, TIMEZONE, SEND_HOUR, SEND_MINUTE
from schedule import get_today_message

bot = Bot(token=BOT_TOKEN)

async def send_daily_duty():
    tz = pytz.timezone(TIMEZONE)
    now = datetime.datetime.now(tz)
    today = now.strftime("%A")

    message = get_today_message(today)

    if message:
        await bot.send_message(chat_id=GROUP_ID, text=message)
        print("Sent:", message)

async def main():
    scheduler = AsyncIOScheduler(timezone=TIMEZONE)
    scheduler.add_job(send_daily_duty, "cron", hour=SEND_HOUR, minute=SEND_MINUTE)
    scheduler.start()

    print("Bot is running...")
    await asyncio.Event().wait()  # keep alive forever

if __name__ == "__main__":
    asyncio.run(main())
