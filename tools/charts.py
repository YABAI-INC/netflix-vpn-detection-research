"""Draws the images from data/members.csv: python tools/charts.py"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INK, SOFT, LINE, GOOD, BAD, BLUE = "#191919", "#666666", "#e7e7e7", "#0aac23", "#dc3c3d", "#257de0"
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


def grid():
    columns = [("profile_a", "Profile A"), ("profile_b", "Profile B"), ("profile_c", "Profile C")]
    left, wide, high, y = 176, 104, 26, 92
    parts = [text(20, 30, "Who sees the whole catalogue, by VPN address", 16, weight=600),
             text(20, 51, "Same browser and same account, a few seconds apart", 13, SOFT)]
    parts += [text(left + wide * n + wide / 2, 80, name, 13, INK, "middle", 600)
              for n, (_, name) in enumerate(columns)]
    before = ""
    for row in whole:
        group = row["kind"], row["country"] if row["country"] in ("Japan", "South Korea") else "Other countries"
        if group != before:
            before = group
            y += 18
            parts.append(text(20, y, "Addresses of the VPN project, Japan" if group[0] == "vpn" else
                              group[1] + ", ordinary internet providers", 12, SOFT))
            y += 8
        parts.append(text(20, y + 17, row["address"]))
        for n, (key, _) in enumerate(columns):
            fine = row[key] == "yes"
            x = left + wide * n
            parts.append(f'<rect x="{x + 1}" y="{y + 1}" width="{wide - 2}" height="{high - 2}" rx="4" '
                         f'fill="{GOOD if fine else BAD}"/>')
            parts.append(text(x + wide / 2, y + 17, "✓ all" if fine else "✕ refused", 12, "#ffffff",
                              "middle", 600))
        y += high
    save("profiles.svg", left + wide * 4 + 20, y + 20, "Who sees the whole catalogue, by address", parts)


def bars():
    parts = [text(20, 30, "How often each profile was let in", 16, weight=600),
             text(20, 51, f"The same {len(whole)} VPN addresses for all three, in five countries", 13, SOFT)]
    left, full = 100, 380
    for n, name in enumerate("abc"):
        good, y = sum(row[f"profile_{name}"] == "yes" for row in whole), 74 + 40 * n
        width = full * good / len(whole)
        parts += [text(20, y + 16, f"Profile {name.upper()}"),
                  f'<path d="M{left} {y}h{width - 4}a4 4 0 0 1 4 4v14a4 4 0 0 1 -4 4H{left}z" fill="{BLUE}"/>',
                  text(left + width + 10, y + 16, f"{good} of {len(whole)}", 13, INK, weight=600)]
    parts.append(f'<path d="M{left} 64V188" stroke="#c2c2c2"/>')
    save("share.svg", 580, 206, "How often each profile was let in", parts)


def playback():
    """What happened to a video that was already playing when the address changed."""
    runs = [
        ("Licensed series, profile C", ["accepted"], "played on: 9 minutes, 2 episodes", True),
        ("Licensed series, profile C", ["accepted", "refused"], "stopped within seconds", False),
        ("Licensed series, profile C", ["accepted", "refused"], "stopped after 3 to 7 seconds", False),
        ("Licensed anime, profile A", ["accepted", "refused"], "stopped after 6 to 11 seconds", False),
        ("Licensed series, profile A", ["accepted", "no VPN", "accepted"], "played on", True),
        ("Netflix's own title, profile C", ["refused", "refused"], "played on", True)]
    looks = {"accepted": ("#dff5e2", "#0b6b1b"), "refused": ("#fbe1e1", "#a01f20"), "no VPN": ("#ececec", "#444444")}
    parts = [text(20, 30, "Changing the address while a video plays", 16, weight=600),
             text(20, 51, "Boxes: how Netflix treats each address, for that profile", 13, SOFT)]
    for n, (what, steps, end, fine) in enumerate(runs):
        y = 72 + 36 * n
        parts.append(text(20, y + 18, what))
        for k, step in enumerate(steps):
            back, ink = looks[step]
            x = 226 + 96 * k
            parts += [f'<rect x="{x}" y="{y}" width="80" height="26" rx="4" fill="{back}"/>',
                      text(x + 40, y + 18, step, 12, ink, "middle", 600)]
            if k:
                parts.append(text(x - 8, y + 18, "→", 12, SOFT, "middle"))
        parts.append(text(522, y + 18, ("✓ " if fine else "✕ ") + end, 13, "#0b6b1b" if fine else "#a01f20", weight=600))
    save("playback.svg", 780, 72 + 36 * len(runs) + 12, "Changing the address while a video plays", parts)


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
