<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="640" alt="$ telnet routerjockey.com -- Breaking networks since 1999. Explaining how since 2008.">
</picture>

</div>

```console
tonhe# show running-config
hostname tonhe
!
interface Life0/0
 description Husband to Jessi, dad to Lily, servant to three dogs
 description Based in north-central Indiana
 ip address dhcp
 no shutdown
!
interface Career0/0
 description 25+ yrs: ISPs, data centers, finance, gov, vendors, consulting
 description Lippert 2015-2025: network eng lead -> Head of Strategy
 description   & Architecture, Global InfoSec
 description Now: back to networking, happiest my terminal has been in years
!
router ospf 1
 network go 0.0.0.0 area 0
 network rust 0.0.0.0 area 0
 network python 0.0.0.0 area 0
 passive-interface vendor-fluff
!
spanning-tree mode none   ! see flatnetworksociety.com
!
line con 0
 exec-timeout 0 0
 transport preferred ssh
!
end
```

## `tonhe# show logging`

<!-- posts:start -->
| Timestamp | Message |
|---|---|
| <code>*Nov&nbsp;24&nbsp;2026</code> | `%BLOG-5-POST:` [HopMatrix: The Network Toolkit My Day Job Ships](https://routerjockey.com/hopmatrix-review/) |
| <code>*Nov&nbsp;19&nbsp;2026</code> | `%BLOG-5-POST:` [Tailcat: Netcat Over Tailscale's Data Plane, No Account Required](https://routerjockey.com/tailcat/) |
| <code>*Nov&nbsp;17&nbsp;2026</code> | `%BLOG-5-POST:` [Spanning Tree Deep Dive, Part 1: The Standard Never Shuts a Port Down](https://routerjockey.com/spanning-tree-deep-dive/) |
| <code>*Nov&nbsp;12&nbsp;2026</code> | `%BLOG-5-POST:` [octomon: Is It the Wi-Fi, the ISP or the Internet?](https://routerjockey.com/octomon/) |
| <code>*Nov&nbsp;10&nbsp;2026</code> | `%BLOG-5-POST:` [Labs as Code, Part 2: Real Images, Real Topology](https://routerjockey.com/labs-as-code-part-2/) |
<!-- posts:end -->

## `tonhe# show inventory`

| NAME | PID | DESCR |
|---|---|---|
| [viaduct](https://github.com/tonhe/viaduct) | Go | Terminal-native traceroute with real-time ECMP multipath discovery |
| [linecon](https://github.com/tonhe/linecon) | Rust | `line con 0`: SSH, Telnet and serial client that still talks to the crusty old gear |
| [nbor](https://github.com/tonhe/nbor) | Go | TUI for discovering neighbors via CDP and LLDP |
| [flo](https://github.com/tonhe/flo) | Go | TUI SNMP interface monitor with concurrent dashboards |
| [headsup](https://github.com/tonhe/headsup) | Go | Terminal UI and CLI for administering headscale |
| [wiremap](https://github.com/tonhe/wiremap) | Python | Network assessment in a Flask |
| [switchcraft](https://github.com/tonhe/switchcraft) | Python | Excel workbook in, Catalyst IOS-XE configs out |
| [routerjockey&#8209;labs](https://github.com/tonhe/routerjockey-labs) | Shell | Companion labs and code for the routerjockey.com series |

```bash
brew tap tonhe/tap && brew install viaduct nbor flo headsup
```

<img src="https://github.com/tonhe/viaduct/raw/main/img/demo.gif" alt="viaduct tracing ECMP paths in a terminal" width="820">

## `tonhe# show processes`

| PID | Process | Description |
|---:|---|---|
| 1 | [agent&#8209;loop](https://github.com/tonhe/agent-loop) | GitHub Actions that run Claude Code as an unattended issue-to-PR loop, guardrails in scripts not prompts |
| 2 | [parcel&#8209;sync](https://github.com/tonhe/parcel-sync) | Gmail shipping notices to Parcel, automatically |
| 3 | [tm](https://github.com/tonhe/tm) | tmux session switcher built on gum |
| 4 | [dotfiles](https://github.com/tonhe/dotfiles) | The config that follows me to every new machine |

## `tonhe# show interfaces description`

| Interface | Status | Protocol | Description |
|---|---|---|---|
| [mattke.racing](https://mattke.racing) | up | down | 427-powered Colorado drag truck. Engine #2 in progress |
| [dragstrips.org](https://dragstrips.org) | up | up | Every U.S. and Canadian drag strip, past and present, on one map |
| [knightcap.app](https://knightcap.app) | up | up | Daily chess puzzles |
| [recipes.mattke.net](https://recipes.mattke.net) | up | up | Family recipes in the cooks' own words and handwriting |
| [flatnetworksociety.com](https://flatnetworksociety.com) | up | up | We don't exist. There is no spanning tree. |

## `tonhe# show version`

![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white)
![Swift](https://img.shields.io/badge/Swift-F05138?style=flat-square&logo=swift&logoColor=white)
![C](https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black)
<br>
![Cisco](https://img.shields.io/badge/Cisco-1BA0D7?style=flat-square&logo=cisco&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?style=flat-square&logo=ubuntu&logoColor=white)
![macOS](https://img.shields.io/badge/macOS-000000?style=flat-square&logo=apple&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Tailscale](https://img.shields.io/badge/Tailscale-242424?style=flat-square&logo=tailscale&logoColor=white)
<br>
![tmux](https://img.shields.io/badge/tmux-1BB91F?style=flat-square&logo=tmux&logoColor=white)
![Claude](https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=claude&logoColor=white)

<details>
<summary><b>More about me</b></summary>
<br>

- First Linux install: Slackware, 1994. On a Mac since 2008, but still run Ubuntu everywhere it counts.
- Hobby addict: woodworking, 3D printing, photography, board games, fish tanks, watches, and smoking brisket with a craft beer in hand.
- Reading: Neal Stephenson, Andy Weir, Pratchett's City Watch, and currently way too much *Dungeon Crawler Carl*.
- Holding a CCNP and not big on certifications. I'd rather understand how it works.

</details>

<div align="center">

```
% Connection closed by foreign host.
```

</div>
