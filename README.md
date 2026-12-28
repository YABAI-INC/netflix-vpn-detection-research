# How Netflix detects VPNs

What Netflix does with a VPN connection, measured from the outside, and how to get a connection that works.
We tested 40 VPN addresses in Japan, South Korea, Thailand, Mexico and France on 27 December 2026, using four profiles of one
account in Chrome and Firefox on Windows.

**What we found**

- **The IP address is what counts.** It sets the country, and it is what Netflix distrusts. On a distrusted address, you see
  only the titles Netflix can show worldwide, mostly its own productions.
- **The verdict differs by profile.** In the same browser, seconds apart, one profile got the full catalogue while another was
  refused. We tried three profiles at each of 34 addresses, and every address accepted at least one of them.
- **Netflix checks again during playback.** Move to an address that is refused, and a licensed title stops within seconds, even
  with half a minute of video still buffered.
- **A browser opened before the VPN can bypass it.** Firefox kept using its old connection to Netflix, and with it the real
  address. Refreshing didn't help; restarting the browser did.

In these documents, an address **accepts** a profile if that profile gets the country's full catalogue, and **refuses** it if
only the worldwide titles are left.

![Addresses that accepted profiles A, B and C. VPN operator in Japan: 6, 2 and 0 of 6. ISPs in Japan: 16, 18 and 9 of 18. ISPs in South Korea: 3, 7 and 1 of 7. ISPs in other countries: 3 of 3 each.](images/share.svg)

A and B trade places: A does best on the VPN operator's own addresses, B on those of ordinary internet providers (ISPs). So no
profile is simply "more trusted" than the others. [Every address in detail](docs/DETECTION.md#the-verdict-depends-on-the-profile)

## The most reliable way to connect

Each step removes a cause of failure that we observed or that Netflix itself names.

**Before you connect**

1. **Check your plan.** No Netflix plan officially supports VPNs, but [Netflix's wording](https://help.netflix.com/en/node/114701)
   differs. It rules VPNs out for ad-supported plans and for live events. For other plans, it only warns that you may see fewer
   titles. We tested a single account, so we can't say whether plans are treated differently in practice.
2. **Pick a server on an ordinary ISP's network,** not one that belongs to a VPN company or a data centre. On VPN Gate, those are
   the volunteers' servers (`vpn…`) rather than the project's own (`public-vpn-…`).
3. **Quit the browser completely,** with all its windows. This closes the connections that would otherwise bypass the VPN.

**Connect**

4. **Start the VPN and wait about 10 seconds.** Name lookups can fail while it is still connecting, and Firefox remembers a
   failed lookup for a minute. If your ISP provides **IPv6**, turn on the VPN's leak protection: a VPN that carries only IPv4
   can leave IPv6 traffic going out from your real address.
5. **Open the browser and check the country** at [fast.com](https://fast.com) ("Show more info"). If it shows your real country,
   go back to step 3.
6. **Open Netflix and find a title that is only available in that country.** Wait a few seconds, then reload. The first answer on
   a new address can be a "yes" that becomes a "no" about a second later.

**If you are refused**

7. **Switch profiles first.** It takes seconds, and at all 34 addresses where we tried three profiles, at least one worked. No
   profile works best everywhere, so try them all.
8. **Then switch servers.** Waiting is unlikely to help: when we returned to five addresses hours later, every profile got the
   same answer as before.

**While watching**

9. **Stay on the same server.** If the VPN reconnects through a refused address, the video stops with "You seem to be using a VPN
   or proxy". Set it to reconnect to the same server only.
10. **Note what worked as a pair:** this profile on this server.

```mermaid
flowchart TD
    A[Quit the browser] --> B[Connect the VPN,<br>wait 10 seconds]
    B --> C{Open the browser:<br>fast.com shows...}
    C -->|real country| A
    C -->|VPN country| D{Open Netflix, reload:<br>full catalogue?}
    D -->|yes| E[Watch, and note<br>profile + server]
    D -->|no| F{Untried<br>profile left?}
    F -->|yes: switch to it| D
    F -->|no: change server| A
```

### What the messages mean

| You see | What it means | What to do |
|---|---|---|
| Mostly Netflix's own productions, no message | The address refuses this profile | Step 7 |
| "This title currently isn't available in your country" (**UI3003**) | The address refuses this profile, or you aren't in the country you think | Step 5, then step 7 |
| "You seem to be using a VPN or proxy" (**M7037-1111**) | During playback, you moved to an address that refuses this profile | Return to the server that worked, or step 7 |
| The video never finishes loading | Often a VPN that is too slow or has dropped | Check the connection |

No method works forever. Netflix updates its lists, and a server that works today may be refused next week.

## What matters and what doesn't

| Factor | Effect | Evidence |
|---|---|---|
| IP address | Sets the country, and whether Netflix is suspicious | Measured |
| Profile | Decides whether a suspicious address refuses *you* | Measured |
| Connections opened before the VPN | Can keep showing Netflix the real address: Firefox did until restarted, Chrome switched within 10 seconds | Measured |
| Refreshing, or opening a new tab | Doesn't replace those old connections in Firefox | Measured |
| Moving to a refused address during playback | A licensed title stops within seconds | Measured |
| Moving to another accepted address during playback | None, even with the real address in between | Measured, one run |
| IPv6 | Checked like IPv4; a leak reveals the real country | Measured, but [not as one test](docs/TESTS.md#8-ipv6) |
| Switching browsers | Helps only because the new one has no old connections | Measured |
| DNS server | None on the country | Measured |
| Browser language | Changes the page's language, not the country | Measured |
| Being on a public proxy list | A weak predictor of refusal at best | Measured, 26 addresses |
| Clearing cookies | None without an account; not tested when signed in | Partly measured |
| WebRTC, time zone, browser fingerprint | Not needed to explain any refusal we saw | Inferred |

## Read more

- [How the detection works](docs/DETECTION.md): the mechanism, as far as public sources and our tests reveal it
- [The tests](docs/TESTS.md): methods, all results, and their limits
- [data/members.csv](data/members.csv): results by address ([columns explained](docs/TESTS.md#the-data))

Netflix's [terms](https://help.netflix.com/legal/termsofuse) say that you may watch primarily within the country of your account,
and they forbid automated access. Nothing here circumvents copy protection. This is independent research, not affiliated with
Netflix or SoftEther. Text and data are under the [MIT license](LICENSE).
