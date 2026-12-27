# The tests

All on 27 December 2026, on one Windows 11 computer outside Japan, with servers of [VPN Gate](https://www.vpngate.net) (OpenVPN).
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
profiles changed from address to address. A few seconds later, everybody was asked once more.

![Which profile was let in at which address](../images/profiles.svg)

| | Profile A | Profile B | Profile C |
|---|---|---|---|
| SoftEther's own addresses | 6 of 6 | 2 of 6 | 0 of 6 |
| Ordinary internet providers | 15 of 15 | 15 of 15 | 13 of 20 |

C was asked on five more addresses than the others. Profile D, created during the test and deleted afterwards, was let in at
two addresses and refused at one.

**Result:** the answer depends on the address and the profile together. The refusals are nested: A is never refused, B
sometimes, C most often.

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
| Not on the list | 7 of 9 |
| On the list | 6 of 11 |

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

**Result:** close the browser, connect, wait a moment, open it.

## Limits

- One account, four profiles, one day, one country, one VPN network. The nested pattern is clear here, but may look different
  elsewhere.
- We tested which titles are offered, not whether they play.
- Volunteers' addresses change. The table shows a moment, not a list of good servers.
- Some addresses had been used with profile C earlier the same day. This may be why it got "no" at once there.

To draw the images again: `python tools/charts.py`
