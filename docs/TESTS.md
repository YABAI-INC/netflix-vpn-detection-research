# The tests

All on 27 December 2026, on one Windows 11 computer, with servers of [VPN Gate](https://www.vpngate.net) (OpenVPN).
The addresses of volunteers' homes appear only as provider and number. The profiles are called A to D.

## How we asked

**Signed in.** Netflix's website asks its own server about a title before showing it. We asked the same question from the
signed-in page, about two titles:

| Title | At home | In Japan | Refused |
|---|---|---|---|
| Breaking Bad (licensed, in both countries) | yes | yes | **no** |
| Attack on Titan (licensed, not at home) | **no** | yes | no |

The two together tell apart "whole catalogue", "refused" and "not through the VPN at all". Before that, we had compared this
question with what Firefox really showed, on three servers. It was right each time.

**Without an account.** Netflix's public page of a title says whether it is available.

## 1. Profiles and addresses

*Question: why does the same account work on some servers only, and for some profiles only?*

One browser, one session. For each address: connect, choose a profile, ask three times, choose the next one. The order of the
profiles changed from address to address. A few seconds later, everybody was asked once more. We did this at 21 Japanese
addresses in the afternoon, and at 13 more in five countries in the evening.

![Which profile was let in at which address](../images/profiles.svg)

| | Profile A | Profile B | Profile C |
|---|---|---|---|
| SoftEther's own addresses | 6 of 6 | 2 of 6 | 0 of 6 |
| Ordinary providers, Japan | 16 of 18 | 18 of 18 | 14 of 23 |
| Ordinary providers, South Korea | 3 of 7 | 7 of 7 | 1 of 7 |
| Ordinary providers, Thailand, Mexico, France | 3 of 3 | 3 of 3 | 3 of 3 |

C was asked on five more addresses than the others, and A and C on one more (IIJ 1, both let in; it is only in the
[table](../data/members.csv)). Profile D, created during the test and deleted afterwards, was let in at
two addresses and refused at one.

**Has a profile changed, or do the addresses differ?** In the afternoon, A had been let in everywhere. In the evening it was refused
at six new addresses, where B was let in. So we went back to five addresses from the afternoon:

| Address | A | B | C |
|---|---|---|---|
| SoftEther .234 and .238 | yes, as before | no, as before | no, as before |
| Three volunteers (SoftBank, OCN, OPTAGE) | yes, as before | yes, as before | yes, as before |

Nothing had changed for the profiles. The addresses differ.

**Result:** the answer depends on the address and the profile together. Each address refuses its own selection of profiles. The
other countries work the same way. With one to three addresses each, Thailand, Mexico and France say little about how often.

## 2. The first answer

*Question: does the answer change over time?*

| Address, first visit | Profile | Questions within about 2 seconds | A few seconds later |
|---|---|---|---|
| SoftEther .238 | D | **yes**, no, no | no |
| SoftEther .239 | B | **yes**, no, no | no |
| SoftEther .240 | B | **yes**, no, no | no |
| SoftEther .240 | C | **yes**, no, no | no |
| SoftEther .244 | C | **yes**, no, no | no |
| SoftBank 1 | C | **yes**, no, no | no |
| Korea 1 | A | **yes** (asked once) | no |
| Korea 3 | A | **yes** (asked once) | no |

After visiting other servers, we went back to SoftEther .238 and .240 and SoftBank 1. Now the first answer was "no" already.
On SoftEther .236, four profiles asked every 12 seconds for almost three minutes: nothing changed. Signed in, we never
saw a "no" turn into a "yes".

**Result:** the first "yes" can be wrong. After a few seconds the answer stays.

## 3. Visitors without an account

*Question: can a server be tested without an account?*

12 new visitors (no cookies) at each address, three questions each:

| Address | Visitors let in | Profile A | Profile B | Profile C |
|---|---|---|---|---|
| ICC 1 | 0 of 12 | yes | yes | no |
| SoftEther .234 | 12 of 12 | yes | no | no |

This answer changes over time as well: three SoftEther addresses that had refused visitors let them in some hours later.

**Result:** without an account, only the address counts, and the answer can be wrong in both directions. Clearing the cookies
changes nothing here.

## 4. Public proxy lists

*Question: do free lists tell in advance which addresses are refused?*

We looked up all addresses at [ip-api.com](https://ip-api.com), which marks known proxies. After the first 10 addresses of
ordinary providers it looked perfect: whatever was refused was on the list, and nothing unlisted was refused. So we predicted
the next ones, and the prediction failed.

| Ordinary providers | Profile C let in |
|---|---|
| Not on the list | 9 of 12 |
| On the list | 7 of 14 |

This includes the later addresses, as far as we could still look them up.

**Result:** a weak hint at best. With so few addresses, the difference may be chance.

## 5. Name servers and language

*Question: does Netflix see the country in anything but the address?*

Through a Japanese address, without an account:

| Request | Country |
|---|---|
| Normal | Japan |
| Browser asks for English | Japan (English page) |
| Browser asks for Japanese | Japan (Japanese page) |
| Sent to three of Netflix's American servers, as if a name server had answered with those | Japan |

Without the VPN, asking for Japanese made no difference either: home country.

**Result:** only the address counts for the country.

## 6. Browsers that were open before the VPN

*Question: is it worth closing the browser? Why did restarting the computer help?*

Fresh copies of Chrome and Firefox opened Netflix, then the VPN connected. "Busy" pages kept asking for something every
second, as during browsing.

| | Chrome | Firefox |
|---|---|---|
| Busy page, left open | Japan after 2 to 10 seconds | **still the home country** |
| Refreshed | Japan | **still the home country** |
| New tab | Japan | **still the home country** |
| Browser closed and opened again | Japan | Japan |
| Idle page | Japan | Japan |

Two simple network connections, without a browser, showed the same: opened before the VPN, they kept the home address, while new
ones had the VPN's.

**HTTP/3.** With a website that uses it (Cloudflare), both browsers showed the home address until they were restarted. It
looked like a leak. So we blocked all traffic outside the VPN, and then switched the VPN off:

| | Old HTTP/3 connection |
|---|---|
| VPN on | Works, website reports the home address |
| VPN on, everything else blocked | Works, website reports the home address |
| VPN off, everything else blocked | **Dead** |

The traffic had been inside the VPN. The website only remembered the address from the start of the connection.

**Closing old connections for the browser.** A program with administrator rights can end every connection from before the VPN,
so that the browser has to open new ones. We tried that on the same server, with the browser left open:

| | Chrome | Firefox |
|---|---|---|
| Old connections closed, busy page | Japan after 5 seconds | No answer at first, then Japan after 73 seconds |
| Old connections closed, idle page | not tested | No answer at first, then Japan after 76 seconds |
| Nothing closed, busy page | not repeated here | No answer for the 73 seconds we watched |

Firefox never showed the home country once the old connections were closed. The wait isn't caused by closing them, as the last
row shows. Firefox's own log explains it: a lookup of Netflix's name, begun while the VPN was still connecting, was lost. It
failed after 12 seconds, and Firefox then remembers "unknown host" for 60 seconds. These are single runs, so take the seconds as
approximate. Closing the browser before connecting avoids the wait.

The cause was in OpenVPN for Windows. It blocks the usual name servers at once, but by default waits 5 seconds before it sends
anything through the VPN. In between, nobody answers. With the option `route-delay 0 30`, it only waits as long as
necessary:

| Firefox left open | First answer |
|---|---|
| Normal wait | Japan after 76 seconds |
| `route-delay 0 30` | Japan after 2 seconds |

We then connected to 14 servers in five countries with this option. All worked at once.

**Result:** close the browser, connect, wait a moment, open it.

## 7. Playing videos

*Question: can a video be stopped after it has started?*

In Chrome, signed in, with real videos. Every few seconds we noted the position, how much was loaded, and any error. Then we
changed the VPN server during the video. Changing takes 2 to 3 seconds, during which the computer uses its real address.

![What happened when the address changed while a video played](../images/playback.svg)

| Title | Profile | Addresses | What happened |
|---|---|---|---|
| Breaking Bad | C | One accepted address | Played for 9 minutes, and began the next episode |
| Breaking Bad | C | Accepted, then SoftEther | **Stopped, M7037-1111-420.** 27 more seconds were loaded |
| Breaking Bad | C | Accepted, then a volunteer that refuses C | **Stopped, M7037-1111-420** |
| Attack on Titan | A | Accepted, then a volunteer that refuses A | **Stopped, M7037-1111-420** |
| Breaking Bad | A | Accepted, real address, another accepted one | Played on |
| Attack on Titan | A | Accepted, then the VPN is switched off | Played what was loaded, then loaded forever, no message |
| Netflix's own test title | C | SoftEther, then another refused SoftEther address | Played on |

Starting a video instead:

| Title | Profile and address | What happened |
|---|---|---|
| Breaking Bad | C, refused address | Doesn't start: "isn't available in your country", UI3003 |
| Attack on Titan | A, at home without a VPN | The same message, UI3003 |
| Netflix's own test title | C, refused address | Plays in full HD |
| Breaking Bad | B, address in South Korea | Plays |

- Being caught left no mark: right afterwards, C was let in again at the accepted address.
- The video itself came from Netflix's servers near the VPN address: in Osaka for Japan, and inside a provider's network for South
  Korea.
- In the run where the VPN was switched off, the video had stopped loading ahead before that. The VPN may have been too slow.

**Result:** the address is checked during the video as well. What counts is whether the *new* address is refused for the
profile, not that it changed.

## 8. IPv6

*Question: does Netflix see through a VPN that only carries IPv4? And is IPv6 judged differently?*

**What Netflix makes of IPv6.** Our internet connection has no IPv6. So we asked through the Tor network, whose exits
include real IPv6 addresses. Without an account, one title that is licensed in most countries:

| | Exits | Netflix's country is the one in Tor's location list | Title available |
|---|---|---|---|
| IPv6 | 12 | 10 | 0 of 12 |
| IPv4 | 12 | 11 | 0 of 12 |

**What gets around a VPN.** On the test computer we built a small network with IPv6 and a server in it that answers with
the address it sees. Then the VPN (IPv4 only) connected:

| VPN app | Connection opened before the VPN | New connection |
|---|---|---|
| Without leak protection | **Real IPv6 address** | **Real IPv6 address** |
| With leak protection | **Real IPv6 address** | Blocked |
| With leak protection, and old connections closed | Blocked | Blocked |

After disconnecting, IPv6 worked again each time.

**Result:** Netflix judges IPv6 like IPv4. A VPN has to block or carry IPv6, and connections from before the VPN need to end.
We didn't try Netflix itself over a leaking home connection, as we have none with IPv6.

## Limits

- One account, one plan, four profiles, one day, one VPN network. Five countries, but most addresses were in Japan and South Korea.
- The playback tests are single runs in Chrome. Times are only as exact as the notes every 4 to 5 seconds.
- Nobody watched for hours. A check that comes only once in a long while would have been missed.
- Volunteers' addresses change. The table shows a moment, not a list of good servers.
- Some addresses had been used with profile C earlier the same day. This may be why it got "no" at once there.

To draw the images again: `python tools/charts.py`
