# The tests

All tests ran on 27 December 2026 on one Windows 11 computer, using [VPN Gate](https://www.vpngate.net) servers over OpenVPN.
Volunteers' addresses are identified only by provider and number, and the four profiles are called A to D. "Home" is the country
we connected from without a VPN.

| Test | Question | Answer |
|---|---|---|
| [1](#1-profiles-and-addresses) | Why do some servers work only for some profiles? | The verdict depends on address and profile together |
| [2](#2-the-first-answer) | Does the answer change over time? | The first "yes" can be wrong; after seconds it settles |
| [3](#3-visitors-without-an-account) | Can a server be tested without an account? | Not reliably |
| [4](#4-public-proxy-lists) | Do public proxy lists predict refusals? | Weakly at best |
| [5](#5-name-servers-and-language) | Does anything but the address set the country? | Nothing we tried |
| [6](#6-browsers-opened-before-the-vpn) | Why does restarting the browser help? | It ends connections that bypass the VPN |
| [7](#7-playback) | Can a video be stopped after it has started? | Yes, if the new address refuses the profile |
| [8](#8-ipv6) | Is IPv6 checked, and can it leak? | Yes to both |

## Method

**Signed in.** Before showing a title, Netflix's website queries its backend for the title's availability. We sent the same query
from the signed-in page, for two titles chosen to separate three situations:

| | *Breaking Bad*, licensed in Japan and at home | *Attack on Titan*, licensed in Japan but not at home |
|---|---|---|
| **Accepted:** full Japanese catalogue | available | available |
| **Refused:** worldwide titles only | unavailable | unavailable |
| **Bypassed:** Netflix sees the home address | available | unavailable |

We first compared the query with what Firefox actually displayed on three servers. They agreed each time.

**Without an account.** We read the availability stated on Netflix's public page for a title.

## 1. Profiles and addresses

*Why does the same account work on some servers only, and there for some profiles only?*

We used one browser and one session. At each address we connected, selected a profile, sent the query three times, and moved on to
the next profile. The order of profiles varied between addresses. A few seconds later, we queried every profile once more. We covered
21 Japanese addresses in the afternoon and 13 more in five countries in the evening.

![For each of 34 addresses, whether it accepted profiles A, B and C. 13 accepted all three, 11 refused only C, 6 refused A and C, 4 refused B and C.](../images/profiles.svg)

Addresses that accepted each profile:

| Address belongs to | Profile A | Profile B | Profile C |
|---|---|---|---|
| SoftEther, the VPN operator (Japan) | 6 of 6 | 2 of 6 | 0 of 6 |
| ISPs in Japan | 16 of 18 | 18 of 18 | 9 of 18 |
| ISPs in South Korea | 3 of 7 | 7 of 7 | 1 of 7 |
| ISPs in Thailand, Mexico and France | 3 of 3 | 3 of 3 | 3 of 3 |
| **All 34** | **28** | **30** | **13** |

Six more ISP addresses in Japan were tested with only some of the profiles, so they are left out of the table and the chart. All
accepted C, and one of them (IIJ 1) was also tested with A, which it accepted. Including them, C was accepted at 19 of 34 *ISP*
addresses. That this total is also 34 is a coincidence.

We created profile D during the test and deleted it afterwards. Two addresses accepted it and one refused it.

**Did the profiles change, or do the addresses differ?** In the afternoon, every address had accepted A. In the evening, six new
addresses refused it while accepting B. To find out which had changed, we returned to five of the afternoon's addresses:

| Address | A | B | C |
|---|---|---|---|
| SoftEther .234 and .238 | accepted, as before | refused, as before | refused, as before |
| Three volunteers (SoftBank, OCN, OPTAGE) | accepted, as before | accepted, as before | accepted, as before |

The profiles were treated exactly as before, so the difference lies in the addresses.

**Result:** the verdict depends on the combination of address and profile. We saw the same behaviour in South Korea. Thailand,
Mexico and France, with one address each, show only that acceptance is possible there, not how common it is.

## 2. The first answer

*Does the answer change over time?*

It did in the following cases, each the first visit of a profile to an address:

| Address | Profile | Queries within about 2 seconds | A few seconds later |
|---|---|---|---|
| SoftEther .238 | D | **yes**, no, no | no |
| SoftEther .239 | B | **yes**, no, no | no |
| SoftEther .240 | B | **yes**, no, no | no |
| SoftEther .240 | C | **yes**, no, no | no |
| SoftEther .244 | C | **yes**, no, no | no |
| SoftBank 1 | C | **yes**, no, no | no |
| Korea 1 | A | **yes** (one query) | no |
| Korea 3 | A | **yes** (one query) | no |

After visiting other servers, we returned to SoftEther .238 and .240 and to SoftBank 1. This time the first answer was already
"no". At SoftEther .236, we queried four profiles every 12 seconds for almost three minutes, and nothing changed. While signed in,
we never saw a "no" become a "yes".

**Result:** a first "yes" can be wrong. After a few seconds, the answer is stable.

## 3. Visitors without an account

*Can a server be tested without an account?*

At each address, we simulated 12 new visitors without cookies and sent three queries for each. Two addresses show how far the
result can be from what members get:

| Address | Visitors accepted | Profile A | Profile B | Profile C |
|---|---|---|---|---|
| ICC 1 | 0 of 12 | accepted | accepted | refused |
| SoftEther .234 | 12 of 12 | accepted | refused | refused |

The visitors' result also changes over time: three SoftEther addresses that had refused visitors accepted them some hours later.

**Result:** without an account, all visitors at an address got the same answer, so clearing cookies gains nothing. That answer
doesn't predict what a member gets, in either direction.

## 4. Public proxy lists

*Do free lists reveal in advance which addresses are refused?*

We looked the addresses up at [ip-api.com](https://ip-api.com), which flags known proxies. For the first 10 ISP addresses, the list
looked perfect: every refused address was flagged. We then used the flag to predict the next
addresses, and the predictions failed.

| ISP addresses | Accepted profile C |
|---|---|
| Not flagged as a proxy | 9 of 12 |
| Flagged as a proxy | 7 of 14 |

This covers the 26 ISP addresses that we could still look up afterwards.

**Result:** a weak predictor at best. A difference this large would often arise by chance (Fisher's exact test, two-sided:
p = 0.25).

## 5. Name servers and language

*Does Netflix take the country from anything but the address?*

We sent these requests through a Japanese address, without an account:

| Request | Country Netflix assigned |
|---|---|
| Unmodified | Japan |
| Browser language set to English | Japan (page in English) |
| Browser language set to Japanese | Japan (page in Japanese) |
| Sent directly to three of Netflix's American servers, as if a DNS server had returned them | Japan |

The reverse held as well: without the VPN, requesting Japanese still gave the home country.

**Result:** of the factors we tested, only the address sets the country.

## 6. Browsers opened before the VPN

*Is it worth closing the browser, and why does restarting the computer help?*

Fresh copies of Chrome and Firefox opened Netflix, and only then did we connect the VPN. "Busy" pages sent a request every second, as
during browsing; "idle" pages sent none. The table shows the country Netflix saw:

| | Chrome | Firefox |
|---|---|---|
| Busy page, left open | Japan after 2 to 10 seconds | **still home** |
| Busy page, refreshed | Japan | **still home** |
| New tab | Japan | **still home** |
| Browser restarted | Japan | Japan |
| Idle page | Japan | Japan |

Two plain network connections without a browser behaved the same way: those opened before the VPN kept the home address, while new
ones used the VPN's.

### HTTP/3 looks like a leak, but isn't

On a website that uses HTTP/3 (Cloudflare), both browsers showed the home address until they were restarted. To see which way the
traffic really went, we blocked everything outside the VPN, then switched the VPN off:

| | Existing HTTP/3 connection |
|---|---|
| VPN on | Works; website reports the home address |
| VPN on, all other traffic blocked | Works; website reports the home address |
| VPN off, all other traffic blocked | **Dead** |

So the traffic was already going through the VPN. The website simply kept reporting the address from the start of the connection.

### Closing old connections without closing the browser

A program with administrator rights can end every connection from before the VPN, which forces the browser to open new ones. We
tried this on a single server with the browser left open:

| | Chrome | Firefox |
|---|---|---|
| Old connections closed, busy page | Japan after 5 seconds | No answer, then Japan after 73 seconds |
| Old connections closed, idle page | not tested | No answer, then Japan after 76 seconds |
| Nothing closed, busy page | not repeated here | No answer during the 73 seconds we watched |

Once its old connections were closed, Firefox never showed the home country again, but it took over a minute to recover. As the last
row shows, closing the connections isn't what causes this delay. Firefox's log does explain it:

1. While the VPN was still connecting, Firefox looked up Netflix's name, and the lookup was lost.
2. After 12 seconds, the lookup failed.
3. Firefox then remembered "unknown host" for another 60 seconds.

The lookup was lost because of OpenVPN on Windows. It blocks the usual DNS servers immediately, but by default waits 5 seconds
before sending traffic through the VPN. In between, no DNS server can be reached. The option `route-delay 0 30` shortens the wait to
what is needed:

| Firefox left open | First answer |
|---|---|
| Default delay | Japan after 76 seconds |
| `route-delay 0 30` | Japan after 2 seconds |

These are single runs, so treat the times as approximate. We then used the option with 14 servers in five countries, and all of them
connected at the first attempt.

**Result:** close the browser, connect, wait a moment, and open it again. That avoids both the old connections and the delay.

## 7. Playback

*Can a video be stopped after it has started?*

We played real videos in Chrome, signed in, and changed the VPN server while they ran. Every 4 to 5 seconds, we recorded the
position, the amount of video buffered, and any error. Changing servers takes 2 to 3 seconds, during which the computer uses its
real address.

![Seven playback runs. Licensed titles kept playing on accepted addresses and stopped within seconds on refused ones. A Netflix original kept playing on refused addresses.](../images/playback.svg)

**Changing the address during playback.** "Accepted" and "refused" refer to the profile in that row:

| Title | Profile | Addresses, in order | Outcome |
|---|---|---|---|
| *Breaking Bad* | C | one accepted address throughout | Played for 9 minutes and into the next episode |
| *Breaking Bad* | A | accepted → real address → another accepted one | Played on |
| Netflix's own test title | C | refused → refused (both SoftEther) | Played on |
| *Breaking Bad* | C | accepted → refused (SoftEther) | **Stopped, M7037-1111-420,** with 27 seconds still buffered |
| *Breaking Bad* | C | accepted → refused (volunteer) | **Stopped, M7037-1111-420** |
| *Attack on Titan* | A | accepted → refused (volunteer) | **Stopped, M7037-1111-420** |
| *Attack on Titan* | A | accepted → VPN switched off | Played its buffer, then loaded forever without a message |

In the last run, the video had already stopped buffering ahead before we switched the VPN off, possibly because the VPN was too slow.
It therefore says little about how Netflix treats this case.

**Starting a video:**

| Title | Profile | Address | Outcome |
|---|---|---|---|
| *Breaking Bad* | C | refused | Doesn't start: "isn't available in your country", UI3003 |
| *Attack on Titan* | A | home, without a VPN | Doesn't start: the same message, UI3003 |
| Netflix's own test title | C | refused | Plays in full HD |
| *Breaking Bad* | B | accepted, South Korea | Plays |

- **Being stopped had no lasting effect.** Immediately afterwards, C was accepted again at the previous address.
- **The video came from servers near the VPN address:** from Osaka for Japan, and from inside an ISP's network for South Korea.

**Result:** Netflix also checks the address during playback. What counts is whether the *new* address refuses the profile, not the
fact that it changed.

## 8. IPv6

*Does Netflix check IPv6 differently, and does it see past a VPN that carries only IPv4?*

We have no IPv6 at home, so we split the question into two tests.

**How Netflix treats IPv6 addresses.** We queried it through the Tor network, some of whose exits have real IPv6 addresses. We
used no account, and one title that is licensed in most countries:

| | Exits | Netflix's country matches Tor's location data | Title available |
|---|---|---|---|
| IPv6 | 12 | 10 | 0 of 12 |
| IPv4 | 12 | 11 | 0 of 12 |

**What bypasses the VPN.** On the test computer, we built a small IPv6 network with a server that replies with the address it
sees. We then connected a VPN that carries only IPv4. The table shows what the server saw:

| VPN app | Connection opened before the VPN | New connection |
|---|---|---|
| No leak protection | **real IPv6 address** | **real IPv6 address** |
| Leak protection | **real IPv6 address** | blocked |
| Leak protection, old connections closed | blocked | blocked |

After disconnecting the VPN, IPv6 worked again every time.

**Result:** Netflix locates and refuses IPv6 addresses as it does IPv4 addresses. A VPN must block or carry IPv6, and connections
from before the VPN must be ended. We couldn't test Netflix itself over a leaking home connection.

## The data

[data/members.csv](../data/members.csv) has one row per address. An empty cell means not tested or not recorded.

| Column | Meaning |
|---|---|
| `address` | Provider and number, or the last part of the address for SoftEther's own servers |
| `country`, `network` | Where the address is, and whose network it is in |
| `kind` | `vpn`: belongs to the VPN operator; `internet provider`: belongs to an ISP |
| `on_public_proxy_list` | Whether ip-api.com flags it as a proxy ([test 4](#4-public-proxy-lists)) |
| `visitor` | Whether visitors without an account were accepted ([test 3](#3-visitors-without-an-account)) |
| `profile_a` to `profile_d` | Whether the address accepted that profile, after the answer had settled |

To redraw the charts from it, run `python tools/charts.py`. The playback runs are listed in the script itself.

## Limits

- **Narrow sample.** One account, one plan, four profiles, one day and one VPN network. Of the 40 addresses, 37 were in Japan or South
  Korea.
- **Single playback runs,** all in Chrome. Because we recorded every 4 to 5 seconds, stopping times are ranges.
- **No long sessions.** The longest run was 9 minutes, so we would have missed a check that comes only rarely.
- **A snapshot.** Volunteers' addresses change. This is not a list of good servers.
- **Earlier use.** Some addresses had already been used with profile C that day, which may be why they answered it "no" at once.
