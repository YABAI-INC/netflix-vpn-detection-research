"""Draws the images from data/members.csv: python tools/charts.py"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INK, SOFT, BAD, BLUE = "#191919", "#666666", "#dc3c3d", "#257de0"
rows = list(csv.DictReader((ROOT / "data" / "members.csv").open(encoding="utf-8")))
whole = [row for row in rows if row["profile_a"] and row["profile_b"]]


def text(x, y, words, size=13, color=INK, anchor="start", weight=400):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{words}</text>')


def save(name, width, height, title, parts):
    (ROOT / "images" / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" font-family="system-ui, Segoe UI, sans-serif">'
        f'<title>{title}</title><rect width="100%" height="100%" fill="#ffffff"/>'
        + "\n".join(parts) + "</svg>\n", encoding="utf-8", newline="\n")


def group(row):
    """The panel an address belongs to."""
    if row["kind"] == "vpn":
        return "VPN operator"
    return row["country"] if row["country"] in ("Japan", "South Korea") else "Other"


def groups():
    found = {}
    for row in whole:
        found.setdefault(group(row), []).append(row)
    return found


def mark(x, y, fine, size=18):
    """Filled: accepted. Outlined with a cross: refused. Readable without colour."""
    if fine:
        return f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="3" fill="{BLUE}"/>'
    a, b = 5.5, size - 5.5
    return (f'<rect x="{x + .75}" y="{y + .75}" width="{size - 1.5}" height="{size - 1.5}" rx="3" fill="#ffffff" '
            f'stroke="{BAD}" stroke-width="1.5"/><path d="M{x + a} {y + a}L{x + b} {y + b}M{x + b} {y + a}L{x + a} {y + b}" '
            f'stroke="{BAD}" stroke-width="1.8" stroke-linecap="round"/>')


def grid():
    """Every address as a column, every profile as a row."""
    step, gap, left, top = 21, 20, 92, 112
    parts = [text(20, 30, "Addresses refuse different sets of profiles", 16, weight=600),
             text(20, 51, f"One column per address ({len(whole)}), one row per profile", 13, SOFT),
             mark(492, 38, True), text(516, 52, "accepted: full catalogue", 13),
             mark(672, 38, False), text(696, 52, "refused: originals only", 13)]
    for n, name in enumerate("ABC"):
        parts.append(text(20, top + step * n + 14, f"Profile {name}", 13, INK, weight=600))
    x = left
    for name, members in groups().items():
        # Same pattern side by side, so that the exceptions stand out
        members.sort(key=lambda row: [row[f"profile_{p}"] == "yes" for p in "abc"])
        end = x + step * len(members) - 3
        label = {"VPN operator": "VPN operator, Japan", "Japan": "ISPs, Japan",
                 "South Korea": "ISPs, South Korea", "Other": "Other ISPs"}[name]
        parts += [text(x, 92, label, 12, SOFT), f'<path d="M{x} 100H{end}" stroke="#c2c2c2"/>']
        for row in members:
            parts += [mark(x, top + step * n, row[f"profile_{p}"] == "yes") for n, p in enumerate("abc")]
            tx, ty = x + 13, top + step * 3 + 8
            parts.append(f'<text transform="translate({tx} {ty}) rotate(-90)" font-size="11" fill="{SOFT}" '
                         f'text-anchor="end">{row["address"]}</text>')
            x += step
        x += gap
    save("profiles.svg", x + 10, top + step * 3 + 100, "Which profiles each address accepted", parts)


def bars():
    """Acceptance per profile, split by who runs the address."""
    names = {"VPN operator": "VPN operator, Japan", "Japan": "ISPs, Japan",
             "South Korea": "ISPs, South Korea", "Other": "ISPs, other countries"}
    parts = [text(20, 30, "Which profile works depends on whose address it is", 16, weight=600),
             text(20, 51, f"Share of addresses that accepted each profile, {len(whole)} addresses tested with all three", 13, SOFT)]
    left, wide, full = 92, 184, 100
    for n, name in enumerate("ABC"):
        parts.append(text(20, 118 + 32 * n, f"Profile {name}", 13, INK, weight=600))
    for k, (name, members) in enumerate(groups().items()):
        x = left + wide * k
        parts += [text(x, 84, names[name], 12, SOFT), f'<path d="M{x} 96V194" stroke="#c2c2c2"/>']
        for n, p in enumerate("abc"):
            good, y = sum(row[f"profile_{p}"] == "yes" for row in members), 103 + 32 * n
            width = full * good / len(members)
            if good:
                parts.append(f'<path d="M{x} {y}h{width - 4:.1f}a4 4 0 0 1 4 4v12a4 4 0 0 1 -4 4H{x}z" fill="{BLUE}"/>')
            parts.append(text(f"{x + width + 8:.1f}", y + 15, f"{good} of {len(members)}", 13))
    save("share.svg", left + wide * 4, 212, "Share of addresses that accepted each profile", parts)


def playback():
    """What happened to a video that was already playing when the address changed."""
    runs = [
        ("Breaking Bad", "C", ["accepted"], "played on (9 min, into next episode)", True),
        ("Breaking Bad", "A", ["accepted", "no VPN", "accepted"], "played on", True),
        ("Netflix test title", "C", ["refused", "refused"], "played on (Netflix original)", True),
        ("Breaking Bad", "C", ["accepted", "refused"], "stopped within seconds", False),
        ("Breaking Bad", "C", ["accepted", "refused"], "stopped after 3 to 7 s", False),
        ("Attack on Titan", "A", ["accepted", "refused"], "stopped after 6 to 11 s", False),
        ("Attack on Titan", "A", ["accepted", "no VPN"], "used up its buffer, then stalled", False)]
    looks = {"accepted": ("#dbe9fb", "#174f8f"), "refused": ("#fbe1e1", "#a01f20"), "no VPN": ("#ececec", "#444444")}
    parts = [text(20, 30, "A refused address stops a licensed title mid-playback", 16, weight=600),
             text(20, 51, "One row per run. Boxes show how Netflix treats each successive address for that profile", 13, SOFT)]
    parts += [text(x, 84, words, 12, SOFT) for x, words in
              ((20, "Title"), (150, "Profile"), (216, "Addresses, in order"), (512, "Outcome"))]
    parts.append('<path d="M20 93H780" stroke="#c2c2c2"/>')
    for n, (title, profile, steps, end, fine) in enumerate(runs):
        y = 104 + 36 * n
        parts += [text(20, y + 18, title), text(150, y + 18, profile)]
        for k, step in enumerate(steps):
            back, ink = looks[step]
            x = 216 + 96 * k
            parts += [f'<rect x="{x}" y="{y}" width="80" height="26" rx="4" fill="{back}"/>',
                      text(x + 40, y + 18, step, 12, ink, "middle", 600)]
            if k:
                parts.append(text(x - 8, y + 18, "→", 12, SOFT, "middle"))
        parts.append(text(512, y + 18, ("✓ " if fine else "✕ ") + end, 13, "#174f8f" if fine else "#a01f20", weight=600))
    save("playback.svg", 800, 104 + 36 * len(runs) + 8, "Changing the address while a video plays", parts)


grid()
bars()
playback()
for name in "abc":
    for kind in "vpn", "internet provider":
        found = [row[f"profile_{name}"] for row in rows if row["kind"] == kind and row[f"profile_{name}"]]
        print(name, kind, found.count("yes"), "of", len(found))
for flag in "yes", "no":
    found = [row["profile_c"] for row in rows if row["on_public_proxy_list"] == flag and row["kind"] != "vpn"]
    print("c, on a proxy list:", flag, found.count("yes"), "of", len(found))
