#!/usr/bin/env python3
"""Regenerate assets/discord-card.svg from Lanyard presence data.

The display name is rendered from pre-extracted Kalam (Discord "Journal")
glyph outlines so the card keeps the account's exact font and Prism
gradient colors, which third-party card services do not reproduce.
Only the Python standard library is used.
"""

import base64
import html
import json
import time
import urllib.request
from pathlib import Path

USER_ID = "960541228422815824"
ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "discord-card.svg"

# Kalam Bold glyph outlines for "Mashiro" (Discord font_id 16, "Journal").
NAME_PATHS = "<path d=\"M11.456 -47.68Q12.672 -47.68 16.224 -45.088Q19.776 -42.496 19.776 -41.216Q19.776 -38.976 21.247999999999998 -33.856Q22.72 -28.736 24.64 -24.576Q26.560000000000002 -26.816 31.136000000000003 -32.864Q35.712 -38.912 38.848 -42.432Q41.984 -45.952 43.519999999999996 -45.952Q45.056 -45.952 46.72 -44.224000000000004Q48.384 -42.496 48.384 -40.768Q48.384 -39.04 47.872 -36.32Q47.36 -33.6 46.751999999999995 -31.264000000000003Q46.144 -28.928 45.024 -24.896Q43.904 -20.864 43.29600000000001 -18.528Q42.688 -16.192 42.048 -13.536000000000001Q41.408 -10.88 41.056 -9.376000000000001Q40.704 -7.872 40.288 -6.24Q39.872 -4.6080000000000005 39.552 -3.744Q39.232 -2.88 38.848 -2.176Q38.144 -0.8320000000000001 36.864000000000004 -0.8320000000000001Q35.584 -0.8320000000000001 34.336 -3.36Q33.088 -5.888 33.088 -8.64Q33.088 -15.424 36.992 -26.624000000000002Q35.904 -25.216 33.856 -22.496000000000002Q31.808 -19.776 30.816000000000003 -18.528Q29.824 -17.28 28.352 -15.616Q25.728 -12.736 23.232 -12.736Q19.904 -12.736 18.496 -15.36Q17.792 -16.704 16.608 -21.408Q15.424 -26.112000000000002 14.912 -27.904Q14.08 -21.312 12.672 -15.936Q11.264 -10.56 10.815999999999999 -8.896Q10.368 -7.232 9.6 -4.864Q8.32 -0.8320000000000001 7.296 -0.8320000000000001Q6.144 -0.8320000000000001 4.128 -3.872Q2.112 -6.912 2.112 -8.64Q2.112 -10.368 5.856 -25.92Q9.6 -41.472 9.6 -45.568Q9.6 -47.68 11.456 -47.68Z\"/><path d=\"M77.184 -18.944Q78.336 -17.92 78.336 -17.088Q78.336 -16.256 77.568 -13.632000000000001Q76.8 -11.008000000000001 76.544 -9.568000000000001Q76.288 -8.128 76.128 -7.296Q75.968 -6.464 75.904 -5.984Q75.84 -5.5040000000000004 75.68 -4.800000000000001Q75.52 -4.096 75.424 -3.68Q75.328 -3.2640000000000002 75.168 -2.72Q75.00800000000001 -2.176 74.816 -1.8880000000000001Q74.624 -1.6 74.368 -1.28Q73.98400000000001 -0.768 73.08800000000001 -0.768Q72.19200000000001 -0.768 70.88 -2.56Q69.568 -4.352 68.928 -6.912Q62.912 -0.768 58.816 -0.768Q56.064 -0.768 52.864000000000004 -3.808Q49.664 -6.848 49.664 -9.888Q49.664 -12.928 52.416 -18.560000000000002Q55.168 -24.192 59.93600000000001 -28.992Q64.70400000000001 -33.792 69.376 -33.792Q72.064 -33.792 75.584 -30.656Q79.104 -27.52 79.104 -24.928Q79.104 -22.336000000000002 77.184 -18.944ZM58.56 -8.832Q61.120000000000005 -8.832 65.376 -12.32Q69.632 -15.808 70.656 -21.12Q70.72 -21.888 71.744 -22.016000000000002Q71.55199999999999 -25.664 70.528 -25.664Q67.968 -25.664 64.80000000000001 -22.336Q61.632000000000005 -19.008 59.616 -15.232Q57.6 -11.456 57.6 -9.664Q57.6 -9.152000000000001 57.760000000000005 -8.992Q57.92 -8.832 58.56 -8.832Z\"/><path d=\"M103.04 -33.728Q105.47200000000001 -33.728 107.84 -30.848Q110.208 -27.968 110.208 -25.664Q110.208 -24.128 108.864 -24.128Q108.096 -24.128 106.624 -24.736Q105.152 -25.344 103.648 -25.344Q102.144 -25.344 99.232 -24.32Q96.32000000000001 -23.296 96.32000000000001 -21.632Q96.32000000000001 -20.992 98.048 -19.776Q99.776 -18.56 101.824 -17.28Q103.872 -16.0 105.6 -13.728Q107.328 -11.456 107.328 -8.8Q107.328 -6.144 103.456 -3.456Q99.584 -0.768 94.368 -0.768Q89.152 -0.768 85.44 -3.136Q81.728 -5.5040000000000004 81.728 -8.0Q81.728 -10.496 83.776 -10.496Q84.608 -10.496 85.76 -9.856Q88.96000000000001 -8.0 93.72800000000001 -8.0Q98.49600000000001 -8.0 98.49600000000001 -9.280000000000001Q98.49600000000001 -10.56 96.672 -12.128Q94.848 -13.696 92.70400000000001 -15.04Q90.56 -16.384 88.736 -18.336Q86.912 -20.288 86.912 -22.144000000000002Q86.912 -25.6 93.184 -29.664Q99.456 -33.728 103.04 -33.728Z\"/><path d=\"M120.512 -49.024Q120.512 -51.712 122.62400000000001 -51.712Q124.352 -51.712 126.592 -48.832Q128.832 -45.952 128.832 -43.903999999999996Q128.832 -41.856 128.0 -38.144000000000005Q127.168 -34.432 126.304 -31.36Q125.44000000000001 -28.288 123.71200000000002 -22.624000000000002Q121.98400000000001 -16.96 121.34400000000001 -14.72Q125.504 -23.168 130.144 -28.48Q134.784 -33.792 137.92000000000002 -33.792Q139.904 -33.792 142.464 -30.304000000000002Q145.024 -26.816 145.024 -24.032Q145.024 -21.248 144.0 -15.936Q142.976 -10.624 140.416 -5.696000000000001Q137.856 -0.768 135.168 -0.768Q133.056 -0.768 133.056 -3.7760000000000002Q133.056 -5.952 134.336 -10.88Q136.192 -18.240000000000002 136.192 -19.840000000000003Q136.192 -21.44 135.68 -21.44Q131.96800000000002 -21.44 124.80000000000001 -9.088000000000001Q122.36800000000001 -4.864 120.73600000000002 -2.816Q119.10400000000001 -0.768 117.632 -0.768Q116.16000000000001 -0.768 114.08000000000001 -3.136Q112.0 -5.5040000000000004 112.0 -6.816000000000001Q112.0 -8.128 112.54400000000001 -10.688Q113.08800000000001 -13.248000000000001 114.208 -17.984Q115.328 -22.72 117.92 -35.168Q120.512 -47.616 120.512 -49.024Z\"/><path d=\"M161.53600000000003 -35.264Q159.68 -35.264 157.24800000000002 -37.696Q154.81600000000003 -40.128 154.81600000000003 -41.792Q154.81600000000003 -43.456 156.32000000000002 -45.216Q157.824 -46.976 159.264 -46.976Q160.704 -46.976 162.68800000000002 -43.519999999999996Q164.67200000000003 -40.064 164.67200000000003 -38.495999999999995Q164.67200000000003 -36.928 163.64800000000002 -36.096000000000004Q162.62400000000002 -35.264 161.53600000000003 -35.264ZM155.776 -33.792Q158.01600000000002 -33.792 159.776 -31.232Q161.53600000000003 -28.672 161.53600000000003 -26.304000000000002Q161.53600000000003 -25.088 159.32800000000003 -17.568Q157.12 -10.048 154.94400000000002 -3.3280000000000003Q154.17600000000002 -0.8320000000000001 151.80800000000002 -0.8320000000000001Q150.4 -0.8320000000000001 149.344 -1.888Q148.288 -2.944 148.288 -4.640000000000001Q148.288 -6.336 149.92000000000002 -13.088000000000001Q151.55200000000002 -19.84 152.41600000000003 -24.608Q153.28000000000003 -29.376 154.01600000000002 -31.584000000000003Q154.752 -33.792 155.776 -33.792Z\"/><path d=\"M168.704 -22.976 168.32 -30.208000000000002Q168.32 -33.792 170.56 -33.792Q171.84 -33.792 173.08800000000002 -32.832Q174.336 -31.872 174.976 -29.824Q177.15200000000002 -31.744 179.74400000000003 -32.928Q182.336 -34.112 184.32 -34.112Q188.99200000000002 -34.112 188.99200000000002 -31.872Q188.99200000000002 -30.72 188.57600000000002 -30.176000000000002Q188.16 -29.632 187.93599999999998 -29.376Q187.712 -29.12 187.168 -28.704Q186.624 -28.288 186.368 -28.096Q184.89600000000002 -27.136 184.256 -26.752Q181.376 -24.96 179.328 -22.432000000000002Q177.28 -19.904 176.256 -15.424Q174.528 -8.064 172.89600000000002 -4.448Q171.264 -0.8320000000000001 169.248 -0.8320000000000001Q167.232 -0.8320000000000001 166.24 -2.752Q165.248 -4.672 165.248 -6.368Q165.248 -8.064 166.49599999999998 -11.456Q167.744 -14.848 168.224 -17.312Q168.704 -19.776 168.704 -22.976Z\"/><path d=\"M204.8 -27.904Q202.048 -26.304000000000002 199.328 -21.184Q196.608 -16.064 196.608 -12.192Q196.608 -8.32 197.376 -7.296Q200.83200000000002 -8.832 203.392 -13.504000000000001Q205.952 -18.176000000000002 205.952 -22.272000000000002Q205.952 -26.368000000000002 204.8 -27.904ZM196.672 -0.768Q193.15200000000002 -0.768 190.592 -3.904Q188.032 -7.04 188.032 -11.52Q188.032 -19.52 192.99200000000002 -26.688000000000002Q197.952 -33.856 202.816 -33.856Q207.68 -33.856 211.008 -30.432000000000002Q214.336 -27.008 214.336 -22.176000000000002Q214.336 -17.344 212.032 -12.352Q209.728 -7.36 205.568 -4.064Q201.40800000000002 -0.768 196.672 -0.768Z\"/>"

