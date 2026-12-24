<p><img src="assets/banner.svg" alt="Reza Hakim. I run my own servers. I build my own tools." width="100%"></p>

<p align="center">
  <a href="https://reezakim.my.id"><img src="assets/icons/website.svg" width="48" height="48" alt="Website" title="Website"></a>
  <a href="https://linkedin.com/in/rezahakim"><img src="assets/icons/linkedin.svg" width="48" height="48" alt="LinkedIn" title="LinkedIn"></a>
  <a href="https://instagram.com/reezakim"><img src="assets/icons/instagram.svg" width="48" height="48" alt="Instagram" title="Instagram"></a>
  <a href="mailto:rezahakima@gmail.com"><img src="assets/icons/email.svg" width="48" height="48" alt="Email" title="Email"></a>
</p>

I'm a first-year Informatics student at UIN Sunan Gunung Djati Bandung, with a background in computer networking (TKJ). I build small tools, deploy them on servers I manage myself, and I'm working toward a career in infrastructure and DevOps.

## Main project: PIKAT

**[Try the demo](https://pikat.reezakim.my.id)** (no password needed, in Indonesian) · [Source code](https://github.com/reezakim/pikat) · [User guide source](https://github.com/reezakim/pakat)

PIKAT tracks equipment loans for the networking workshop at SMKN 1 Katapang. Students request tools, staff hand over a specific unit, and every returned item is inspected before the next person can borrow it.

<p><img src="assets/pikat-flow.svg" alt="PIKAT loan flow: request, approve, hand over, return, inspect" width="100%"></p>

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

**Servers and containers**

<p>
  <img src="assets/icons/linux.svg" width="48" height="48" alt="Linux" title="Linux">
  <img src="assets/icons/ubuntu.svg" width="48" height="48" alt="Ubuntu" title="Ubuntu">
  <img src="assets/icons/debian.svg" width="48" height="48" alt="Debian" title="Debian">
  <img src="assets/icons/docker.svg" width="48" height="48" alt="Docker" title="Docker">
  <img src="assets/icons/nginx.svg" width="48" height="48" alt="Nginx" title="Nginx">
  <img src="assets/icons/cloudflare.svg" width="48" height="48" alt="Cloudflare" title="Cloudflare">
</p>

**Code and data**

<p>
  <img src="assets/icons/bash.svg" width="48" height="48" alt="Bash" title="Bash">
  <img src="assets/icons/powershell.svg" width="48" height="48" alt="PowerShell" title="PowerShell">
  <img src="assets/icons/cpp.svg" width="48" height="48" alt="C++" title="C++">
  <img src="assets/icons/php.svg" width="48" height="48" alt="PHP" title="PHP">
  <img src="assets/icons/laravel.svg" width="48" height="48" alt="Laravel" title="Laravel">
  <img src="assets/icons/postgresql.svg" width="48" height="48" alt="PostgreSQL" title="PostgreSQL">
</p>

**Web and workflow**

<p>
  <img src="assets/icons/astro.svg" width="48" height="48" alt="Astro" title="Astro">
  <img src="assets/icons/tailwind.svg" width="48" height="48" alt="Tailwind CSS" title="Tailwind CSS">
  <img src="assets/icons/wordpress.svg" width="48" height="48" alt="WordPress" title="WordPress">
  <img src="assets/icons/git.svg" width="48" height="48" alt="Git" title="Git">
</p>

## Learning now

<p><img src="assets/terminal.svg" alt="Terminal. GitHub Actions: test and deploy my projects. Prometheus and Grafana: metrics for noc-sentinel. C++: write my own tools. Goal: infrastructure engineer." width="100%"></p>

<p>
  <img src="assets/icons/github-actions.svg" width="48" height="48" alt="GitHub Actions" title="GitHub Actions">
  <img src="assets/icons/prometheus.svg" width="48" height="48" alt="Prometheus" title="Prometheus">
  <img src="assets/icons/grafana.svg" width="48" height="48" alt="Grafana" title="Grafana">
</p>

## GitHub stats

<p><img src="assets/stats.svg" alt="Contributions, active days, longest streak and public repositories, with a chart of contributions per week" width="100%"></p>
<p><img src="assets/languages.svg" alt="My most used languages by code size" width="100%"></p>

<sub>Redrawn every day by [a small Python script](scripts/stats.py) running on [GitHub Actions](.github/workflows/stats.yml).</sub>
