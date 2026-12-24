"""Ambil statistik GitHub, lalu gambar jadi dua file SVG di assets/.

Dijalankan oleh .github/workflows/stats.yml. Hanya memakai pustaka bawaan Python.
Butuh dua environment variable: GITHUB_TOKEN dan GITHUB_LOGIN.
"""
import json
import os
import urllib.request
from datetime import date
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
WEEKS = 26                                      # jumlah minggu di grafik
SKIP = {"MDX", "Blade", "CSS", "HTML"}          # markup, tidak dihitung sebagai bahasa
TOP = 5                                         # jumlah bahasa yang ditampilkan

BG, GRID, TEXT, MUTED = "#14213d", "#2a3f6e", "#eef3ff", "#b7c4e4"
GOLD, MINT = "#ffc21a", "#7fe3c4"
FONT = "ui-sans-serif,system-ui,'Segoe UI',Helvetica,Arial,sans-serif"

QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes { languages(first: 20) { edges { size node { name } } } }
    }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def fetch(login, token):
    """Satu request ke GitHub GraphQL API. Gagal = berhenti, SVG lama tetap aman."""
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"Bearer {token}", "User-Agent": login},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        body = json.load(response)
    if body.get("errors") or not (body.get("data") or {}).get("user"):
        raise SystemExit(f"GitHub API error: {body.get('errors')}")
    return body["data"]["user"]


def summarize(user):
    """Ubah data mentah jadi angka yang siap digambar."""
    calendar = user["contributionsCollection"]["contributionCalendar"]
    weeks = [w["contributionDays"] for w in calendar["weeks"]]
    counts = [day["contributionCount"] for week in weeks for day in week]

    longest = streak = 0
    for count in counts:
        streak = streak + 1 if count else 0
        longest = max(longest, streak)

    sizes = {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name not in SKIP:
                sizes[name] = sizes.get(name, 0) + edge["size"]
    total = sum(sizes.values()) or 1
    ranked = sorted(sizes.items(), key=lambda item: -item[1])[:TOP]

    return {
        "tiles": [
            (calendar["totalContributions"], "contributions"),
            (sum(1 for c in counts if c), "active days"),
            (longest, "best streak"),
            (user["repositories"]["totalCount"], "public repos"),
        ],
        "weeks": [(w[0]["date"], sum(d["contributionCount"] for d in w)) for w in weeks][-WEEKS:],
        "languages": [(name, size / total * 100) for name, size in ranked],
    }


def card(height, label, style, body):
    """Bingkai yang sama untuk semua kartu."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="740" height="{height}" viewBox="0 0 740 {height}" '
        f'role="img" aria-label="{escape(label)}" font-family="{FONT}"><style>{style}'
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>"
        f'<rect width="740" height="{height}" rx="14" fill="{BG}"/>{body}</svg>\n'
    )


def draw_stats(data):
    parts = [f'<text x="30" y="44" font-size="22" fill="{TEXT}">Last 12 months</text>']
    for i, (value, label) in enumerate(data["tiles"]):
        x = 30 + i * 176
        unit = '<tspan font-size="24"> days</tspan>' if label == "best streak" else ""
        parts.append(
            f'<g class="in" style="animation-delay:{i * 0.12:.2f}s">'
            f'<text x="{x}" y="106" font-size="50" font-weight="700" fill="{GOLD if i == 0 else TEXT}">{value}{unit}</text>'
            f'<text x="{x}" y="138" font-size="22" fill="{MUTED}">{label}</text></g>'
        )

    weeks = data["weeks"]
    base, tall, left, step = 366, 130, 30, 680 / len(weeks)
    peak = max(max(count for _, count in weeks), 1)
    parts.append(f'<text x="30" y="194" font-size="22" fill="{TEXT}">Contributions per week</text>')

    labelled = False
    for i, (_, count) in enumerate(weeks):
        if not count:
            continue
        x, height = left + i * step, count / peak * tall
        r = min(4, height)
        parts.append(
            f'<path class="bar" style="animation-delay:{0.3 + i * 0.05:.2f}s" fill="{GOLD}" '
            f'd="M{x:.1f} {base}V{base - height + r:.1f}q0 -{r:.1f} {r:.1f} -{r:.1f}h{step - 6 - 2 * r:.1f}'
            f'q{r:.1f} 0 {r:.1f} {r:.1f}V{base}Z"/>'
        )
        if count == peak and not labelled:
            parts.append(f'<text x="{x + step / 2 - 3:.1f}" y="{base - tall - 8}" text-anchor="middle" font-size="22" font-weight="700" fill="{TEXT}">{count}</text>')
            labelled = True

    # Label bulan di minggu pertama tiap bulan. Bulan yang cuma kebagian 1-2 minggu dilewati.
    months = [date.fromisoformat(day).strftime("%b") for day, _ in weeks]
    starts = [i for i in range(len(weeks)) if i == 0 or months[i] != months[i - 1]]
    for i, following in zip(starts, starts[1:] + [len(weeks)]):
        if following - i >= 3:
            parts.append(f'<text x="{left + i * step:.1f}" y="{base + 32}" font-size="22" fill="{MUTED}">{months[i]}</text>')
    parts.append(f'<path d="M30 {base + 1}H710" stroke="{GRID}" stroke-width="2"/>')

    style = (
        ".in{animation:in .6s ease-out backwards}@keyframes in{from{opacity:0;transform:translateY(12px)}}"
        ".bar{transform-box:fill-box;transform-origin:50% 100%;animation:grow .7s cubic-bezier(.2,.8,.3,1.2) backwards}"
        "@keyframes grow{from{transform:scaleY(0)}}"
    )
    label = "GitHub stats: " + ", ".join(f"{v} {t}" for v, t in data["tiles"])
    return card(418, label, style, "".join(parts))


def draw_languages(data):
    parts = [f'<text x="30" y="46" font-size="22" fill="{TEXT}">Languages by code size</text>']
    top = max((share for _, share in data["languages"]), default=1)
    for i, (name, share) in enumerate(data["languages"]):
        y = 70 + i * 40
        width = max(share / top * 410, 6)
        parts.append(
            f'<text x="30" y="{y + 20}" font-size="22" fill="{TEXT}">{escape(name)}</text>'
            f'<rect class="bar" style="animation-delay:{i * 0.12:.2f}s" x="180" y="{y + 4}" width="{width:.1f}" height="18" rx="4" fill="{MINT}"/>'
            f'<text x="{180 + width + 12:.1f}" y="{y + 20}" font-size="22" fill="{MUTED}">{share:.1f}%</text>'
        )
    style = (
        ".bar{transform-box:fill-box;transform-origin:0 50%;animation:grow .9s ease-out backwards}"
        "@keyframes grow{from{transform:scaleX(0)}}"
    )
    label = "Languages by code size: " + ", ".join(f"{n} {s:.1f}%" for n, s in data["languages"])
    return card(78 + len(data["languages"]) * 40 + 10, label, style, "".join(parts))


def main():
    user = fetch(os.environ["GITHUB_LOGIN"], os.environ["GITHUB_TOKEN"])
    data = summarize(user)
    (ASSETS / "stats.svg").write_text(draw_stats(data), encoding="utf-8")
    (ASSETS / "languages.svg").write_text(draw_languages(data), encoding="utf-8")
    print("Selesai:", data["tiles"])


if __name__ == "__main__":
    main()
