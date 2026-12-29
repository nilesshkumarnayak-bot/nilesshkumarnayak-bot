#!/usr/bin/env python3
"""Fetch live GitHub metrics for nilesshkumarnayak-bot and regenerate SVG UI."""

from __future__ import annotations

import json
import os
import subprocess
import urllib.request
from pathlib import Path

from generate_ui import ROOT, main as generate_all

USERNAME = "nilesshkumarnayak-bot"
LANG_COLORS = {
    "Kotlin": "#8b5cf6",
    "TypeScript": "#38bdf8",
    "JavaScript": "#facc15",
    "HTML": "#f97316",
    "CSS": "#60a5fa",
    "PHP": "#818cf8",
    "Python": "#34d399",
    "Shell": "#2dd4bf",
}
FALLBACK_COLORS = ["#22d3ee", "#a78bfa", "#f472b6", "#fb923c", "#4ade80"]


def get_token() -> str:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        return token
    try:
        return subprocess.check_output(["gh", "auth", "token"], text=True).strip()
    except Exception:
        return ""


def gh_request(url: str, token: str, query: str | None = None) -> dict | list:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": USERNAME}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps({"query": query}).encode("utf-8") if query else None
    if data:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    token = get_token()
    repos = gh_request(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner", token)
    public_repos = [r for r in repos if not r.get("private")]
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in public_repos)

    lang_bytes: dict[str, int] = {}
    for repo in public_repos:
        if repo.get("fork"):
            continue
        langs_url = repo.get("languages_url")
        if not langs_url:
            continue
        try:
            repo_langs = gh_request(langs_url, token)
            if isinstance(repo_langs, dict):
                for name, count in repo_langs.items():
                    lang_bytes[name] = lang_bytes.get(name, 0) + int(count)
        except Exception:
            continue

    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda x: -x[1])[:5]
    langs = []
    for idx, (name, count) in enumerate(sorted_langs):
        langs.append({
            "name": name,
            "pct": round((count / total_bytes) * 100.0, 1),
            "color": LANG_COLORS.get(name, FALLBACK_COLORS[idx % len(FALLBACK_COLORS)]),
        })

    contributions = 109
    commits = 99
    if token:
        try:
            gql = gh_request(
                "https://api.github.com/graphql",
                token,
                query=f'query {{ user(login: "{USERNAME}") {{ contributionsCollection {{ contributionCalendar {{ totalContributions }} totalCommitContributions }} }} }}',
            )
            cc = gql["data"]["user"]["contributionsCollection"]
            contributions = int(cc["contributionCalendar"]["totalContributions"])
            commits = int(cc["totalCommitContributions"])
        except Exception:
            pass

    stats = {
        "repo_count": len(public_repos),
        "total_stars": total_stars,
        "contributions": contributions,
        "commits": commits,
        "langs": langs,
    }
    stats_file = ROOT / "scripts" / "stats.json"
    stats_file.write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")

    import sys
    sys.argv = ["generate_ui.py", str(stats_file)]
    generate_all()


if __name__ == "__main__":
    main()
