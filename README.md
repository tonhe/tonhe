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

<!-- posts:start -->
<pre>
<b>tonhe# show logging</b>
*Nov 24: %BLOG-5-POST: <a href="https://routerjockey.com/hopmatrix-review/">HopMatrix: The Network Toolkit My Day Job Ships</a>
*Nov 19: %BLOG-5-POST: <a href="https://routerjockey.com/tailcat/">Tailcat: Netcat Over Tailscale's Data Plane, No Account…</a>
*Nov 17: %BLOG-5-POST: <a href="https://routerjockey.com/spanning-tree-deep-dive/">Spanning Tree Deep Dive, Part 1: The Standard Never Shuts a…</a>
*Nov 12: %BLOG-5-POST: <a href="https://routerjockey.com/octomon/">octomon: Is It the Wi-Fi, the ISP or the Internet?</a>
*Nov 10: %BLOG-5-POST: <a href="https://routerjockey.com/labs-as-code-part-2/">Labs as Code, Part 2: Real Images, Real Topology</a>
</pre>
<!-- posts:end -->

<pre>
<b>tonhe# show inventory</b>
NAME: "<a href="https://github.com/tonhe/viaduct">viaduct</a>", DESCR: "ECMP multipath traceroute for the terminal"
PID: Go      , VID: V01, SN: tonhe/viaduct

NAME: "<a href="https://github.com/tonhe/linecon">linecon</a>", DESCR: "SSH, Telnet and serial client for crusty old gear"
PID: Rust    , VID: V01, SN: tonhe/linecon

NAME: "<a href="https://github.com/tonhe/nbor">nbor</a>", DESCR: "TUI for discovering neighbors via CDP and LLDP"
PID: Go      , VID: V01, SN: tonhe/nbor

NAME: "<a href="https://github.com/tonhe/flo">flo</a>", DESCR: "TUI SNMP interface monitor with concurrent dashboards"
PID: Go      , VID: V01, SN: tonhe/flo

NAME: "<a href="https://github.com/tonhe/headsup">headsup</a>", DESCR: "Terminal UI and CLI for administering headscale"
PID: Go      , VID: V01, SN: tonhe/headsup

NAME: "<a href="https://github.com/tonhe/wiremap">wiremap</a>", DESCR: "Network assessment in a Flask"
PID: Python  , VID: V01, SN: tonhe/wiremap

NAME: "<a href="https://github.com/tonhe/switchcraft">switchcraft</a>", DESCR: "Excel workbook in, Catalyst IOS-XE configs out"
PID: Python  , VID: V01, SN: tonhe/switchcraft

NAME: "<a href="https://github.com/tonhe/routerjockey-labs">routerjockey-labs</a>", DESCR: "Labs for the routerjockey.com series"
PID: Shell   , VID: V01, SN: tonhe/routerjockey-labs
</pre>

```bash
brew tap tonhe/tap && brew install viaduct nbor flo headsup
```

<img src="https://github.com/tonhe/viaduct/raw/main/img/demo.gif" alt="viaduct tracing ECMP paths in a terminal" width="820">

<pre>
<b>tonhe# show processes</b>
 PID  Runtime  Process      Description
   1  Shell    <a href="https://github.com/tonhe/agent-loop">agent-loop</a>   Claude Code issue-to-PR loop, guardrails in scripts
   2  Python   <a href="https://github.com/tonhe/parcel-sync">parcel-sync</a>  Gmail shipping notices to Parcel, automatically
   3  Shell    <a href="https://github.com/tonhe/tm">tm</a>           tmux session switcher built on gum
   4  Shell    <a href="https://github.com/tonhe/dotfiles">dotfiles</a>     The config that follows me to every new machine
</pre>

<pre>
<b>tonhe# show interfaces description</b>
Interface               Status  Protocol  Description
<a href="https://mattke.racing">mattke.racing</a>           up      down      427 drag truck, engine #2 in progress
<a href="https://dragstrips.org">dragstrips.org</a>          up      up        Every drag strip in the U.S. and Canada
<a href="https://knightcap.app">knightcap.app</a>           up      up        Daily chess puzzles
<a href="https://recipes.mattke.net">recipes.mattke.net</a>      up      up        Family recipes in the cooks' own hand
<a href="https://flatnetworksociety.com">flatnetworksociety.com</a>  up      up        We don't exist. No spanning tree.
</pre>

<pre><b>tonhe# show version</b></pre>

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
