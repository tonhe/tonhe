<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="$ telnet routerjockey.com -- Breaking networks since 1999. Explaining how since 2008.">
</picture>

<pre>
Building configuration...

Current configuration : 733 bytes
!
hostname tonhe
!
spanning-tree mode none
! ^ <a href="https://flatnetworksociety.com">flatnetworksociety.com</a>
!
interface Life0/0
 description Husband to Jessi, dad to Lily, servant to three dogs
 ip address dhcp
 no shutdown
!
ip route 0.0.0.0 0.0.0.0 192.0.2.1 name go
ip route 0.0.0.0 0.0.0.0 192.0.2.2 name rust
ip route 0.0.0.0 0.0.0.0 192.0.2.3 name python
ip route 0.0.0.0 0.0.0.0 Null0 250 name vendor-fluff
!
snmp-server location North-central Indiana
snmp-server contact <a href="https://routerjockey.com">routerjockey.com</a>
!
banner motd ^C
25+ years: ISPs, data centers, finance, gov, vendors, consulting
2015-2025: Lippert, network lead to Head of Strategy &amp; Architecture
Now: back in networking, happiest my terminal has been in years
^C
!
line con 0
 exec-timeout 0 0
 logging synchronous
!
end
</pre>

<!-- posts:start -->
<pre>
<b>tonhe#show logging</b>
Log Buffer (8192 bytes):

*Dec 15 09:00:00.000: %BLOG-5-POST: <a href="https://routerjockey.com/labs-as-code-part-3/">Labs as Code, Part 3: Build Cisco IOL and Juniper vJunos...</a>
*Dec 10 09:00:00.000: %BLOG-5-POST: <a href="https://routerjockey.com/linecon0/">linecon0: A Portable SSH, Telnet and Serial Client for...</a>
*Dec  8 09:00:00.000: %BLOG-5-POST: <a href="https://routerjockey.com/spanning-tree-per-vlan/">Spanning Tree Deep Dive, Part 2: A Tree for Every VLAN</a>
*Dec  4 12:00:00.000: %BLOG-5-POST: <a href="https://routerjockey.com/ai-pqc-scare/">AI Didn't Break Post-Quantum Crypto. The NSA Is Worried...</a>
*Dec  1 09:00:00.000: %BLOG-5-POST: <a href="https://routerjockey.com/lacp-keys-and-selection/">Link Aggregation Deep Dive, Part 3: Two Keys and Nobody...</a>
</pre>
<!-- posts:end -->

<pre>
<b>tonhe#show inventory</b>
NAME: "<a href="https://github.com/tonhe/viaduct">viaduct</a>", DESCR: "ECMP multipath traceroute"
PID: Go      , VID: V01, SN: tonhe/viaduct

NAME: "<a href="https://github.com/tonhe/linecon">linecon</a>", DESCR: "SSH/Telnet/serial client for crusty gear"
PID: Rust    , VID: V01, SN: tonhe/linecon

NAME: "<a href="https://github.com/tonhe/nbor">nbor</a>", DESCR: "TUI for discovering neighbors via CDP and LLDP"
PID: Go      , VID: V01, SN: tonhe/nbor

NAME: "<a href="https://github.com/tonhe/flo">flo</a>", DESCR: "TUI SNMP interface monitor"
PID: Go      , VID: V01, SN: tonhe/flo

NAME: "<a href="https://github.com/tonhe/headsup">headsup</a>", DESCR: "TUI and CLI for headscale admin"
PID: Go      , VID: V01, SN: tonhe/headsup

NAME: "<a href="https://github.com/tonhe/wiremap">wiremap</a>", DESCR: "Network assessment in a Flask"
PID: Python  , VID: V01, SN: tonhe/wiremap

NAME: "<a href="https://github.com/tonhe/switchcraft">switchcraft</a>", DESCR: "Excel in, Catalyst IOS-XE configs out"
PID: Python  , VID: V01, SN: tonhe/switchcraft

NAME: "<a href="https://github.com/tonhe/routerjockey-labs">routerjockey-labs</a>", DESCR: "Labs for routerjockey.com series"
PID: Shell   , VID: V01, SN: tonhe/routerjockey-labs
</pre>

```bash
brew tap tonhe/tap && brew install viaduct nbor flo headsup
```

<img src="https://github.com/tonhe/viaduct/raw/main/img/demo.gif" alt="viaduct tracing ECMP paths in a terminal" width="100%">

<pre>
<b>tonhe#show processes</b>
 PID  Runtime  Process      Description
   1  Shell    <a href="https://github.com/tonhe/agent-loop">agent-loop</a>   Unattended Claude Code issue-to-PR loop
   2  Python   <a href="https://github.com/tonhe/parcel-sync">parcel-sync</a>  Gmail shipping notices into Parcel
   3  Shell    <a href="https://github.com/tonhe/tm">tm</a>           tmux session switcher built on gum
   4  Shell    <a href="https://github.com/tonhe/dotfiles">dotfiles</a>     My shell setup, everywhere
</pre>

<pre>
<b>tonhe#show interfaces description</b>
Interface               Status  Protocol  Description
<a href="https://mattke.racing">mattke.racing</a>           up      down      427 drag truck, engine #2 WIP
<a href="https://dragstrips.org">dragstrips.org</a>          up      up        Every drag strip, one map
<a href="https://knightcap.app">knightcap.app</a>           up      up        Daily chess puzzles
<a href="https://recipes.mattke.net">recipes.mattke.net</a>      up      up        Family recipes, handwritten
<a href="https://flatnetworksociety.com">flatnetworksociety.com</a>  up      up        There is no spanning tree.
</pre>

<pre>
<b>tonhe#show version</b>
tonhe uptime is 27 years

Languages : <img src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white" alt="Go"> <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white" alt="Rust"> <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white" alt="Bash"> <img src="https://img.shields.io/badge/Swift-F05138?style=flat-square&logo=swift&logoColor=white" alt="Swift"> <img src="https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black" alt="C">
Platforms : <img src="https://img.shields.io/badge/Cisco-1BA0D7?style=flat-square&logo=cisco&logoColor=white" alt="Cisco"> <img src="https://img.shields.io/badge/Ubuntu-E95420?style=flat-square&logo=ubuntu&logoColor=white" alt="Ubuntu"> <img src="https://img.shields.io/badge/macOS-000000?style=flat-square&logo=apple&logoColor=white" alt="macOS"> <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker"> <img src="https://img.shields.io/badge/Tailscale-242424?style=flat-square&logo=tailscale&logoColor=white" alt="Tailscale">
Tools     : <img src="https://img.shields.io/badge/tmux-1BB91F?style=flat-square&logo=tmux&logoColor=white" alt="tmux"> <img src="https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=claude&logoColor=white" alt="Claude">
</pre>

<details>
<summary><tt><b>tonhe#show tech-support</b></tt></summary>
<pre>
------------------ show hobbies ------------------
woodworking, 3D printing, photography, board games,
fish tanks, watches, smoking brisket

------------------ show reading ------------------
Neal Stephenson, Andy Weir, Pratchett's City Watch
currently: way too much Dungeon Crawler Carl

------------------ show history ------------------
first Linux install: Slackware, 1994
Mac since 2008, Ubuntu everywhere it counts
CCNP, not big on certifications
</pre>
</details>

<pre>
<b>tonhe#exit</b>
Connection closed by foreign host.
</pre>
