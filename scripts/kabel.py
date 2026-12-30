"""Alat gambar bergaya Kabel untuk SVG di README ini. Hanya memakai pustaka bawaan Python.

Teks digambar sebagai garis luar huruf (huruf.json), karena GitHub tidak mengizinkan
SVG memuat font dari luar.
"""
import json
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FONT = json.loads((Path(__file__).parent / "huruf.json").read_text(encoding="utf-8"))

WIDTH = 1200
INK, PINK, WHITE, GOLD = "#2a0f1c", "#f6b9cf", "#ffffff", "#e8b93c"

# Satu warna selalu berarti satu bagian, sama seperti di reezakim.my.id.
# Urutan = urutan kabel dari kiri ke kanan. Yang paling kiri selesai lebih dulu.
LANES = {
    "oranye": {"x": 965, "wire": "#ff7d1f", "bg": "#ffb27d", "text": INK},
    "biru": {"x": 1023, "wire": "#1f5fe0", "bg": "#1a4fc0", "text": WHITE},
    "hijau": {"x": 1081, "wire": "#0c8a4c", "bg": "#0c6b3d", "text": WHITE},
    "cokelat": {"x": 1139, "wire": "#7a4424", "bg": "#69391d", "text": WHITE},
}
# Belang kabel berulang tiap 28 satuan. Tinggi gambar kelipatan 28 supaya belangnya
# tetap nyambung di gambar berikutnya.
THICK = 16      # tebal satu urat
PORT_X = 850    # titik tengah port di setiap gambar

STYLE = (
    ".data{animation:data 3.6s linear infinite}@keyframes data{to{stroke-dashoffset:-1}}"
    ".led{animation:led 3.6s steps(1) infinite}@keyframes led{0%,100%{opacity:1}88%{opacity:.25}94%{opacity:1}97%{opacity:.25}}"
    "@media(prefers-reduced-motion:reduce){*{animation:none!important}.data{opacity:0}}"
)


def text(x, y, content, size, fill, font="judul", anchor="start"):
    """Tulis satu baris teks. Mengembalikan (svg, posisi x di ujung kanan)."""
    face = FONT[font]
    scale = size / face["upem"]
    track = -0.02 * face["upem"] if font == "judul" else 0
    length = sum(face["glyphs"][c][0] + track for c in content) * scale
    if anchor == "middle":
        x -= length / 2
    parts, pen = [], 0
    for char in content:
        advance, path = face["glyphs"][char]
        if path:
            parts.append(f'<path transform="translate({pen:.0f})" d="{path}"/>')
        pen += advance + track
    svg = f'<g transform="translate({x:.1f} {y:.1f}) scale({scale:.5f} -{scale:.5f})" fill="{fill}">{"".join(parts)}</g>'
    return svg, x + length


def strand(path, color, striped):
    """Satu urat kabel: garis tepi, warna dasar, lalu belang kalau perlu."""
    out = f'<path d="{path}" stroke="{INK}" stroke-width="{THICK + 6}"/>'
    out += f'<path d="{path}" stroke="{WHITE if striped else color}" stroke-width="{THICK}"/>'
    if striped:
        out += f'<path d="{path}" stroke="{color}" stroke-width="{THICK}" stroke-dasharray="14"/>'
    return out


def pulse(path, delay=0.0):
    """Titik terang yang berjalan di sepanjang kabel."""
    return (
        f'<path class="data" style="animation-delay:-{delay}s" d="{path}" pathLength="1" stroke="#fff6c9" '
        f'stroke-width="9" stroke-linecap="round" stroke-dasharray=".001 .999"/>'
    )


def passing(lane, height):
    """Sepasang kabel yang hanya lewat, untuk bagian di bawahnya."""
    x, color = LANES[lane]["x"], LANES[lane]["wire"]
    left, right = f"M{x - 10} -14V{height + 9}", f"M{x + 10} -14V{height + 9}"
    return strand(left, color, True) + strand(right, color, False)


def into_port(lane, y):
    """Sepasang kabel dari tepi atas, berbelok masuk ke port di sebelah kiri."""
    x, color = LANES[lane]["x"], LANES[lane]["wire"]
    edge = PORT_X + 48
    outer = f"M{x + 10} -9V{y - 50}Q{x + 10} {y + 10} {x - 50} {y + 10}H{edge}"
    inner = f"M{x - 10} -9V{y - 60}Q{x - 10} {y - 10} {x - 60} {y - 10}H{edge}"
    return strand(outer, color, False) + strand(inner, color, True) + pulse(outer)


def out_of_port(lane, y, height):
    """Kebalikannya: keluar dari port kedua, lanjut ke gambar berikutnya."""
    x, color = LANES[lane]["x"], LANES[lane]["wire"]
    edge = PORT_X + 48
    outer = f"M{edge} {y - 10}H{x - 50}Q{x + 10} {y - 10} {x + 10} {y + 50}V{height + 9}"
    inner = f"M{edge} {y + 10}H{x - 60}Q{x - 10} {y + 10} {x - 10} {y + 60}V{height + 9}"
    return strand(outer, color, False) + strand(inner, color, True) + pulse(outer, 1.8)


def port(y):
    """Port RJ45 menghadap kanan dengan konektor yang sudah terpasang."""
    x = PORT_X
    pins = "".join(f'<path d="M{x - 26} {y - 22 + i * 9}h16" stroke="{GOLD}" stroke-width="5"/>' for i in range(6))
    return (
        f'<rect x="{x - 56}" y="{y - 52}" width="96" height="104" rx="9" fill="{WHITE}" stroke="{INK}" stroke-width="5"/>'
        f'<path d="M{x + 40} {y - 34}H{x - 22}V{y - 18}H{x - 38}V{y + 18}H{x - 22}V{y + 34}H{x + 40}Z" fill="{INK}"/>'
        f'<rect x="{x - 30}" y="{y - 28}" width="80" height="56" rx="6" fill="#fbe3ec" stroke="{INK}" stroke-width="4"/>{pins}'
        f'<circle class="led" cx="{x - 44}" cy="{y - 39}" r="6" fill="#0c8a4c"/>'
    )


def wires(lane, height, y_in, y_out=None):
    """Semua kabel di satu gambar: yang masuk, yang keluar, dan yang cuma lewat."""
    names = list(LANES)
    later = names[names.index(lane) + 1:]
    out = "".join(passing(name, height) for name in later)
    out += into_port(lane, y_in)
    if y_out:
        out += out_of_port(lane, y_out, height)
    out = f'<g fill="none">{out}</g>{port(y_in)}'
    return out + (port(y_out) if y_out else "")


def save(name, height, label, bg, body, style="", width=WIDTH):
    (ASSETS / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'role="img" aria-label="{escape(label)}"><style>{STYLE}{style}</style>'
        f'<rect width="{width}" height="{height}" fill="{bg}"/>{body}</svg>\n',
        encoding="utf-8",
    )
