#!/usr/bin/env python3
"""Fetch live GitHub metrics & 52-week contribution calendar for nilesshkumarnayak-bot."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

from generate_ui import ROOT, main as generate_all

USERNAME = "nilesshkumarnayak-bot"
LANG_COLORS = {
    "Kotlin": "#8b5cf6",
    "TypeScript": "#38bdf8",
    "JavaScript": "#facc15",
    "HTML": "#f97316",
    "CSS": "#60a5fa",
    "SCSS": "#ec4899",
    "PHP": "#818cf8",
    "Python": "#34d399",
    "Shell": "#2dd4bf",
    "C++": "#4ade80",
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


def fmt_short_date(iso_date: str) -> str:
    if not iso_date:
        return "-"
    dt = datetime.strptime(iso_date, "%Y-%m-%d")
    return dt.strftime("%b %-d")


def compute_streaks(days: list[dict]) -> tuple[int, str, int, str]:
    if not days:
        return 0, "No activity", 0, "No activity"

    # Longest streak
    best_len = 0
    best_start = ""
    best_end = ""
    cur_len = 0
    cur_start = ""

    for d in days:
        c = int(d["contributionCount"])
        if c > 0:
            if cur_len == 0:
                cur_start = d["date"]
            cur_len += 1
            if cur_len >= best_len:
                best_len = cur_len
                best_start = cur_start
                best_end = d["date"]
        else:
            cur_len = 0
            cur_start = ""

    # Current streak (allow today to be 0 if yesterday had contributions)
    idx = len(days) - 1
    if idx >= 0 and int(days[idx]["contributionCount"]) == 0:
        idx -= 1
    active_len = 0
    active_end = days[idx]["date"] if idx >= 0 and int(days[idx]["contributionCount"]) > 0 else ""
    active_start = active_end
    while idx >= 0 and int(days[idx]["contributionCount"]) > 0:
        active_len += 1
        active_start = days[idx]["date"]
        idx -= 1

    cur_range = f"{fmt_short_date(active_start)} - {fmt_short_date(active_end)}" if active_len > 0 else "Start today"
    best_range = f"{fmt_short_date(best_start)} - {fmt_short_date(best_end)}" if best_len > 0 else "-"
    return active_len, cur_range, best_len, best_range


def main() -> None:
    token = get_token()
    repos = gh_request(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner", token)
    public_repos = [r for r in repos if not r.get("private")]
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in public_repos)

    lang_bytes: dict[str, int] = {}
    repo_lang_counts: dict[str, int] = {}
    for repo in public_repos:
        primary_lang = repo.get("language")
        if primary_lang:
            repo_lang_counts[primary_lang] = repo_lang_counts.get(primary_lang, 0) + 1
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
    sorted_code = sorted(lang_bytes.items(), key=lambda x: -x[1])[:5]
    code_langs = [
        {
            "name": name,
            "pct": round((count / total_bytes) * 100.0, 1),
            "color": LANG_COLORS.get(name, FALLBACK_COLORS[i % len(FALLBACK_COLORS)]),
        }
        for i, (name, count) in enumerate(sorted_code)
    ]

    total_repo_langs = sum(repo_lang_counts.values()) or 1
    sorted_repo_langs = sorted(repo_lang_counts.items(), key=lambda x: -x[1])[:5]
    repo_langs = [
        {
            "name": name,
            "pct": round((count / total_repo_langs) * 100.0, 1),
            "color": LANG_COLORS.get(name, FALLBACK_COLORS[i % len(FALLBACK_COLORS)]),
        }
        for i, (name, count) in enumerate(sorted_repo_langs)
    ]

    followers = 0
    total_contributions = 111
    commits = 99
    weeks: list[list[int]] = []
    weekday_totals = [0] * 7  # Mon=0..Sun=6
    active_days = 0
    best_day = 0
    this_week = 0
    cur_streak = 0
    cur_streak_range = "Start today"
    long_streak = 0
    long_streak_range = "-"

    if token:
        try:
            gql = gh_request(
                "https://api.github.com/graphql",
                token,
                query=f'''query {{
                  user(login: "{USERNAME}") {{
                    followers {{ totalCount }}
                    contributionsCollection {{
                      totalCommitContributions
                      contributionCalendar {{
                        totalContributions
                        weeks {{
                          contributionDays {{
                            date
                            contributionCount
                            weekday
                          }}
                        }}
                      }}
                    }}
                  }}
                }}''',
            )
            user_data = gql["data"]["user"]
            followers = int(user_data["followers"]["totalCount"])
            cc = user_data["contributionsCollection"]
            commits = int(cc["totalCommitContributions"])
            cal = cc["contributionCalendar"]
            total_contributions = int(cal["totalContributions"])
            raw_weeks = cal["weeks"]

            flat_days: list[dict] = []
            for w in raw_weeks:
                for d in w["contributionDays"]:
                    flat_days.append(d)
                    cnt = int(d["contributionCount"])
                    # GitHub weekday: 0=Sun..6=Sat -> map to Mon=0..Sun=6
                    mon_idx = (int(d["weekday"]) - 1) % 7
                    weekday_totals[mon_idx] += cnt

            recent_weeks = raw_weeks[-26:]
            for w in recent_weeks:
                weeks.append([int(d["contributionCount"]) for d in w["contributionDays"]])

            recent_days = [d for w in recent_weeks for d in w["contributionDays"]]
            active_days = sum(1 for d in recent_days if int(d["contributionCount"]) > 0)
            best_day = max((int(d["contributionCount"]) for d in recent_days), default=0)
            if recent_weeks:
                this_week = sum(int(d["contributionCount"]) for d in recent_weeks[-1]["contributionDays"])

            cur_streak, cur_streak_range, long_streak, long_streak_range = compute_streaks(flat_days)
        except Exception as exc:
            print(f"GraphQL fallback: {exc}", file=sys.stderr)

    stats = {
        "repo_count": len(public_repos),
        "total_stars": total_stars,
        "followers": followers,
        "contributions": total_contributions,
        "commits": commits,
        "current_streak": cur_streak,
        "current_streak_range": cur_streak_range,
        "longest_streak": long_streak,
        "longest_streak_range": long_streak_range,
        "weekday_counts": weekday_totals,
        "langs": code_langs,
        "repo_langs": repo_langs,
        "code_kb": round(total_bytes / 1024),
        "heatmap_weeks": weeks,
        "active_days": active_days,
        "best_day": best_day,
        "this_week": this_week,
    }
    stats_file = ROOT / "scripts" / "stats.json"
    stats_file.write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")

    sys.argv = ["generate_ui.py", str(stats_file)]
    generate_all()


if __name__ == "__main__":
    main()
