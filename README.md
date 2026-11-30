<div align="center">

# Hey, I'm Tony 👋

**Breaking networks since 1999. Explaining how since 2008.**

Infrastructure Architect at RedEye Network Solutions · Packet Pushers guest · Tech Field Day delegate · Cisco Champion

[![routerjockey.com](https://img.shields.io/badge/blog-routerjockey.com-0a66c2?style=for-the-badge&logo=rss&logoColor=white)](https://routerjockey.com)
[![anthonymattke.com](https://img.shields.io/badge/web-anthonymattke.com-222?style=for-the-badge&logo=googlechrome&logoColor=white)](https://anthonymattke.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-anthonymattke-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/anthonymattke)
<br>
[![Bluesky](https://img.shields.io/badge/Bluesky-tonhe-0285FF?style=for-the-badge&logo=bluesky&logoColor=white)](https://bsky.app/profile/tonhe.bsky.social)
[![Mastodon](https://img.shields.io/badge/Mastodon-@tonhe@hachyderm.io-6364FF?style=for-the-badge&logo=mastodon&logoColor=white)](https://hachyderm.io/@tonhe)
[![X](https://img.shields.io/badge/@tonhe-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/tonhe)

</div>

```console
routerjockey# show running-config | section tonhe
hostname tonhe
!
interface Life0/0
 description Husband to Jessi, dad to Lily, servant to three dogs
 ip address north-central.indiana 255.255.255.0
 no shutdown
!
interface Career0/0
 description 25+ yrs: ISPs, data centers, finance, gov, vendors, consulting
 description Lippert 2015-2025: network eng lead -> Head of Strategy & Architecture, Global InfoSec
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

## 🛠️ Terminal tools

The pinned repos above are the headliners. Also worth a look: **[nbor](https://github.com/tonhe/nbor)**, a TUI for CDP/LLDP neighbor discovery. Most of them install from my tap:

```bash
brew tap tonhe/tap && brew install viaduct nbor flo headsup
```

## ⚙️ Network automation

- **[routerjockey-labs](https://github.com/tonhe/routerjockey-labs)** -- companion labs and code for the routerjockey.com series
- **[asa-audit](https://github.com/tonhe/asa-audit)** -- find dead ACEs and unused objects in ASA configs
- **[moba2secure](https://github.com/tonhe/moba2secure)** -- migrate MobaXterm sessions to SecureCRT
- **[fdm-snmp](https://github.com/tonhe/fdm-snmp)** · **[acl-inventory](https://github.com/tonhe/acl-inventory)** · **[pfx2pem](https://github.com/tonhe/pfx2pem)** · **[nxconfig-script](https://github.com/tonhe/nxconfig-script)** -- greatest hits of "there has to be a faster way"

## 🏠 Homelab & glue

- **[agent-loop](https://github.com/tonhe/agent-loop)** -- reusable GitHub Actions that run Claude Code as an unattended issue-to-PR loop, guardrails in scripts not prompts
- **[parcel-sync](https://github.com/tonhe/parcel-sync)** -- Gmail shipping notices to Parcel, automatically
- **[tm](https://github.com/tonhe/tm)** -- a pretty tmux session switcher built on gum
- **[dotfiles](https://github.com/tonhe/dotfiles)** -- because a fresh shell is a sad shell

## 🌐 Side quests

| | |
|---|---|
| 🏁 **[mattke.racing](https://mattke.racing)** | Build log and timeslips for my 427-powered Chevy Colorado drag truck. Sick Week 2025: DNF. Engine #2 is in progress. I'll be back. |
| 🗺️ **[dragstrips.org](https://dragstrips.org)** | Every U.S. and Canadian drag strip, past and present, on one map |
| ♞ **[knightcap.app](https://knightcap.app)** | Daily chess puzzles |
| 🍖 **[recipes.mattke.net](https://recipes.mattke.net)** | Family recipes from the Mattke kitchens, in the cooks' own words and handwriting |
| 🌲 **[flatnetworksociety.com](https://flatnetworksociety.com)** | We don't exist. There is no spanning tree. |

## 🧰 Daily drivers

![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white)
![Swift](https://img.shields.io/badge/Swift-F05138?style=flat-square&logo=swift&logoColor=white)
![C](https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black)
![Cisco](https://img.shields.io/badge/Cisco-1BA0D7?style=flat-square&logo=cisco&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?style=flat-square&logo=ubuntu&logoColor=white)
![macOS](https://img.shields.io/badge/macOS-000000?style=flat-square&logo=apple&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Tailscale](https://img.shields.io/badge/Tailscale-242424?style=flat-square&logo=tailscale&logoColor=white)
![tmux](https://img.shields.io/badge/tmux-1BB91F?style=flat-square&logo=tmux&logoColor=white)
![Claude](https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=claude&logoColor=white)

<details>
<summary><b>🧠 More about me</b></summary>
<br>

- First Linux install: Slackware, 1994. On a Mac since 2008, but still run Ubuntu everywhere it counts.
- Former freelance writer for InformationWeek's *Network Computing*. Book is on the bucket list.
- Hobby addict: woodworking, 3D printing, photography, board games, fish tanks, watches, and smoking brisket with a craft beer in hand.
- Reading: Neal Stephenson, Andy Weir, Pratchett's City Watch, and currently way too much *Dungeon Crawler Carl*.
- Holding a CCNP and not big on certifications. I'd rather understand how it works.

</details>

<div align="center">

```
% Connection closed by foreign host.
```

</div>
