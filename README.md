# How Netflix detects VPNs

What Netflix does when you connect through a VPN, what we measured, and how to get a connection that works.
Tested on 27 December 2026 with 26 Japanese VPN addresses, four profiles of one account, Chrome and Firefox on Windows.

**The short version**

- Netflix looks mainly at your **IP address**. If it distrusts the address, it shows only its own productions.
- It decides separately for each **profile**. On the same address, in the same browser, one profile saw everything and
  another was refused. Switching the profile is often enough.
- A browser that was open **before** the VPN may still be talking to Netflix from your real address. Refreshing the page
  doesn't change that. Closing the browser does.

![How often each profile was let in: A 21 of 21, B 17 of 21, C 8 of 21](images/share.svg)

## The most reliable way to connect

Do these in order. Each step removes one cause of failure that we saw or that Netflix itself names.

1. **Check your plan.** Netflix [doesn't support VPNs](https://help.netflix.com/en/node/114701) on plans with ads, or for
   live events. Nothing below changes that.
2. **Pick a server at an ordinary internet provider.** Avoid addresses that belong to a VPN company or a data centre. With VPN
   Gate, that means the volunteers' servers (`vpn…`), not the project's own (`public-vpn-…`).
3. **Close the browser completely.** All windows, not only the Netflix tab. Restarting the computer does the same, but isn't
   needed.
4. **Connect the VPN, then wait about 10 seconds.** Right after connecting, looking up names may still fail, and Firefox
   remembers such a failure for a minute. A Firefox left open can show nothing for over a minute for this reason.
5. **Open the browser and check the country** at [fast.com](https://fast.com) ("Show more info"). If it shows your real
   country, repeat from step 3.
6. **Open Netflix and look for a title that only that country has.** Then reload once after a few seconds. The first answer
   on a new address can be a "yes" that turns into a "no" a second later.
7. **Only Netflix's own productions? Switch the profile first.** It takes seconds, and was the biggest single factor in our
   tests: on every address we tried with three profiles, at least one was let in.
8. **All profiles refused? Change the server.** Coming back to the same address later gave the same answer each time, so don't
   wait for it.
9. **Remember what worked,** as a pair: this profile with this server.

```mermaid
flowchart TD
    A[Close the browser] --> B[Connect, wait 10 seconds]
    B --> C[Open the browser, check fast.com]
    C -->|real country| A
    C -->|VPN's country| D[Open Netflix, reload once]
    D -->|whole catalogue| E[Remember profile + server]
    D -->|only originals| F[Try another profile]
    F -->|whole catalogue| E
    F -->|all refused| G[Choose another server]
    G --> A
```

There is no way that always works. Netflix changes its lists, and a server that works today may not work next week.

## What does and doesn't matter

| | Effect | How sure |
|---|---|---|
| IP address | Decides the country, and whether the address is distrusted | Measured |
| Profile | Decides which distrusted addresses are refused | Measured |
| Connections from before the VPN | Netflix goes on seeing the real address | Measured |
| Refreshing, or a new tab | No help against old connections | Measured |
| Another browser | Helps only because it has no old connections | Measured |
| Which name server (DNS) answers | No effect on the country | Measured |
| Browser language | Changes the page's language, not the country | Measured |
| WebRTC, time zone, browser details | Not needed to explain any refusal we saw | Inferred |
| Being on a public proxy list | A weak hint at best | Measured, few cases |
| Clearing cookies | Often advised, made no difference without an account | Partly measured |

## Read more

- [How the detection works](docs/DETECTION.md): what is known, from public sources and our tests, and what isn't
- [The tests](docs/TESTS.md): what we did, every result, and the limits
- [data/members.csv](data/members.csv): the results as a table

Netflix's [terms](https://help.netflix.com/legal/termsofuse) say that you may watch primarily within the country of your
account, and forbid automated access. Nothing here gets around copy protection. This is independent research, not connected
with Netflix or SoftEther. The texts and data are under the [MIT license](LICENSE).
