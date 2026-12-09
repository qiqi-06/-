# -*- coding: utf-8 -*-
"""
小汤上岸台 · 时政抓取脚本
在 GitHub Actions 上定时运行，抓取时政新闻标题，按关键词挖空成填空题，
输出 news/news.json，每条都带原文链接 url。

本地也可以手动跑： python3 fetch_news.py
"""
import json
import re
import sys
import hashlib
from pathlib import Path
from urllib.request import Request, urlopen

OUT_PATH = Path("news/news.json")
SEEN_PATH = Path("news/seen.txt")
MAX_ITEMS = 12
TIMEOUT = 20
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"

# 挖空用的考点词：命中哪个就把哪个挖掉当答案（长词优先）
KEYWORDS = [
    "中国式现代化", "全过程人民民主", "高质量发展", "新质生产力", "共同富裕",
    "乡村振兴", "生态文明", "全面深化改革", "全面依法治国", "全面从严治党",
    "总体国家安全观", "人类命运共同体", "一带一路", "国内大循环", "全国统一大市场",
    "以人民为中心", "人民至上", "两个确立", "两个维护", "四个全面", "五位一体",
    "新发展理念", "新发展格局", "科技自立自强", "关键核心技术", "民营经济",
    "营商环境", "放管服", "减税降费", "政府工作报告", "中央经济工作会议",
    "中央一号文件", "二十届三中全会", "十五五", "银发经济", "人工智能", "数字经济",
]
KEYWORDS.sort(key=len, reverse=True)

RSS_FEEDS = [
    ("人民网·时政", "http://www.people.com.cn/rss/politics.xml"),
    ("新华网·时政", "http://www.news.cn/politics/news_politics.xml"),
    ("中国政府网", "https://www.gov.cn/pushinfo/v150203/pushinfo.xml"),
]

# RSS 挂了就从这些列表页里扒链接
HTML_SOURCES = [
    ("人民网·时政", "http://politics.people.com.cn/"),
    ("新华网·时政", "http://www.news.cn/politics/"),
]

# 全部抓不到时的兜底题（保证页面永远有东西刷）
FALLBACK = [
    {"q": "中国式现代化是____的现代化", "a": "全体人民共同富裕",
     "source": "内置", "url": "http://www.people.com.cn/"},
    {"q": "高质量发展是全面建设社会主义现代化国家的____", "a": "首要任务",
     "source": "内置", "url": "http://www.people.com.cn/"},
    {"q": "发展新质生产力是推动高质量发展的____", "a": "内在要求和重要着力点",
     "source": "内置", "url": "http://www.people.com.cn/"},
    {"q": "____是中国特色社会主义最本质的特征", "a": "中国共产党领导",
     "source": "内置", "url": "http://www.people.com.cn/"},
    {"q": "总体国家安全观以____为宗旨", "a": "人民安全",
     "source": "内置", "url": "http://www.people.com.cn/"},
    {"q": "乡村振兴的总要求是产业兴旺、生态宜居、乡风文明、治理有效、____", "a": "生活富裕",
     "source": "内置", "url": "http://www.people.com.cn/"},
]


def fetch(url):
    req = Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urlopen(req, timeout=TIMEOUT) as r:
        raw = r.read()
    for enc in ("utf-8", "gbk", "gb18030"):
        try:
            return raw.decode(enc)
        except Exception:
            continue
    return raw.decode("utf-8", "ignore")


def clean(t):
    t = re.sub(r"<[^>]+>", "", t or "")
    t = (t.replace("&nbsp;", " ").replace("&amp;", "&").replace("&quot;", '"')
          .replace("&lt;", "<").replace("&gt;", ">").replace("&#39;", "'"))
    return re.sub(r"\s+", " ", t).strip()


def pick_keyword(text):
    for k in KEYWORDS:
        if k in text:
            return k
    return None


