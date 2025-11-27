# Hackathon Bot

一個自動爬取駭客松競賽資訊並通過 Telegram 推送的機器人。

## 功能特性

- 🕷️ **自動爬蟲**：每日定時爬取 [BHuntr](https://bhuntr.com/tw/) 上的駭客松競賽資訊
- 📱 **Telegram 推送**：格式化競賽數據並發送到指定的 Telegram 聊天
- ⚡ **非同步處理**：使用非同步操作提升性能
- 🔍 **智慧等待**：通過 Playwright 等待頁面 JavaScript 渲染完成
- 📊 **結構化數據**：提取競賽標題、狀態、獎金等關鍵資訊
- 🚨 **錯誤通知**：發生異常時自動發送錯誤通知到 Telegram

## 項目結構

```
hackathon-bot/
├── bot.py              # 主程式入口
├── bhuntr/
│   ├── __init__.py
│   └── spider.py       # 爬蟲核心邏輯
├── pyproject.toml      # 項目設定檔
└── .github/
    └── workflows/
        └── daily.yml   # GitHub Actions 自動化工作流
```

## 安裝

### 前置條件

- Python >= 3.13
- [uv](https://docs.astral.sh/uv/) 包管理器

### 步驟

1. 複製項目
```bash
git clone <repository-url>
cd hackathon-bot
```

2. 安裝依賴
```bash
uv sync
```

## 配置

### 環境變數

創建 `.env` 文件或設置系統環境變數：

```bash
TOKEN=<你的 Telegram Bot Token>
CHAT_ID=<目標聊天 ID>
```

**獲取 Token 和 Chat ID 的方式**：
1. 在 Telegram 中找到 [@BotFather](https://t.me/botfather)，創建新機器人獲取 Token
2. 與機器人交互，然後訪問 `https://api.telegram.org/bot<TOKEN>/getUpdates` 獲取 Chat ID

## 使用

### 本地運行

```bash
uv run python ./bot.py
```

### 自動化運行

項目使用 GitHub Actions 定時執行爬蟲，配置在 `.github/workflows/daily.yml`：

- **觸發條件**：每天 22:30 UTC（可根據需要調整）
- **快取最佳化**：Playwright 瀏覽器快取，加快運行速度