STATUS_COLORS = {
    "online": "#23A55A",
    "idle": "#F0B232",
    "dnd": "#F23F43",
    "offline": "#80848E",
}
STATUS_LABELS = {
    "online": "Online",
    "idle": "Idle",
    "dnd": "Do Not Disturb",
    "offline": "Offline",
}


def fetch_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": "discord-card"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def fetch_base64(url):
    request = urllib.request.Request(url, headers={"User-Agent": "discord-card"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return base64.b64encode(response.read()).decode("ascii")


def optional_base64(url):
    try:
        return fetch_base64(url)
    except Exception:
        return None


def asset_data_uri(activity, key):
    asset = (activity.get("assets") or {}).get(key)
    if not asset:
        return None
    if asset.startswith("mp:external/"):
        # mp:external/<hash>/https/<host>/<path> wraps the original image URL.
        remainder = asset[len("mp:external/"):]
        url = "https://" + remainder.split("/https/", 1)[1]
    elif asset.startswith("spotify:"):
        url = "https://i.scdn.co/image/" + asset[len("spotify:"):]
    elif asset.isdigit() and activity.get("application_id"):
        url = (
            "https://cdn.discordapp.com/app-assets/"
            f"{activity['application_id']}/{asset}.png"
        )
    else:
        return None
    encoded = optional_base64(url)
    if not encoded:
        return None
    mime = "image/webp" if ".webp" in url else "image/png"
    return f"data:{mime};base64,{encoded}"


def format_duration(seconds):
    seconds = max(int(seconds), 0)
    hours, remainder = divmod(seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"


def text_width(text, font_size=13):
    width = 0.0
    for char in text:
        if ord(char) >= 0x1100:  # CJK and other wide glyphs
            width += font_size
        elif char == " ":
            width += font_size * 0.28
        elif char in "ilj.,'!|":
            width += font_size * 0.25
        elif char in "mwMW":
            width += font_size * 0.85
        elif char.isupper():
            width += font_size * 0.68
        else:
            width += font_size * 0.52
    return width


def truncate(text, max_width, font_size=13):
    if text_width(text, font_size) <= max_width:
        return text
    while text and text_width(text + "…", font_size) > max_width:
        text = text[:-1]
    return text.rstrip() + "…"


ACTIVITY_HEADERS = {
    0: "Playing",
    1: "Streaming",
    2: "Listening to",
    3: "Watching",
    5: "Competing in",
}
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"


def activity_block(data, theme):
    """Rich-presence layout matching the Discord profile activity section."""
    activities = [a for a in data.get("activities", []) if a.get("type") != 4]
    custom = next(
        (a.get("state") for a in data.get("activities", []) if a.get("type") == 4),
        None,
    )
    if not activities:
        text = html.escape(truncate(custom or "I'm not currently doing anything!", 372))
        return 156, (
            f'<text x="24" y="130" font-family="{FONT}" font-size="10" '
            f'font-weight="700" letter-spacing="1.5" fill="{theme['header']}">ACTIVITY</text>'
            f'<text x="24" y="148" font-family="{FONT}" font-size="13" '
            f'fill="{theme['ink']}">{text}</text>'
        )

    activity = activities[0]
    name = html.escape(truncate(activity.get("name", ""), 300))
    header = html.escape(
        truncate(
            f"{ACTIVITY_HEADERS.get(activity.get('type'), 'Playing')} "
            f"{activity.get('name', '')}".upper(),
            340,
            font_size=10,
        )
    )
    large = asset_data_uri(activity, "large_image")
    small = asset_data_uri(activity, "small_image")
    images = ""
    if large:
        images += (
            f'<clipPath id="activity-large"><rect x="24" y="140" width="60" '
            f'height="60" rx="8"/></clipPath>'
            f'<image href="{large}" x="24" y="140" width="60" height="60" '
            f'clip-path="url(#activity-large)"/>'
        )
    if small:
        images += (
            f'<circle cx="78" cy="194" r="13" fill="{theme['panel']}"/>'
            f'<clipPath id="activity-small"><circle cx="78" cy="194" r="11"/></clipPath>'
            f'<image href="{small}" x="67" y="183" width="22" height="22" '
            f'clip-path="url(#activity-small)"/>'
        )
    lines = [f'<tspan font-weight="700" fill="{theme['ink']}">{name}</tspan>']
    for key in ("details", "state"):
        if activity.get(key):
            lines.append(html.escape(truncate(str(activity[key]), 300)))
    timestamps = activity.get("timestamps") or {}
    now_ms = int(time.time() * 1000)
    if timestamps.get("end") and timestamps["end"] > now_ms:
        lines.append(
            f"{format_duration((timestamps['end'] - now_ms) / 1000)} left"
        )
    elif timestamps.get("start"):
        lines.append(
            f"{format_duration((now_ms - timestamps['start']) / 1000)} elapsed"
        )
    text_x = 96 if large else 24
    tspans = "".join(
        f'<tspan x="{text_x}" dy="{0 if index == 0 else 18}">{line}</tspan>'
        for index, line in enumerate(lines)
    )
    card_height = max(216, 156 + 18 * (len(lines) - 1) + 24)
    return card_height, (
        f'<text x="24" y="130" font-family="{FONT}" font-size="10" '
        f'font-weight="700" letter-spacing="1.5" fill="{theme['header']}">{header}</text>'
        f"{images}"
        f'<text x="{text_x}" y="156" font-family="{FONT}" font-size="13" '
        f'fill="{theme['muted']}">{tspans}</text>'
    )


THEMES = {
    "dark": {
        "outer": "#1A1C1F",
        "panel": "#1A1C1F",
        "panel_opacity": "0.94",
        "border": "#FFFFFF",
        "border_opacity": "0.08",
        "ink": "#F2F3F5",
        "muted": "#B5BAC1",
        "header": "#949BA4",
        "divider": "#2E3035",
        "tag_bg": "#111214",
        "tag_ink": "#F2F3F5",
        "name_stroke": "none",
    },
    "light": {
        "outer": "#FFFFFF",
        "panel": "#FFFFFF",
        "panel_opacity": "0.94",
        "border": "#000000",
        "border_opacity": "0.08",
        "ink": "#2E3338",
        "muted": "#5C5E66",
        "header": "#6D6F78",
        "divider": "#E3E5E8",
        "tag_bg": "#E3E5E8",
        "tag_ink": "#2E3338",
        "name_stroke": "#C2185B",
    },
}


def main():
    data = fetch_json(f"https://api.lanyard.rest/v1/users/{USER_ID}")["data"]
    user = data["discord_user"]
    style = user.get("display_name_styles") or {}
    colors = [f"#{value:06X}" for value in style.get("colors", [])] or ["#FFFFFF"]
    stops = "".join(
        f'<stop offset="{index / max(len(colors) - 1, 1):.2f}" stop-color="{color}"/>'
        for index, color in enumerate(colors)
    )
    avatar = fetch_base64(
        f"https://cdn.discordapp.com/avatars/{USER_ID}/{user['avatar']}.png?size=128"
    )
    decoration = user.get("avatar_decoration_data") or {}
    decor = None
    if decoration.get("asset"):
        decor = optional_base64(
            "https://cdn.discordapp.com/avatar-decoration-presets/"
            f"{decoration['asset']}.webp?size=96"
        )
    decor_image = (
        f'<image href="data:image/webp;base64,{decor}" x="16" y="14" width="80" height="80"/>'
        if decor
        else ""
    )
    guild = user.get("primary_guild") or {}
    badge = None
    if guild.get("tag") and guild.get("badge") and guild.get("identity_guild_id"):
        badge = optional_base64(
            "https://cdn.discordapp.com/clan-badges/"
            f"{guild['identity_guild_id']}/{guild['badge']}.png?size=32"
        )
    status = data.get("discord_status", "offline")
    dot = STATUS_COLORS.get(status, STATUS_COLORS["offline"])
    status_label = STATUS_LABELS.get(status, "Offline")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    for mode, theme in THEMES.items():
        tag = ""
        if guild.get("tag") and guild.get("identity_enabled", True):
            tag_text = html.escape(guild["tag"])
            tag_width = 36 + 13 * len(guild["tag"])
            badge_image = (
                f'<image href="data:image/png;base64,{badge}" x="246" y="40" '
                f'width="16" height="16"/>'
                if badge
                else ""
            )
            tag = (
                f'<rect x="240" y="36" width="{tag_width}" height="24" rx="6" '
                f'fill="{theme["tag_bg"]}"/>'
                f"{badge_image}"
                f'<text x="266" y="52" font-family="{FONT}" font-size="13" '
                f'font-weight="500" fill="{theme["tag_ink"]}">{tag_text}</text>'
            )
        card_height, activity = activity_block(data, theme)
        name_stroke = (
            f' stroke="{theme["name_stroke"]}" stroke-opacity="0.35" '
            f'stroke-width="1.2"'
            if theme["name_stroke"] != "none"
            else ""
        )
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="420" height="{card_height}" viewBox="0 0 420 {card_height}" role="img" aria-label="Mashiro on Discord">
  <title>Mashiro on Discord</title>
  <defs>
    <clipPath id="avatar"><circle cx="56" cy="54" r="32"/></clipPath>
  </defs>
  <rect width="420" height="{card_height}" rx="16" fill="{theme['outer']}"/>
  <rect x="12" y="12" width="396" height="{card_height - 24}" rx="12" fill="{theme['panel']}" fill-opacity="{theme['panel_opacity']}" stroke="{theme['border']}" stroke-opacity="{theme['border_opacity']}"/>
  <image href="data:image/png;base64,{avatar}" x="24" y="22" width="64" height="64" clip-path="url(#avatar)"/>
  {decor_image}
  <circle cx="80" cy="78" r="9" fill="{dot}" stroke="{theme['panel']}" stroke-width="4"/>
  <g fill="#F472B6" transform="translate(104 60) scale(0.58)">{NAME_PATHS}</g>
  {tag}
  <text x="106" y="82" font-family="{FONT}" font-size="13" fill="{theme['muted']}">{status_label}</text>
  <line x1="24" y1="110" x2="396" y2="110" stroke="{theme['divider']}" stroke-width="1"/>
  {activity}
</svg>
"""
        output = OUTPUT.with_name(f"discord-card-{mode}.svg")
        output.write_text(svg, encoding="utf-8")
        print(f"Wrote {output} ({len(svg)} bytes), status={status}")
    # Keep the unsuffixed file as the dark variant for older links.
    OUTPUT.write_text(
        OUTPUT.with_name("discord-card-dark.svg").read_text(encoding="utf-8"),
        encoding="utf-8",
    )

if __name__ == "__main__":
    main()
