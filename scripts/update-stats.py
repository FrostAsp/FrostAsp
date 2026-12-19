"""Generate the GitHub profile stats from public repository metadata."""
from collections import Counter
from datetime import datetime, timezone
from html import escape
from pathlib import Path
import json
import os
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "github-stats.svg"
USERNAME = os.environ.get("GITHUB_REPOSITORY_OWNER", "FrostAsp")
BASE = "https://api.github.com"
def fetch(path):
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "FrostAsp-profile-stats"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    with urllib.request.urlopen(urllib.request.Request(BASE + path, headers=headers), timeout=30) as response:
        return json.load(response)

def public_stats():
    user = urllib.parse.quote(USERNAME, safe="")
    profile = fetch(f"/users/{user}")
    repos = []
    page = 1
    while True:
        batch = fetch(f"/users/{user}/repos?per_page=100&page={page}&type=owner")
        repos.extend(repo for repo in batch if not repo.get("private") and repo["name"].lower() != USERNAME.lower())
        if len(batch) < 100:
            break
        page += 1
    languages = Counter(repo["language"] for repo in repos if repo.get("language"))
    return len(repos), sum(repo["stargazers_count"] for repo in repos), profile["followers"], languages

def render(repo_count, stars, followers, languages, stamp, pending=False):
    card = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="236" viewBox="0 0 1000 236" role="img" aria-label="Public GitHub activity">',
            '<rect width="998" height="234" x="1" y="1" rx="16" fill="#0b1224" stroke="#33446a"/>',
            '<g font-family="Arial, Helvetica, sans-serif">', '<text x="28" y="35" font-size="13" font-weight="bold" fill="#76e1ee" letter-spacing="2">PUBLIC GITHUB ACTIVITY</text>']
    for x, value, label in [(28,repo_count,"Public repositories"), (338,stars,"Repository stars"), (648,followers,"Followers")]:
        card += [f'<rect x="{x}" y="53" width="295" height="78" rx="10" fill="#152039" stroke="#263b5d"/>',
                 f'<text x="{x+18}" y="86" font-size="28" font-weight="bold" fill="#f0f4ff">{escape(str(value))}</text>',
                 f'<text x="{x+18}" y="109" font-size="15" fill="#a8b9dc">{label}</text>']
    if languages:
        total = sum(languages.values())
        x = 28
        palette = ["#62d9ef","#ad8dff","#69dfc4","#f6b171","#7198ec","#687c9f"]
        top = languages.most_common(5)
        extra = total-sum(v for _,v in top)
        if extra:
            top.append(("Other",extra))
        card.append('<text x="28" y="153" font-size="13" fill="#c0cde8">Primary languages by repository count</text>')
        for idx,(name,count) in enumerate(top):
            width = 944*count/total
            card.append(f'<rect x="{x:.2f}" y="163" width="{width:.2f}" height="9" fill="{palette[idx]}"/>')
            x += width
        x = 28
        for idx,(name,count) in enumerate(top):
            card.append(f'<circle cx="{x+5}" cy="191" r="4" fill="{palette[idx]}"/>')
            card.append(f'<text x="{x+15}" y="195" font-size="12" fill="#dce5f7">{escape(name[:18])} {count/total:.0%}</text>')
            x += 157
    else:
        card.append('<text x="28" y="162" font-size="15" fill="#c0cde8">Live language breakdown and remaining stats activate on the first workflow run.</text>')
    card += [f'<text x="28" y="219" font-size="12" fill="#8599bf">{escape(stamp)}</text>', '</g></svg>']
    OUT.write_text("".join(card), encoding="utf-8")

if __name__ == "__main__":
    if "--initial" in __import__("sys").argv:
        render(13, "—", "—", {}, "Initial public profile snapshot · 19 Dec 2026 (before automation)", True)
    else:
        render(*public_stats(), "Updated " + datetime.now(timezone.utc).strftime("%d %b %Y · %H:%M UTC") + " · Profile README repo excluded")
