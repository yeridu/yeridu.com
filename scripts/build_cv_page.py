"""
build_cv_page.py -- rebuild the website CV page (content/cv/_index.md) from the CV Word file.

WHY THIS SCRIPT EXISTS
    The CV page on yeridu.com must say exactly what the official CV (.docx) says.
    Retyping a 400-line CV by hand invites typos, so this script converts the .docx
    automatically and only adds the website's styling around the text.

HOW IT WORKS (step by step)
    1. pandoc converts the .docx to plain HTML (pandoc is installed on this computer).
    2. The script walks through that HTML paragraph by paragraph:
         - a bold, ALL-CAPS paragraph  ("CHRONOLOGY OF EDUCATION")  -> a section heading (h2)
         - a bold paragraph followed by an indented block (a job)  -> job title (h3),
           unit (italic line) and bullet list of duties
         - a bold paragraph that is not all caps ("Guest Lectures") -> sub-heading (h3)
         - every other paragraph                                   -> list item or paragraph
    3. Plain web addresses (https://doi.org/...) are turned into clickable links.
    4. The result is written to content/cv/_index.md with the site's colours.

PRIVACY DEFAULT
    The phone numbers in the .docx are NOT published (the previous website CV did not
    show a phone number either). Pass --include-phone to publish them.

USAGE (from the personal_webpage folder)
    python scripts/build_cv_page.py "C:/Users/yerid/Documents/OfficialDocs/CVs/<CV file>.docx"
"""

import argparse
import html
import re
import subprocess
from html.parser import HTMLParser

# Website colours, copied from the previous hand-written CV page so the look stays the same.
H2 = 'style="color: #c65d3b; font-size: 1.3rem; border-bottom: 2px solid #e8ebe8; padding-bottom: 8px; margin-top: 40px;"'
H3 = 'style="color: #2d3748; font-size: 1.1rem; margin-top: 24px;"'
JOB_H3 = 'style="color: #2d3748; font-size: 1rem; margin-bottom: 4px;"'
JOB_UNIT = 'style="color: #718096; font-size: 0.9rem; margin-bottom: 8px;"'
UL = 'style="color: #4a5568; line-height: 1.7; font-size: 0.95rem;"'
UL_PLAIN = 'style="color: #4a5568; line-height: 1.8; font-size: 0.95rem; list-style: none; padding-left: 0;"'
LI_PLAIN = 'style="margin-bottom: 12px;"'
P = 'style="color: #4a5568; line-height: 1.8; font-size: 0.95rem;"'
LINK = 'style="color: #4a7c59;"'

# Sections whose entries read best as full paragraphs (long references); all other
# sections are shown as lists.
PARAGRAPH_SECTIONS = {
    "PUBLICATIONS AND CREATIVE SCHOLARSHIP",
    "BOOK CHAPTERS AND PRESS (NON-PEER-REVIEWED)",
    "WORKS IN PROGRESS",
    "CONFERENCES/SCHOLARLY PRESENTATIONS",
    "RELATED PROFESSIONAL SKILLS",
    "Philosophy Snapshot",
}


class Blocks(HTMLParser):
    """Collect top-level <p> paragraphs and <blockquote> groups from pandoc's HTML.

    Each item is ("p", inner_html) or ("quote", [inner_html, ...]).
    """

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.items, self.depth_quote, self.buf, self.in_p = [], 0, [], False
        self.quote = None

    def handle_starttag(self, tag, attrs):
        if tag == "blockquote":
            self.depth_quote += 1
            self.quote = []
        elif tag == "p":
            self.in_p, self.buf = True, []
        elif self.in_p:
            self.buf.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        if tag == "blockquote":
            self.depth_quote -= 1
            self.items.append(("quote", self.quote))
            self.quote = None
        elif tag == "p":
            text = "".join(self.buf).strip()
            if self.quote is not None:
                self.quote.append(text)
            else:
                self.items.append(("p", text))
            self.in_p = False
        elif self.in_p:
            self.buf.append(f"</{tag}>")

    def handle_startendtag(self, tag, attrs):
        if self.in_p:
            self.buf.append(self.get_starttag_text())

    def handle_data(self, data):
        if self.in_p:
            self.buf.append(data)

    def handle_entityref(self, name):
        if self.in_p:
            self.buf.append(f"&{name};")

    def handle_charref(self, name):
        if self.in_p:
            self.buf.append(f"&#{name};")


def bold_only(inner):
    """Return the text if the whole paragraph is one bold run, else None."""
    m = re.fullmatch(r"<strong>(.*?)</strong>", inner, flags=re.S)
    return m.group(1).strip() if m else None


def linkify(inner):
    """Turn bare https:// addresses into links; a final full stop stays outside the link."""
    def repl(m):
        url = m.group(0)
        trail = ""
        while url and url[-1] in ".,;)":
            trail = url[-1] + trail
            url = url[:-1]
        return f'<a href="{url}" {LINK}>{url}</a>{trail}'
    return re.sub(r"https?://[^\s<]+", repl, inner)


def plain(inner):
    """Strip tags to get the visible text (used for the header lines)."""
    return html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()


