"""Gambar judul tiap bagian README. Jalankan ulang setelah mengubah teks:

    python3 scripts/bagian.py
"""
from kabel import GOLD, INK, LANES, PINK, WHITE, save, text, wires


def title(lines, fill, y=128, size=88):
    return "".join(text(48, y + i * size, line, size, fill)[0] for i, line in enumerate(lines))


def about():
    lane = LANES["oranye"]
    body = title(["From cable", "to server"], lane["text"]) + wires("oranye", 280, 140)
    save("about.svg", 280, "From cable to server", lane["bg"], body)


def pikat():
    lane = LANES["biru"]
    body = title(["PIKAT"], lane["text"], 150, 130)
    body += text(52, 226, "Who has router no. 3?", 46, lane["text"], "isi")[0]
    save("pikat.svg", 308, "PIKAT", lane["bg"], body + wires("biru", 308, 90, 225))


def noc_sentinel():
    lane = LANES["biru"]
    body = title(["NOC Sentinel"], lane["text"], 118, 80)
    # Tiga perangkat yang di-ping bergantian. Ilustrasi, bukan data sungguhan.
    for i, name in enumerate(("Router", "Switch", "Server")):
        x = 48 + i * 226
        body += (
            f'<rect x="{x}" y="176" width="204" height="84" rx="9" fill="{PINK}" stroke="{INK}" stroke-width="5"/>'
            f'<circle class="ping" style="animation-delay:{i * 0.6}s" cx="{x + 32}" cy="218" r="11" fill="#0c8a4c" stroke="{INK}" stroke-width="4"/>'
        )
        body += text(x + 56, 232, name, 42, INK, "isi")[0]
    style = ".ping{animation:ping 3.6s steps(1) infinite}@keyframes ping{0%{fill:#fff}12%{fill:#0c8a4c}}"
    save("noc-sentinel.svg", 308, "NOC Sentinel", lane["bg"], body + wires("biru", 308, 90, 225), style)


def server_health_check():
    lane = LANES["biru"]
    body = title(["Server", "Health Check"], lane["text"], 108, 80)
    # Angka contoh dari README repo server-health-check: disk 7%, memori 19%, CPU 100%.
    for i, (name, value) in enumerate((("Disk", 7), ("Memory", 19), ("CPU", 100))):
        x = 48 + i * 226
        color = "#ff7d1f" if value >= 90 else GOLD
        body += text(x, 262, name, 40, lane["text"], "isi")[0]
        body += f'<rect x="{x}" y="280" width="204" height="30" rx="5" fill="{WHITE}" stroke="{INK}" stroke-width="5"/>'
        body += f'<rect x="{x + 3}" y="283" width="{max(198 * value / 100, 10):.0f}" height="24" rx="2" fill="{color}"/>'
    save("server-health-check.svg", 364, "Server Health Check", lane["bg"], body + wires("biru", 364, 120))


def contact():
    lane = LANES["cokelat"]
    body = title(["Plug in"], lane["text"], 160, 110) + wires("cokelat", 240, 120)
    save("contact.svg", 240, "Plug in: contact", lane["bg"], body)


def contact_ports():
    """Empat port, satu gambar per link supaya masing-masing bisa diklik."""
    for name, label in (("website", "Website"), ("linkedin", "LinkedIn"), ("instagram", "Instagram"), ("email", "Email")):
        pins = "".join(f'<path d="M{120 + i * 12} 92V72" stroke="{GOLD}" stroke-width="5"/>' for i in range(6))
        body = (
            f'<rect x="78" y="14" width="144" height="100" rx="9" fill="{WHITE}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M98 94V48h22V32h60v16h22v46z" fill="{INK}"/>{pins}'
        )
        body += text(150, 172, label, 48, WHITE, "isi", "middle")[0]
        save(f"port-{name}.svg", 210, label, LANES["cokelat"]["bg"], body, width=300)


if __name__ == "__main__":
    for draw in (about, pikat, noc_sentinel, server_health_check, contact, contact_ports):
        draw()
