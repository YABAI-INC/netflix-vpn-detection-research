# How the detection works

Netflix doesn't publish this. So each statement here says where it comes from: **measured** ([our tests](TESTS.md)),
**reported** (a source is linked), or **a guess**.

## Two separate questions

```mermaid
flowchart LR
    R[Request] --> Q1{Which country is<br>this IP address in?}
    Q1 --> Q2{Is the address<br>trusted, for this profile?}
    Q2 -->|yes| A[Whole catalogue of that country]
    Q2 -->|no| B[Only titles Netflix<br>may show everywhere]
```

**The country** follows the IP address alone. Neither the browser's language nor the name server that was asked changed it, and
even Netflix's American servers saw us in Japan (measured). To place an address, Netflix is said to use location data from
internet providers as well as other companies' and its own data. This is according to search excerpts of its
[documents for providers](https://openconnect.zendesk.com/hc/en-us/articles/38507843294093), which we couldn't open ourselves.

**Whether the address is trusted** is the actual VPN detection. If it isn't, there is usually no error message. The titles
licensed for single countries are just missing. Netflix [says so itself](https://help.netflix.com/en/node/114701): with a VPN
you may only see what it has worldwide rights for. An error ("You seem to be using a VPN or proxy", code E106) is the
[other form](https://help.netflix.com/en/node/277). We saw it only while a video was playing, see
[below](#it-is-checked-again-while-you-watch).

**Is there a plan that allows VPNs?** No. But Netflix makes a difference: for plans with ads and for live events it says that VPNs
aren't supported at all. For the others it only warns that you may see fewer titles.

## What makes an address suspicious

- **Who it belongs to.** All six addresses of the SoftEther project, which runs VPN Gate, refused our strictest profile. Of 34
  addresses at ordinary providers, 15 did (measured).
- **Lists of known VPN addresses.** Researchers of the University of Twente watched six commercial VPNs during
  2022. Those got past streaming services in two ways: hosting companies that aren't on the lists, and
  [connections of private homes](https://www.jvdham.nl/research/publications/2303-StrangerVPNs.pdf). They changed their
  methods all the time (reported).
- **Home addresses are not safe either.** Since August 2021, Netflix has also
  [refused addresses of ordinary providers](https://torrentfreak.com/netflix-intensifies-vpn-ban-and-targets-residential-ip-addresses-too-210811/).
  That hit customers without any VPN (reported). It fits the 15 of 34 above.
- **Many accounts on one address** is often named as a sign. It is plausible, but we found no proof (a guess).

## The profile matters

This surprised us most, and we found it explained nowhere. In the same browser, a few seconds apart:

![Which profile was let in at which address](../images/profiles.svg)

- **Each address refuses its own selection of profiles.** The VPN project's addresses let A in and mostly refused B. Six
  volunteers' addresses did the opposite. C was refused wherever anybody was.
- **At least one of the three was let in everywhere,** at all 34 addresses.
- **It stays the same.** Five addresses gave every profile the same answer again some hours later.
- **It isn't the browser, device, account or connection.** All of those were the same.
- **It isn't the language or the age of the profile.** B and A use the same language. A profile D, made a minute before, was
  let in where C was refused, and refused elsewhere.

The best explanation we have is a guess: Netflix refuses each suspicious address only for a certain share of profiles, more the
more it suspects the address. It can't simply be that some profiles are trusted more than others, as A and B changed places.
For you it means: **try another profile.**

> **Corrected.** An earlier version said that the refusals are nested, and that A is never refused. That was true for the
> first 21 addresses. The next 13 disproved it.

There are earlier signs of it. In 2021 a customer saw only originals on the TV, and
[everything on the phone](https://torrentfreak.com/netflix-intensifies-vpn-ban-and-targets-residential-ip-addresses-too-210811/),
at the same address. The VPN company Surfshark says that a refusal can
[stick to a profile for 24 to 48 hours](https://support.surfshark.com/hc/en-us/articles/360011843860-How-to-fix-Netflix-streaming-issues).
We didn't see that: profile C worked at once on a good address, minutes after refusals.

## The answer comes late, and is remembered

When a profile came from an address for the first time, the first question was often answered "yes", and the next one, about a
second later, "no". On a later visit the "no" came at once (measured). So Netflix seems to look the address up in the
background, let you in meanwhile, and keep the result (a guess). In practice: one title that appears proves nothing until you
have reloaded.

## It is checked again while you watch

A video that plays can still be stopped. We let videos play and changed the address (measured):

![What happened when the address changed while a video played](../images/playback.svg)

- **It isn't the change itself.** From one accepted address to another, even by way of the real one, the video played on.
- **It is the new address.** If it is refused for this profile, the video stops within seconds, although half a minute more
  was already loaded. So the player doesn't just run out of video: Netflix tells it to stop.
- **Netflix's own productions play on,** even at refused addresses.
- **On an accepted address nothing happened** in 9 minutes, including the start of the next episode.

So why would a video be stopped when you didn't change anything? Two reasons fit what we measured. The VPN may have reconnected
through another server, or an old connection from before the VPN has ended. Or the first "yes" was the wrong one described
above, and the video began before it was taken back. We did not catch this second case during playback.

## IPv6 is judged the same way

Netflix can also be reached over IPv6. We asked through 12 IPv6 and 12 IPv4 addresses of the Tor network, without an account
(measured). Over both, Netflix named a country for each address, and refused all of them. So IPv6 is no way around the
detection.

It is a risk, though. Many VPNs only carry IPv4. If your provider gives you IPv6 and the VPN doesn't block it, Netflix gets
your real address over IPv6, and so your real country.

## Without an account, the answer is a different one

Netflix's public title pages can be opened without an account. They say whether a title is available, and many tools test
servers this way. But it is only a rough test (measured):

- All six SoftEther addresses looked fine there, and refused profile C, four of them B as well.
- One address was refused there, for each of 12 new visitors, while profiles A and B saw everything.

## Your own computer can give you away

Windows leaves connections on the way they were opened. If the VPN starts later, an open browser can go on talking to Netflix
**around** the VPN, for as long as it keeps using the connection.

```mermaid
sequenceDiagram
    participant B as Browser, already open
    participant N as Netflix
    B->>N: Connection opened from the real address
    Note over B,N: The VPN connects
    B->>N: Same connection, still the real address
    Note over B: Refresh, new tab: same connection
    B->>N: Same connection, still the real address
    Note over B: Browser closed and opened again
    B->>N: New connection, through the VPN
```

- **Firefox** kept its connection to Netflix for as long as we watched, also after a refresh. **Chrome** moved to the VPN
  within seconds.
- **Idle pages** moved by themselves, because their connections had ended.
- **Websites with HTTP/3** are a special case. Their traffic does move into the VPN, but the website may still believe in the
  old address until the browser is restarted. Netflix's website used HTTP/2 in our tests.

This explains an old trick: when nothing helped, restarting the computer did. It ended the old connections, and so does
restarting the browser.

## What probably isn't used

A page can see your time zone, language, screen and, if WebRTC leaks, your real address. We found no refusal that needs any of
these to be explained:

- Profiles got different answers in the *same* browser, where all of this was the same.
- A script without any browser, using a session's cookies, got the same answer as Firefox on 3 of 3 servers.

That doesn't prove that Netflix never uses them, and its apps for TVs and phones may differ.

## Not known

- How a profile gets its tolerance, and whether it changes
- How long an answer is remembered (at least for the quarter of an hour that we checked)
- How the player learns that the address changed
- Whether plans with ads are treated differently
- Whether this is the same in Netflix's apps for TVs and phones

## Sources

| Source | Used for |
|---|---|
| Netflix: [Watching through a VPN](https://help.netflix.com/en/node/114701), [VPN or proxy error](https://help.netflix.com/en/node/277), [Terms](https://help.netflix.com/legal/termsofuse) | What Netflix says itself |
| Khan and others: [Stranger VPNs](https://www.jvdham.nl/research/publications/2303-StrangerVPNs.pdf), PAM 2023 | How commercial VPNs get past the lists |
| TorrentFreak: [Netflix intensifies "VPN ban"](https://torrentfreak.com/netflix-intensifies-vpn-ban-and-targets-residential-ip-addresses-too-210811/), 2021 | Refusal of home addresses |
| Surfshark: [Netflix streaming issues](https://support.surfshark.com/hc/en-us/articles/360011843860-How-to-fix-Netflix-streaming-issues) | Refusals that stick to a profile |
| CheckMyIP: [Netflix proxy problem](https://checkmyip.com/learn/netflix-proxy-problem) | Refusals without a VPN |
