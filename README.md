<p><img src="assets/banner.png" alt="Flat illustration of a desk with a coffee mug, a laptop showing a terminal and a small server rack. Text: Reza Hakim, I build and run my own servers." width="100%"></p>

I'm a first-year Informatics student at UIN Sunan Gunung Djati Bandung, with a background in computer networking (TKJ). I build small tools, deploy them on servers I manage myself, and I'm working toward a career in infrastructure and DevOps.

[Website](https://reezakim.my.id) · [LinkedIn](https://linkedin.com/in/rezahakim) · [Instagram](https://instagram.com/reezakim) · [Email](mailto:rezahakima@gmail.com)

## Main project: PIKAT

**[Try the demo](https://pikat.reezakim.my.id)** (no password needed, in Indonesian) · [Source code](https://github.com/reezakim/pikat) · [User guide source](https://github.com/reezakim/pakat)

PIKAT tracks equipment loans for the networking workshop at SMKN 1 Katapang. Students request tools, staff hand over a specific unit, and every returned item is inspected before the next person can borrow it.

The parts I care about most as an infrastructure person:

- Demo and production run from separate Docker Compose setups.
- Production is reached through Cloudflare Tunnel.
- The container checks its `.env` at startup and stops with a clear message if something is wrong.

Built with Laravel, Filament, PostgreSQL and Docker Compose.

## Other projects

| Project | What it does |
|:--|:--|
| [noc-sentinel](https://github.com/reezakim/noc-sentinel) | Pings the devices on a network, shows which are up, slow or down, and logs every change.<br><sub>C++17</sub> |
| [homelab-infra-gateway](https://github.com/reezakim/homelab-infra-gateway) | Puts a reverse proxy and network-wide ad blocking in one stack.<br><sub>Docker Compose, Nginx Proxy Manager, AdGuard Home</sub> |
| [server-health-check](https://github.com/reezakim/server-health-check) | Warns when disk, memory or CPU usage crosses a limit.<br><sub>Bash, Docker</sub> |
| [infra-learning-web](https://github.com/reezakim/infra-learning-web) | My portfolio site and learning lab.<br><sub>Astro, Tailwind CSS</sub> |

## Tools I use

- **Servers and networking:** Linux (Debian, Ubuntu), Nginx Proxy Manager, Cloudflare Tunnel, Tailscale
- **Containers:** Docker, Docker Compose
- **Code:** Bash, C++, PHP with Laravel
- **Database:** PostgreSQL

## Learning now

- GitHub Actions, to test and deploy my projects automatically
- Prometheus and Grafana, starting with a metrics endpoint for noc-sentinel
- C++ beyond class, so I can write my own tools
