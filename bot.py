import asyncio
import os
import sys
from datetime import datetime

from telegram import Bot
from bhuntr.spider import run_scraper

TOKEN = os.environ.get("TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

bot = Bot(token=TOKEN)


def format_competitions_message(competitions):
    """格式化競賽數據為 Telegram HTML 消息"""
    if not competitions:
        return "📭 <b>無新競賽</b>\n\n目前沒有符合條件的黑客松或編程競賽。"

    # 標題和日期
    msg = f"🎯 <b>黑客松競賽更新</b>\n"
    msg += f"⏰ 更新時間：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    msg += f"📊 共找到 {len(competitions)} 場競賽\n"
    msg += "─" * 30 + "\n\n"

    # 遍歷每場競賽
    for idx, competition in enumerate(competitions, 1):
        msg += f"<b>{idx}. {competition['title']}</b>\n"
        msg += f"📌 狀態：{competition['status']}\n"
        msg += f"💰 總獎金：{competition['total_prize']}\n"
        msg += f"🏆 最高獎金：{competition['max_prize']}\n"
        msg += f"🔗 詳情：<a href='{competition['url']}'>點擊查看</a>\n"
        msg += "─" * 30 + "\n"

    return msg


async def main():
    try:
        print("[Bot] 開始爬取競賽數據...")
        competitions = await run_scraper()

        # 格式化消息
        message = format_competitions_message(competitions)

        print(f"[Bot] 準備發送消息到 Telegram (聊天 ID: {CHAT_ID})")

        # 發送消息
        await bot.send_message(
            chat_id=CHAT_ID,
            text=message,
            parse_mode="HTML",
            disable_web_page_preview=False
        )

        print("[Bot] ✅ 消息發送成功")

    except Exception as e:
        print(f"[Bot] ❌ 發生錯誤: {e}", file=sys.stderr)

        # 嘗試發送錯誤通知
        try:
            error_msg = f"<b>⚠️ 發送競賽信息時出錯</b>\n\n錯誤：{str(e)}"
            await bot.send_message(
                chat_id=CHAT_ID,
                text=error_msg,
                parse_mode="HTML"
            )
        except Exception as send_error:
            print(f"[Bot] 無法發送錯誤通知: {send_error}", file=sys.stderr)


if __name__ == '__main__':
    asyncio.run(main())
