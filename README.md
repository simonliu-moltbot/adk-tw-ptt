# PTT Trend Observer (Google ADK Agent)

[中文說明](#中文說明) | [English](#english)

<a name="中文說明"></a>
## 🇹🇼 PTT 趨勢觀察員

這是一個基於 **Google ADK (Agent Development Kit)** 建置的 AI 代理人，專門用於監測與分析 **PTT (批踢踢實業坊)** 上的熱門話題。

### 功能特色
- **熱門看板**：自動列出目前人氣最高的看板 (如 Gossiping, Stock)。
- **文章閱讀**：無需登入即可讀取看板文章列表與內文。
- **關鍵字搜尋**：搜尋特定議題的討論串。
- **自動摘要**：利用 Gemini 模型摘要長篇文章與網友推噓文反應。
- **過濾機制**：自動處理 "Over 18" 確認頁面。

### 快速開始

#### 1. 安裝
確保已安裝 Docker 與 Python 3.11+。

```bash
git clone https://github.com/simonliu-moltbot/adk-tw-ptt.git
cd adk-tw-ptt
pip install -r requirements.txt
```

#### 2. 設定環境變數
請建立 `.env` 檔案並填入您的 Google API Key：

```bash
GOOGLE_API_KEY=your_api_key_here
```

#### 3. 執行 Web UI
```bash
make dev
```
瀏覽器打開 `http://localhost:8000` 即可與 Agent 對話。

#### 4. 使用 Docker 執行
```bash
make build
make run
```

---

<a name="english"></a>
## 🇬🇧 PTT Trend Observer

This is a Google ADK Agent designed to monitor and analyze trending topics on **PTT**, Taiwan's largest bulletin board system (similar to Reddit).

### Features
- **Hot Boards**: List trending boards (Gossiping, Stock, etc.).
- **Read Articles**: Fetch article lists and content without login.
- **Search**: Search for keywords within specific boards.
- **Summarization**: Uses Gemini to summarize long threads and user sentiment.
- **Bypass**: Handles PTT's "Over 18" splash screen automatically.

### Usage
See instructions above.
