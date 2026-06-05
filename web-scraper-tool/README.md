# Web Scraper Tool / 通用网页爬虫工具

> A professional command-line web scraper built with Python, requests, and BeautifulSoup4.
>
> 一个基于 Python + requests + BeautifulSoup4 的专业命令行网页爬虫工具。

---

## Features / 功能特点

- **Title extraction / 标题提取** — Automatically grabs the page `<title>`
- **Link extraction / 链接提取** — Collects all `<a href>` links, resolved to absolute URLs
- **Image extraction / 图片提取** — Collects all `<img src>` URLs
- **Text extraction / 文本提取** — Strips and collects all visible text blocks from the page body
- **CSS selector support / CSS 选择器** — Use any CSS selector (e.g. `div.article p`, `#content h2`) for targeted extraction
- **JSON & CSV output / 双格式输出** — Export results as structured JSON or flat CSV
- **Rate limiting / 请求限速** — Configurable delay between requests to avoid IP bans
- **Retry with backoff / 自动重试** — Retries failed requests with exponential backoff
- **Custom User-Agent** — Override the default browser UA string
- **Clean CLI interface** — Full `argparse`-based command-line interface with helpful defaults

---

## Installation / 安装方法

### Prerequisites / 前置条件

- Python 3.8 or higher / Python 3.8 或更高版本

### Steps / 安装步骤

```bash
# 1. Clone or download this project / 克隆或下载本项目
cd web-scraper-tool

# 2. (Optional) Create a virtual environment / 创建虚拟环境
python -m venv venv
source venv/bin/activate        # Linux/macOS
# venv\Scripts\activate         # Windows

# 3. Install dependencies / 安装依赖
pip install -r requirements.txt
```

---

## Usage / 使用方法

### Basic usage / 基本用法

```bash
# Scrape a page and print JSON to stdout / 爬取页面并输出 JSON 到终端
python scraper.py https://example.com
```

### Save output / 保存输出

```bash
# Save as JSON / 保存为 JSON
python scraper.py https://example.com -o result.json

# Save as CSV / 保存为 CSV
python scraper.py https://example.com -o result.csv
```

### CSS selector / CSS 选择器提取

```bash
# Extract all paragraphs inside .article divs / 提取 .article 下所有段落
python scraper.py https://example.com -s "div.article p" -o articles.json

# Extract all h2 headings / 提取所有 h2 标题
python scraper.py https://example.com -s "h2"
```

### Rate limiting / 请求限速

```bash
# 2-second delay between requests / 每次请求间隔 2 秒
python scraper.py https://example.com --delay 2

# Custom timeout and retries / 自定义超时和重试次数
python scraper.py https://example.com --timeout 30 --retries 5
```

### All options / 所有参数

```
usage: scraper [-h] [-s SELECTOR] [-o OUTPUT] [-f {json,csv}]
               [--delay DELAY] [--timeout TIMEOUT] [--retries RETRIES]
               [--user-agent USER_AGENT] [-q]
               url

positional arguments:
  url                   Target URL to scrape / 目标网址

options:
  -s, --selector        CSS selector for custom extraction / CSS 选择器
  -o, --output          Output file path (.json or .csv) / 输出文件路径
  -f, --format          Output format: json or csv (default: json)
  --delay               Delay between requests in seconds (default: 1.0)
  --timeout             Request timeout in seconds (default: 15)
  --retries             Max retry attempts (default: 3)
  --user-agent          Custom User-Agent string
  -q, --quiet           Suppress log output / 静默模式
```

---

## Example Output / 输出示例

### Terminal summary / 终端摘要

```
============================================================
  URL:    https://example.com
  Title:  Example Domain
  Links:  1
  Images: 0
  Texts:  5
============================================================
```

### JSON output / JSON 输出

```json
{
  "url": "https://example.com",
  "title": "Example Domain",
  "links": ["https://www.iana.org/domains/example"],
  "images": [],
  "texts": [
    "Example Domain",
    "This domain is for use in illustrative examples in documents.",
    "You may use this domain in literature without prior coordination or asking for permission.",
    "More information..."
  ],
  "custom": []
}
```

---

## Screenshot Description / 截图说明

> Since this is a CLI tool, there are no GUI screenshots. Below is a description
> of what a typical terminal session looks like:
>
> 本工具为命令行工具，无图形界面。以下是典型终端运行效果描述：

1. **Startup** — The tool prints a timestamped log line showing which URL is being fetched.
2. **Summary table** — After scraping, a bordered summary box shows the URL, title, counts of links/images/texts.
3. **Output** — JSON or CSV data is either printed to stdout or saved to the specified file.

---

## Project Structure / 项目结构

```
web-scraper-tool/
├── scraper.py          # Main scraper script / 主爬虫脚本
├── requirements.txt    # Python dependencies / 依赖清单
└── README.md           # This file / 本文件
```

---

## License / 许可证

MIT License — free to use, modify, and distribute.

MIT 许可证 — 免费使用、修改和分发。
