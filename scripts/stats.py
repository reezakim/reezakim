"""Ambil jumlah kontribusi GitHub per minggu, lalu gambar jadi assets/stats.svg.

Dijalankan oleh .github/workflows/stats.yml. Hanya memakai pustaka bawaan Python.
Butuh dua environment variable: GITHUB_TOKEN dan GITHUB_LOGIN.
"""
import json
import os
import urllib.request
from datetime import date

from kabel import GOLD, INK, LANES, save, text, wires

WEEKS = 26          # jumlah minggu di grafik
HEIGHT = 476

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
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


def per_week(user):
    """Jumlahkan kontribusi harian jadi [(tanggal awal minggu, jumlah), ...]."""
    weeks = user["contributionsCollection"]["contributionCalendar"]["weeks"]
    rows = []
    for week in weeks[-WEEKS:]:
        days = week["contributionDays"]
        rows.append((days[0]["date"], sum(day["contributionCount"] for day in days)))
    return rows


def draw(weeks):
    """Tiap minggu jadi satu pin emas, seperti pin di konektor RJ45."""
    lane = LANES["hijau"]
    base, tall, left, step = 396, 170, 48, 700 / len(weeks)
    peak = max(max(count for _, count in weeks), 1)
    body = text(48, 110, "Lab notes", 80, lane["text"])[0]
    body += text(50, 166, f"Contributions per week, last {len(weeks)} weeks", 34, lane["text"], "isi")[0]

    labelled = False
    for i, (_, count) in enumerate(weeks):
        x = left + i * step
        if not count:
            body += f'<rect x="{x:.1f}" y="{base - 6}" width="{step - 8:.1f}" height="6" fill="{INK}"/>'
            continue
        height = max(count / peak * tall, 8)
        body += (
            f'<rect class="pin" style="animation-delay:{i * 0.04:.2f}s" x="{x:.1f}" y="{base - height:.1f}" '
            f'width="{step - 8:.1f}" height="{height:.1f}" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>'
        )
        if count == peak and not labelled:
            body += text(x + step / 2 - 4, base - tall - 12, str(count), 34, lane["text"], "isi", "middle")[0]
            labelled = True

    # Nama bulan di minggu pertamanya. Bulan yang cuma kebagian 1-2 minggu dilewati.
    months = [date.fromisoformat(day).strftime("%b") for day, _ in weeks]
    starts = [i for i in range(len(weeks)) if i == 0 or months[i] != months[i - 1]]
    for i, following in zip(starts, starts[1:] + [len(weeks)]):
        if following - i >= 3:
            body += text(left + i * step, base + 44, months[i], 34, lane["text"], "isi")[0]

    style = (
        ".pin{transform-box:fill-box;transform-origin:50% 100%;animation:pin .7s cubic-bezier(.2,.8,.3,1.2) backwards}"
        "@keyframes pin{from{transform:scaleY(0)}}"
    )
    label = f"Lab notes. {sum(c for _, c in weeks)} GitHub contributions in the last {len(weeks)} weeks"
    save("stats.svg", HEIGHT, label, lane["bg"], body + wires("hijau", HEIGHT, 238), style)


def main():
    weeks = per_week(fetch(os.environ["GITHUB_LOGIN"], os.environ["GITHUB_TOKEN"]))
    draw(weeks)
    print("Selesai:", weeks)


if __name__ == "__main__":
    main()