def make_item(title, url, source):
    title = clean(title)
    if len(title) < 8 or len(title) > 60:
        return None
    if not url or not url.startswith("http"):
        return None
    kw = pick_keyword(title)
    if not kw:
        return None
    q = title.replace(kw, "____", 1)
    if "____" not in q:
        return None
    return {"q": q, "a": kw, "source": source, "url": url}


def parse_rss(xml_text, source):
    items = []
    for block in re.findall(r"<item[\s\S]*?</item>", xml_text, re.I):
        t = re.search(r"<title>(?:<!\[CDATA\[)?([\s\S]*?)(?:\]\]>)?</title>", block, re.I)
        l = re.search(r"<link>(?:<!\[CDATA\[)?([\s\S]*?)(?:\]\]>)?</link>", block, re.I)
        if not t:
            continue
        url = clean(l.group(1)) if l else ""
        if not url:
            g = re.search(r'<guid[^>]*isPermaLink="true"[^>]*>([\s\S]*?)</guid>', block, re.I)
            url = clean(g.group(1)) if g else ""
        items.append((t.group(1), url))
    for block in re.findall(r"<entry[\s\S]*?</entry>", xml_text, re.I):
        t = re.search(r"<title[^>]*>([\s\S]*?)</title>", block, re.I)
        l = re.search(r'<link[^>]*href="([^"]+)"', block, re.I)
        if t and l:
            items.append((t.group(1), l.group(1)))
    out = []
    for raw_title, url in items:
        it = make_item(raw_title, url, source)
        if it:
            out.append(it)
    return out


def parse_html_links(html_text, source, base):
    out = []
    for m in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>([\s\S]*?)</a>', html_text, re.I):
        href, text = m.group(1), clean(m.group(2))
        if not text or len(text) < 10:
            continue
        if href.startswith("//"):
            href = "http:" + href
        elif href.startswith("/"):
            href = base.rstrip("/") + href
        elif not href.startswith("http"):
            continue
        it = make_item(text, href, source)
        if it:
            out.append(it)
    return out


def load_seen():
    if not SEEN_PATH.exists():
        return set()
    return set(x.strip() for x in SEEN_PATH.read_text(encoding="utf-8").splitlines() if x.strip())


def save_seen(seen):
    SEEN_PATH.parent.mkdir(parents=True, exist_ok=True)
    SEEN_PATH.write_text("\n".join(sorted(seen)[-800:]), encoding="utf-8")


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    collected, seen_urls = [], set()

    for name, feed in RSS_FEEDS:
        try:
            got = parse_rss(fetch(feed), name)
            print("[RSS] %s -> %d" % (name, len(got)))
            collected += got
        except Exception as e:
            print("[RSS] %s 失败：%s" % (name, e))

    if len(collected) < MAX_ITEMS:
        for name, page in HTML_SOURCES:
            try:
                got = parse_html_links(fetch(page), name, page)
                print("[HTML] %s -> %d" % (name, len(got)))
                collected += got
            except Exception as e:
                print("[HTML] %s 失败：%s" % (name, e))

    fresh, seen = [], load_seen()
    for it in collected:
        key = hashlib.md5(it["url"].encode("utf-8")).hexdigest()
        if it["url"] in seen_urls or key in seen:
            continue
        seen_urls.add(it["url"])
        fresh.append(it)
        if len(fresh) >= MAX_ITEMS:
            break

    if not fresh:
        if OUT_PATH.exists():
            print("[SKIP] 今天没抓到新时政，保留已有 news.json")
            old = json.loads(OUT_PATH.read_text(encoding="utf-8"))
            old = old if isinstance(old, list) else old.get("data", [])
            if old:
                sys.exit(0)
        print("[FALLBACK] 使用内置兜底题")
        fresh = FALLBACK
    else:
        for it in fresh:
            seen.add(hashlib.md5(it["url"].encode("utf-8")).hexdigest())

    OUT_PATH.write_text(json.dumps(fresh, ensure_ascii=False, indent=2), encoding="utf-8")
    save_seen(seen)
    print("[OK] 写入 %d 条（每条都带 url）-> %s" % (len(fresh), OUT_PATH))


if __name__ == "__main__":
    main()
