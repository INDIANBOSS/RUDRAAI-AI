
#!/usr/bin/env python3
"""Build a human-review smartphone research digest from Google News RSS."""

from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from pathlib import Path
import xml.etree.ElementTree as ET
import html

QUERIES = [
    "smartphone launch UAE",
    "new smartphone launch global",
    "smartphone price UAE AED",
]

OUT = Path("reports/smartphone-research.md")


def fetch(query):
    url = "https://news.google.com/rss/search?" + urlencode({
        "q": query,
        "hl": "en",
        "gl": "AE",
        "ceid": "AE:en",
    })

    request = Request(
        url,
        headers={"User-Agent": "RUDRAAI-ResearchBot/1.0"}
    )

    with urlopen(request, timeout=25) as response:
        root = ET.fromstring(response.read())

    rows = []

    for item in root.findall("./channel/item")[:10]:
        title = html.unescape(item.findtext("title", "Untitled"))
        link = item.findtext("link", "")
        source = item.findtext("source", "Unknown source")
        pub = item.findtext("pubDate", "")

        try:
            pub = parsedate_to_datetime(pub).strftime(
                "%Y-%m-%d %H:%M UTC"
            )
        except Exception:
            pub = pub or "Date unavailable"

        rows.append((title, link, source, pub))

    return rows


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# RUDRAAI Smartphone Intelligence Digest",
        "",
        f"Generated: {datetime.now(timezone.utc):%Y-%m-%d %H:%M UTC}",
        "",
        "> Research leads only. Verify every claim with the linked publisher",
        "> and official manufacturer or UAE retailer before using it.",
        "> No article is published automatically.",
    ]

    total = 0

    for query in QUERIES:
        lines += ["", f"## {query}", ""]

        try:
            items = fetch(query)

            if not items:
                lines.append("_No items returned for this query._")

            for title, link, source, pub in items:
                lines.append(
                    f"- **[{title}]({link})** — {source} · {pub}"
                )
                total += 1

        except Exception as exc:
            lines.append(
                f"_Feed unavailable: {type(exc).__name__}: {exc}_"
            )

    lines += ["", f"**Total research leads:** {total}", ""]

    OUT.write_text("\n".join(lines), encoding="utf-8")

    print(f"Wrote {OUT} with {total} research leads")


if __name__ == "__main__":
    main()
