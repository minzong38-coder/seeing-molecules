#!/usr/bin/env python3
"""Put the "Watch the video" button in the header of every simulation page.

VIDEOS.tsv maps a slug to a public YouTube video. A page that is not listed
links to the channel. Run from the repository root; running it again only
refreshes the block between the markers.
"""
import csv, pathlib, re, sys

CHANNEL = "https://www.youtube.com/@SeeingMolecules"
START, END = "<!-- watch-button -->", "<!-- /watch-button -->"
CSS = (
    "<style>"
    "header .smw{display:inline-flex;align-items:center;gap:8px;flex:none;align-self:flex-end;margin-left:auto;"
    "padding:7px 14px;border-radius:6px;background:var(--accent);color:var(--accent-fg,#fff);"
    "font:600 14px/1.45 var(--body,system-ui,sans-serif);text-decoration:none;white-space:nowrap}"
    "header .smw:hover{text-decoration:underline}"
    "header .smw:focus-visible{outline:2px solid var(--accent2,#d9822b);outline-offset:2px}"
    "header .smw svg{width:12px;height:12px;fill:currentColor;flex:none}"
    "header .smw .zh,html[lang^=zh] header .smw .en{display:none}"
    "html[lang^=zh] header .smw .zh{display:inline}"
    "@media(max-width:860px){header .smw{order:-1;align-self:flex-start;margin-left:0;margin-right:auto}}"
    "</style>"
)

def block(video):
    url = f"https://www.youtube.com/watch?v={video}" if video else CHANNEL
    en, zh = ("Watch the video", "看影片") if video else ("Videos on YouTube", "到頻道看影片")
    return (f'{START}{CSS}<a class="smw" href="{url}" target="_blank" rel="noopener">'
            '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 1l9 5-9 5z"/></svg>'
            f'<span class="en">{en}</span><span class="zh">{zh}</span></a>{END}')

def main():
    with open("VIDEOS.tsv", encoding="utf-8", newline="") as f:
        videos = {r["slug"]: r["video_id"] for r in csv.DictReader(f, delimiter="\t")}
    direct = channel = 0
    for page in sorted(pathlib.Path(".").glob("*/index.html")):
        slug = page.parent.name
        text = page.read_bytes().decode("utf-8")
        text = re.sub(re.escape(START) + ".*?" + re.escape(END), "", text, flags=re.S)
        head = re.search(r"<header\b.*?</header>", text, re.S)
        if not head:
            print("skipped, no header:", slug)
            continue
        h = head.group(0)
        seg = h.find('<div class="seg"')
        at = head.start() + (seg if seg >= 0 else h.rfind("</header>"))
        video = videos.pop(slug, None)
        page.write_bytes((text[:at] + block(video) + text[at:]).encode("utf-8"))
        direct += bool(video); channel += not video
    print(f"{direct} pages link to a video, {channel} to the channel")
    if videos:
        sys.exit("VIDEOS.tsv lists pages that do not exist: " + ", ".join(videos))

if __name__ == "__main__":
    main()
