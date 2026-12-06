#!/usr/bin/env python3
"""채널별 링크 페이지(ig/ tt/ yt/ x/)를 만든다. 게임 버튼마다 그 채널의 Roblox Share Link를 넣어
Creator Hub에서 어느 프로필에서 들어왔는지 구분되게 한다. 링크 원본: SoulSY/hopin-ops roblox/share-links.toml.
사용: python3 tools/make_links.py  (바꾼 뒤 커밋·push하면 GitHub Pages가 반영)"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAMES = [
    ("haystack", "One Haystack", "Every Roblox server digs the same haystack. One needle. Whoever finds it goes on the wall in every server."),
    ("classroom", "Class Snitch", "One teacher, a class of NPCs, and a few real players hiding among them. Get caught and you switch sides."),
    ("mallang", "Save Squishy Isle!", "Open card packs, collect squishy Mallangs, and bring their island back to life."),
]
LINKS = {  # share-links.toml에서 그대로
    "haystack": {"ig": "rdcvj", "tt": "rzrtp", "yt": "8rgvr", "x": "kak1m"},
    "classroom": {"ig": "p846u", "tt": "270c2", "yt": "zgcgc", "x": "yoith"},
    "mallang": {"ig": "hbmq3", "tt": "39sfh", "yt": "bkyry", "x": "jrasb"},
}
CHANNELS = {"ig": "Instagram", "tt": "TikTok", "yt": "YouTube", "x": "X"}
DISCORD = "https://discord.gg/Y8PhXsPqA"

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hop In Studio games</title>
<meta name="description" content="Play Hop In Studio's Roblox games: One Haystack, Class Snitch and Save Squishy Isle!">
<meta name="robots" content="noindex">
<link rel="stylesheet" href="../style.css">
<link rel="stylesheet" href="../links.css">
</head>
<body><main class="links">
<h1>Hop In Studio</h1>
<p class="muted">Small Roblox games you hop into with friends. Tap a game to play.</p>
<div class="list">
{cards}
</div>
<a class="row discord" href="{discord}"><span class="name">Join our Discord</span><span class="go">Join</span></a>
<footer><a href="../">About</a><a href="../privacy.html">Privacy</a><span>© 2026 Hop In Studio</span></footer>
</main></body></html>
"""
CARD = """<a class="row" href="https://www.roblox.com/join/{code}">
  <img src="../icons/{key}.png" alt="" width="64" height="64">
  <span class="text"><span class="name">{title}</span><span class="desc">{desc}</span></span>
  <span class="go">Play</span>
</a>"""


def main():
    for ch in CHANNELS:
        cards = "\n".join(CARD.format(code=LINKS[k][ch], key=k, title=t, desc=d) for k, t, d in GAMES)
        out = ROOT / ch / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(PAGE.format(cards=cards, discord=DISCORD), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
