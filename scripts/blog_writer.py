
#!/usr/bin/env python3
"""Create Hindi and English blog drafts from RUDRAAI research."""

from pathlib import Path
from datetime import datetime, timezone
import re

SOURCE = Path("reports/smartphone-research.md")
OUT = Path("reports/blog-drafts.md")


def clean_title(line):
    line = re.sub(r"^- \*\*\[", "", line)
    line = re.sub(r"\]\(.*", "", line)
    line = re.sub(r"\*\*.*", "", line)
    return line.strip()


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)

    if not SOURCE.exists():
        OUT.write_text(
            "# RUDRAAI Blog Drafts\n\n"
            "Research report not found. Run Smartphone Research first.\n",
            encoding="utf-8",
        )
        print("Research report not found.")
        return

    lines = SOURCE.read_text(encoding="utf-8").splitlines()

    headlines = []
    for line in lines:
        if line.startswith("- **["):
            title = clean_title(line)
            if title:
                headlines.append(title)

    output = [
        "# RUDRAAI AI Blog Writer",
        "",
        f"Generated: {datetime.now(timezone.utc):%Y-%m-%d %H:%M UTC}",
        "",
        "> These are draft templates based on research headlines.",
        "> Verify facts with original sources before publishing.",
        "> No content is published automatically.",
    ]

    if not headlines:
        output += ["", "No research headlines found."]
    else:
        for number, headline in enumerate(headlines, start=1):
            output += [
                "",
                "---",
                "",
                f"## Blog {number}: {headline}",
                "",
                "### SEO Title",
                headline[:65],
                "",
                "### English Draft",
                "",
                f"# {headline}",
                "",
                "Smartphone technology continues to evolve. "
                "This research headline highlights a topic worth following.",
                "",
                "Before publishing, add verified details from the original "
                "publisher and official manufacturer sources.",
                "",
                "### Hindi Draft",
                "",
                f"# {headline}",
                "",
                "स्मार्टफोन टेक्नोलॉजी लगातार विकसित हो रही है। "
                "यह रिसर्च हेडलाइन एक ऐसे विषय की ओर ध्यान दिलाती है "
                "जिसकी जानकारी आगे जाँची जा सकती है।",
                "",
                "प्रकाशित करने से पहले मूल समाचार और आधिकारिक निर्माता "
                "की वेबसाइट से पूरी जानकारी सत्यापित करें।",
                "",
                "### SEO Description",
                "Read the latest smartphone research and verify details "
                "with official sources before making a decision.",
                "",
                "### Source verification",
                "- Original news link: Add and verify the source link.",
                "- Official manufacturer information: To be checked.",
                "- UAE price in AED: To be checked if relevant.",
                "",
                "**Status: Draft — Human review required.**",
            ]

    OUT.write_text("\n".join(output) + "\n", encoding="utf-8")
    print(f"Created {OUT} with {len(headlines)} drafts.")


if __name__ == "__main__":
    main()
