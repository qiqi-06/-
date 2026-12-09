import feedparser
import json
from pathlib import Path

FEED_URLS = [
    "https://www.xinhuanet.com/politics/rss.xml"
]
OUT_PATH = Path("news/news.json")
MAX_ITEMS = 10

KEYWORDS = [
    "高质量发展", "共同富裕", "全过程人民民主", "新发展理念",
    "人民安全", "社会主义法治国家", "首要任务", "创新", "协调",
    "绿色", "开放", "共享", "中国式现代化", "总体国家安全观"
]

def make_blank(text: str):
    for kw in KEYWORDS:
        if kw in text:
            return {"q": text.replace(kw, "____"), "ans": kw, "source": "新华网"}
    return None

def fetch_one_feed(url):
    out = []
    try:
        feed = feedparser.parse(url)
        for entry in feed.entries:
            title = entry.get("title", "").strip()
            if not title:
                continue
            item = make_blank(title)
            if item:
                out.append(item)
            if len(out) >= MAX_ITEMS:
                break
    except Exception as e:
        print(f"抓取异常：{e}")
    return out

def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    collected = []
    for url in FEED_URLS:
        collected += fetch_one_feed(url)
        if len(collected) >= MAX_ITEMS:
            collected = collected[:MAX_ITEMS]
            break

    if collected:
        with OUT_PATH.open("w", encoding="utf-8") as f:
            json.dump(collected, f, ensure_ascii=False, indent=2)
        print("✅ 更新成功")
    else:
        if OUT_PATH.exists():
            print("⚠️ 没有抓到新内容，保留旧 news.json")
        else:
            fallback = [
                {"q": "我国坚持____为中心的发展思想。", "ans": "人民", "source": "兜底"},
                {"q": "新发展理念是创新、协调、绿色、开放、____。", "ans": "共享", "source": "兜底"}
            ]
            with OUT_PATH.open("w", encoding="utf-8") as f:
                json.dump(fallback, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