def build(docx, include_phone):
    raw = subprocess.run(["pandoc", docx, "-t", "html", "--wrap=none"],
                         capture_output=True, text=True, encoding="utf-8", check=True).stdout
    parser = Blocks()
    parser.feed(raw)
    items = parser.items

    # ---- Header: everything before the first ALL-CAPS section heading -------------
    first_section = next(i for i, (kind, val) in enumerate(items)
                         if kind == "p" and bold_only(val) and bold_only(val).isupper() and i > 0)
    header = [val for kind, val in items[:first_section] if kind == "p"]
    name = plain(header[0]).title().replace("Phd", "PhD")       # "MARIO MORALES, PHD" -> "Mario Morales, PhD"
    lines = []
    for h in header[1:]:
        for piece in re.split(r"<br\s*/?>", h):
            t = plain(piece)
            if not t:
                continue
            if t.lower().startswith("phone") and not include_phone:
                continue                                         # privacy default (see docstring)
            lines.append(t)

    out = ['<div style="max-width: 900px; margin: 0 auto; padding: 40px 20px; background: #fdfdfb;">', "",
           '<div style="text-align: center; margin-bottom: 40px;">',
           f'<h1 style="font-size: 2rem; font-weight: 300; color: #c65d3b; margin-bottom: 8px;">{html.escape(name)}</h1>']
    for t in lines:
        esc = html.escape(t)
        if t.startswith("Email:"):
            addr = t.split(":", 1)[1].strip()
            esc = f'Email: <a href="mailto:{addr}" {LINK}>{html.escape(addr)}</a>'
        elif t.startswith("ORCID:"):
            oid = t.split(":", 1)[1].strip()
            esc = f'ORCID: <a href="https://orcid.org/{oid}" {LINK}>{html.escape(oid)}</a>'
        elif t.startswith("Website:"):
            site = t.split(":", 1)[1].strip()
            esc = f'Website: <a href="https://{site.removeprefix("www.")}" {LINK}>{html.escape(site)}</a>'
        out.append(f'<p style="font-size: 0.95rem; color: #718096; margin: 0 0 4px 0;">{esc}</p>')
    out += ["</div>", ""]

    # ---- Body ------------------------------------------------------------------------
    section, open_list = None, False

    def close_list():
        nonlocal open_list
        if open_list:
            out.append("</ul>")
            out.append("")
            open_list = False

    i = first_section
    while i < len(items):
        kind, val = items[i]
        nxt = items[i + 1] if i + 1 < len(items) else (None, None)
        b = bold_only(val) if kind == "p" else None
        if kind == "p" and not plain(val):
            i += 1
            continue
        if b and b.isupper():                                     # section heading
            close_list()
            section = plain(b)
            out += [f"<h2 {H2}>{b}</h2>", ""]
        elif b and nxt[0] == "quote":                             # job title + duties
            close_list()
            duties = [d for d in nxt[1] if plain(d)]
            unit = duties[0] if duties and re.fullmatch(r"<em>.*</em>", duties[0], flags=re.S) else None
            if unit:
                duties = duties[1:]
            out.append('<div style="margin-bottom: 24px;">')
            out.append(f"<h3 {JOB_H3}>{b}</h3>")
            if unit:
                out.append(f"<p {JOB_UNIT}>{unit}</p>")
            out.append(f"<ul {UL}>")
            out += [f"<li>{linkify(d)}</li>" for d in duties]
            out += ["</ul>", "</div>", ""]
            i += 1                                                # the quote was consumed
        elif b:                                                   # sub-heading (e.g. Guest Lectures)
            close_list()
            section = plain(b)
            out += [f"<h3 {H3}>{b}</h3>", ""]
        elif kind == "quote":                                     # stray indented block
            close_list()
            out += [f"<p {P}>{linkify(q)}</p>" for q in val if plain(q)]
        elif section in PARAGRAPH_SECTIONS:
            close_list()
            out += [f"<p {P}>{linkify(val)}</p>", ""]
        else:
            if not open_list:
                out.append(f"<ul {UL_PLAIN}>")
                open_list = True
            out.append(f"<li {LI_PLAIN}>{linkify(val)}</li>")
        i += 1
    close_list()

    out += ['<div style="text-align: center; margin-top: 60px; padding-top: 24px; border-top: 1px solid #e8ebe8;">',
            '<p style="color: #718096; font-size: 0.9rem;">',
            f'<a href="/" {LINK}>&larr; Back to Home</a>',
            "</p>", "</div>", "", "</div>"]
    front = ('---\ntitle: "Curriculum Vitae"\ntype: "page"\n'
             f'# Generated by scripts/build_cv_page.py from {docx.replace(chr(92), "/").split("/")[-1]}.\n'
             '# Do not edit by hand: update the .docx and run the script again.\n---\n\n')
    return front + "\n".join(out) + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("docx")
    ap.add_argument("--out", default="content/cv/_index.md")
    ap.add_argument("--include-phone", action="store_true")
    a = ap.parse_args()
    text = build(a.docx, a.include_phone)
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {a.out} ({len(text.splitlines())} lines)")
