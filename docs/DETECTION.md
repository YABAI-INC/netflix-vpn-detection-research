# How the detection works

Netflix doesn't publish how it detects VPNs. Each claim below is therefore marked by origin: **measured** in
[our tests](TESTS.md), **reported** by a linked source, or our own **hypothesis**.

An address **accepts** a profile if that profile gets the country's full catalogue, and **refuses** it if only the titles
Netflix can show worldwide are left. "ISP" means an ordinary internet provider, as opposed to a VPN operator.

## Two separate decisions

```mermaid
flowchart LR
    R[Request] --> Q1{Which country is<br>the IP address in?}
    Q1 --> Q2{Does this address<br>accept this profile?}
    Q2 -->|yes| A[Full catalogue<br>of that country]
    Q2 -->|no| B[Only titles Netflix<br>can show worldwide]
```

**Country.** This follows from the IP address alone. Changing the browser's language made no difference, nor did sending the
request to Netflix's American servers: they still placed us in Japan (measured). To locate an address, Netflix reportedly combines
location data from ISPs with commercial databases and its own data. We know this only from search excerpts of its
[documentation for ISPs](https://openconnect.zendesk.com/hc/en-us/articles/38507843294093); we couldn't open the page itself.

**Trust.** This is the actual VPN detection, and it usually fails silently. There is no error; titles licensed country by country
are simply missing. [Netflix confirms this](https://help.netflix.com/en/node/114701): with a VPN, you may see only titles it has
worldwide rights to. The visible form is the error "You seem to be using a VPN or proxy", which Netflix
[documents as E106](https://help.netflix.com/en/node/277). We met that message only
[during playback](#netflix-checks-again-during-playback), with the code M7037-1111.

**Plans.** No plan officially supports VPNs. Netflix rules them out for ad-supported plans and live events, but for other plans
only warns of a smaller catalogue (reported). Whether the detection itself treats plans differently is unknown.

## What makes an address suspicious

- **Its owner.** All six addresses we tested from SoftEther, the project behind VPN Gate, refused profile C, our strictest test.
  Among ISP addresses, 15 of 34 did (measured).
- **Lists of known VPN addresses.** Researchers of the University of Twente followed six commercial VPNs through 2022. The
  VPNs reached streaming services either through hosting companies missing from the lists or through
  [residential connections](https://www.jvdham.nl/research/publications/2303-StrangerVPNs.pdf), and kept changing their methods
  (reported).
- **Not only VPN networks.** Since August 2021, Netflix has also
  [refused residential addresses](https://torrentfreak.com/netflix-intensifies-vpn-ban-and-targets-residential-ip-addresses-too-210811/),
  including those of customers who used no VPN (reported). That fits the 15 of 34 above.
- **Many accounts on one address.** Often named as a signal, and plausible, but we found no evidence for it (hypothesis).

## The verdict depends on the profile

This was our most surprising result, and we found no published explanation. Same browser, same account, same address, a few
seconds apart:

![For each of 34 addresses, whether it accepted profiles A, B and C. 13 accepted all three, 11 refused only C, 6 refused A and C, 4 refused B and C.](../images/profiles.svg)

Only four patterns occurred at the 34 addresses:

| Refused | Addresses | Where |
|---|---|---|
| Nobody | 13 | ISPs only |
| C | 11 | Everywhere except Thailand, Mexico and France |
| B and C | 4 | SoftEther only |
| A and C | 6 | ISPs in Japan and South Korea only |

- **There is no single ranking of trust.** Four addresses accept A and refuse B; six do the reverse. A score per profile compared
  with a threshold per address can't produce both.
- **C is always among the refused,** and no address refused all three.
- **The verdict is stable.** Five addresses revisited hours later gave every profile the same answer.
- **Browser, device, account and connection don't explain it.** They were identical for all profiles.
- **Neither does the profile's language, or its age alone.** A and B use the same language. Profile D, only a minute old, was
  accepted at one address that refused C, and refused at another.

Our hypothesis: each suspicious address refuses a certain *share* of profiles, and the more suspicious the address, the larger the
share. Which profiles fall into it differs between addresses. Whatever the mechanism, the practical advice is the same: **try
another profile.**

> **Correction.** An earlier version claimed that profiles have a fixed order of trust and that A is never refused. This held for
> the first 21 addresses. The next 13 disproved it.

Others have seen hints of this. In 2021, a customer got only originals on the TV but
[the full catalogue on a phone](https://torrentfreak.com/netflix-intensifies-vpn-ban-and-targets-residential-ip-addresses-too-210811/)
at the same address. The VPN company Surfshark says that a refusal can
[stick to a profile for 24 to 48 hours](https://support.surfshark.com/hc/en-us/articles/360011843860-How-to-fix-Netflix-streaming-issues).
We saw no such carry-over: minutes after being refused elsewhere, C was accepted at a good address.

## The first answer can be wrong

When a profile first appeared from an address that refuses it, the first query was often answered "yes" and the next, about a
second later, "no". On later visits, the "no" came immediately (measured).

This looks like an asynchronous check: Netflix lets you in while it looks up the address in the background, then stores the
result (hypothesis). In practice, seeing a licensed title proves nothing until you have reloaded the page.

## Netflix checks again during playback

Starting a video doesn't settle the matter. We changed the VPN server while videos were playing (measured):

![Seven playback runs. Licensed titles kept playing on accepted addresses and stopped within seconds on refused ones. A Netflix original kept playing on refused addresses.](../images/playback.svg)

- **The change itself is harmless.** Moving from one accepted address to another didn't interrupt the video, even with the real
  address in between.
- **The new address is what matters.** If it refuses the profile, a licensed title stops within seconds. In one run, 27 seconds
  of video were still buffered, so the player hadn't run dry: it was told to stop.
- **Netflix's own productions keep playing,** even on refused addresses.
- **On a constant, accepted address, nothing happened** in 9 minutes, including the start of the next episode.

Why, then, would a video stop when you changed nothing? Our measurements suggest two possible causes:

1. **Your address did change.** The VPN reconnected through another server, or an old connection from before the VPN ended and its
   replacement went through the VPN.
2. **The first "yes" was wrong,** as described above, and the video started before it was withdrawn. We didn't catch this
   happening during playback.

## IPv6 is no way around it

Netflix is also reachable over IPv6. We queried it without an account through exits of the Tor network, 12 over IPv6 and 12 over
IPv4. It assigned a country to every address and refused all 24 (measured). So Netflix does check IPv6 addresses, although Tor
exits are publicly listed and thus an easy case.

IPv6 is a risk, however. Many VPNs carry only IPv4. If your ISP provides IPv6 and the VPN doesn't block it, Netflix can see your
real IPv6 address, and with it your real country.

## Tests without an account mislead

Netflix's public title pages open without an account and state whether a title is available, so they are a common way to
test servers. They are wrong in both directions (measured):

- **False "works":** all six SoftEther addresses passed, yet all refused profile C, and four also refused B.
- **False "blocked":** one ISP address failed for each of 12 new visitors, yet accepted profiles A and B.

## Your browser can bypass the VPN

An established TCP connection is tied to the address it was opened from. Starting a VPN changes the route for *new*
connections, but an open browser can go on talking to Netflix **around** the VPN for as long as it reuses an old one. This is what
Firefox did:

```mermaid
sequenceDiagram
    participant B as Firefox, already open
    participant N as Netflix
    B->>N: Opens a connection from the real address
    Note over B,N: The VPN connects
    B->>N: Reuses it: Netflix sees the real address
    Note over B: Refresh or new tab
    B->>N: Reuses it: Netflix sees the real address
    Note over B: Browser restarted
    B->>N: New connection: Netflix sees the VPN address
```

- **Firefox** kept its connection for as long as we watched, even after a refresh. **Chrome** moved to the VPN within 10 seconds.
- **Idle pages** came through the VPN in both browsers, because their connections had already ended.
- **HTTP/3** is a special case. Its traffic does move into the VPN, but a website may go on reporting the address from the start
  of the connection until the browser is restarted. We saw this with Cloudflare; Netflix's website used HTTP/2 in our tests.

This also explains why restarting the computer is such a persistent tip: it ends old connections. Restarting the browser is enough.

## What probably isn't used

A web page can read your time zone, language and screen size and, if WebRTC leaks, your real address. No refusal we saw requires
any of these as an explanation:

- Profiles got different answers in the *same* browser, where all of these were identical.
- A script using a session's cookies, with no browser at all, got the same answer as Firefox on 3 of 3 servers.

This doesn't prove that Netflix never uses them, and its apps for TVs and phones may behave differently.

## Open questions

- What determines which addresses refuse a profile, and does it change over time?
- How long does Netflix remember an answer? At least a quarter of an hour, which is as long as we checked.
- How does the player learn that the address has changed?
- Are ad-supported plans treated differently?
- Do the apps for TVs and phones behave the same way?

## Sources

| Source | Used for |
|---|---|
| Netflix: [Watching through a VPN](https://help.netflix.com/en/node/114701), [VPN or proxy error](https://help.netflix.com/en/node/277), [Terms](https://help.netflix.com/legal/termsofuse) | Netflix's own statements |
| Khan and others: [Stranger VPNs](https://www.jvdham.nl/research/publications/2303-StrangerVPNs.pdf), PAM 2023 | How commercial VPNs evade the lists |
| TorrentFreak: [Netflix intensifies "VPN ban"](https://torrentfreak.com/netflix-intensifies-vpn-ban-and-targets-residential-ip-addresses-too-210811/), 2021 | Refusal of residential addresses |
| Surfshark: [Netflix streaming issues](https://support.surfshark.com/hc/en-us/articles/360011843860-How-to-fix-Netflix-streaming-issues) | Refusals that stick to a profile |
| CheckMyIP: [Netflix proxy problem](https://checkmyip.com/learn/netflix-proxy-problem) | Refusals without a VPN |
