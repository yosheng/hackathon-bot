import asyncio
from urllib.parse import urljoin

from playwright.async_api import async_playwright
from bs4 import BeautifulSoup


def extract_text(element, selector):
    """輔助函式：安全提取文字，若節點不存在則返回 'N/A'"""
    target = element.select_one(selector)
    return target.get_text(strip=True) if target else "N/A"


async def run_scraper():
    """
    爬取黑客松競賽數據 (異步版本)

    Returns:
        list: 競賽數據列表，每個元素包含 title, url, status, total_prize, max_prize
    """
    # 目標網址
    target_url = "https://bhuntr.com/tw/competitions/?sort=mixed&timeline=notEnded&prizeRange=none&deadline=none&location=none&canApplyCertificate=no&identify=none&keyword=%E9%BB%91%E5%AE%A2%E6%9D%BE"

    print("--- [System] 正在啟動 Playwright ---")

    try:
        async with async_playwright() as p:
            # 1. 啟動瀏覽器 (Headless 模式，提升執行效率)
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
            )
            page = await context.new_page()

            # 2. 前往目標頁面
            print(f"--- [Network] 正在前往: {target_url} ---")
            await page.goto(target_url)

            # 3. 【關鍵步驟】顯式等待 (Explicit Wait)
            # 等待 '.bh-card-list' 內的 '.bh-card-item' 出現，確保 JS 渲染完成
            try:
                await page.wait_for_selector(".bh-card-list .bh-card-item", timeout=10000)
                print("--- [Status] 頁面元素渲染完成 ---")
            except Exception as e:
                print(f"--- [Error] 等待超時或未找到元素: {e} ---")
                await browser.close()
                return []

            # 4. 獲取渲染後的 HTML 原始碼
            page_content = await page.content()
            await browser.close()

        # 5. 使用 BeautifulSoup 進行靜態解析
        print("--- [Parsing] 正在使用 BeautifulSoup 解析 ---")
        soup = BeautifulSoup(page_content, "html.parser")

        # 定位卡片列表容器
        # 注意：這裡尋找 class 包含 bh-card-list 的節點，並選取其下的卡片
        card_list = soup.select(".bh-card-list .bh-card-item")

        results = []

        for card in card_list:
            try:
                relative_href = card.select_one(".bh-title").get("href")
                full_link = urljoin(target_url, relative_href)
                item = {
                    "title": extract_text(card, ".bh-title"),
                    "url": full_link,
                    "status": extract_text(card, ".bh-timeline-block .bh-item"),
                    "total_prize": extract_text(card, ".bh-item-total .bh-amount"),
                    "max_prize": extract_text(card, ".bh-item-top .bh-amount")
                }
                results.append(item)
            except Exception as e:
                print(f"--- [Warning] 解析某個競賽時出錯: {e} ---")
                continue

        # 6. 輸出結果驗證
        print(f"--- [Output] 共抓取到 {len(results)} 筆競賽資料 ---")
        for idx, data in enumerate(results, 1):
            print(f"\n[{idx}] 競賽詳情:")
            print(f"  - 標題: {data['title']}")
            print(f"  - 路由: {data['url']}")
            print(f"  - 狀態: {data['status']}")
            print(f"  - 總獎金: {data['total_prize']}")
            print(f"  - 最高獎金: {data['max_prize']}")

        return results

    except Exception as e:
        print(f"--- [Error] 爬蟲執行失敗: {e} ---")
        return []


if __name__ == "__main__":
    asyncio.run(run_scraper())