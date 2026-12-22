# DESCRIPTION:
#  Converts CHANGES.md to the release notes PDF (Docs/VECTO_AirDrag_ReleaseNotes.pdf)
#  without pandoc/weasyprint: the Markdown is converted to HTML here (standard library
#  only, for the Markdown used in CHANGES.md) and printed to PDF by Microsoft Edge (headless).
#
# USAGE (from any folder):
#  python Docs/convert_release_notes.py [--html]
#    --html  also keep the intermediate HTML file (Docs/VECTO_AirDrag_ReleaseNotes.html)

import html
import os
import re
import subprocess
import sys
import tempfile

DOCS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(DOCS)
SRC = os.path.join(ROOT, "CHANGES.md")
CSS = os.path.join(DOCS, "includes", "md-style.css")
PDF = os.path.join(DOCS, "VECTO_AirDrag_ReleaseNotes.pdf")
EDGE = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"]

HEADER = """<div id="HEADER">
  <img style="border: 0; height: 40px;" alt="European Commission" src="{logo}">
  <p style="margin-top: 8px;">VECTO_Air_Drag_BR &ndash; adapted for Brazil by Instituto Mau&aacute; de Tecnologia,
  based on VECTO Air Drag of the European Commission.</p>
</div>"""


def inline(text):
    """Inline Markdown: code, bold, links and URLs; everything else is escaped."""
    parts = re.split(r"(`[^`]*`)", text)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) > 1:
            out.append("<code>" + html.escape(part[1:-1]) + "</code>")
            continue
        s = html.escape(part, quote=False)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)
        s = re.sub(r'(?<!href=")(https?://[^\s<)]+)', r'<a href="\1">\1</a>', s)
        out.append(s)
    return "".join(out)


def convert(md):
    lines = md.replace("\r\n", "\n").split("\n")
    out, para, stack = [], [], []  # stack: indentation of the open lists

    def close_para():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    def close_lists(level=-1):
        while stack and stack[-1] > level:
            out.append("</li></ul>")
            stack.pop()

    i = 0
    while i < len(lines):
        line = lines[i]
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        stripped = line.strip()

        # Setext headings (text followed by === or ---)
        if stripped and not stack and re.fullmatch(r"=+|-+", nxt.strip() or "x") and not re.match(r"[-*+] ", stripped):
            close_para()
            tag = "h1" if nxt.strip().startswith("=") else "h2"
            out.append(f"<{tag}>{inline(stripped)}</{tag}>")
            i += 2
            continue
        # ATX headings
        m = re.match(r"(#{1,6})\s+(.*?)\s*#*\s*$", stripped)
        if m and not line.startswith(" "):
            close_para(); close_lists()
            n = len(m.group(1))
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
            i += 1
            continue
        # Horizontal rule
        if re.fullmatch(r"-{3,}|\*{3,}", stripped):
            close_para(); close_lists()
            out.append("<hr>")
            i += 1
            continue
        # List items
        m = re.match(r"^(\s*)[-*+]\s+(.*)$", line)
        if m:
            close_para()
            indent = len(m.group(1))
            if not stack or indent > stack[-1]:
                out.append("<ul><li>")
                stack.append(indent)
            else:
                close_lists(indent)
                if stack and stack[-1] == indent:
                    out.append("</li><li>")
                else:
                    out.append("<ul><li>")
                    stack.append(indent)
            out.append(inline(m.group(2)))
            i += 1
            continue
        # Blank line
        if not stripped:
            close_para()
            # A list continues if the next non-blank line is an indented item or text
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if stack and (j >= len(lines) or not lines[j].startswith(" ")):
                close_lists()
            i += 1
            continue
        # Continuation of a list item
        if stack and line.startswith(" "):
            out.append(" " + inline(stripped))
            i += 1
            continue
        # Paragraph text
        close_lists()
        para.append(stripped)
        i += 1
    close_para(); close_lists()
    return "\n".join(out)


def main():
    with open(SRC, encoding="utf-8-sig") as f:
        body = convert(f.read())
    with open(CSS, encoding="utf-8") as f:
        css = f.read()
    logo = "file:///" + os.path.join(DOCS, "EuropeanCommission.jpg").replace("\\", "/")
    page = ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>Changelog</title>"
            f"<style>{css}\nh1 {{margin-top: 18px;}} hr {{margin: 24px 0;}}</style></head><body>"
            + HEADER.format(logo=logo) + f'<div id="CONTENT">{body}</div></body></html>')

    keep_html = "--html" in sys.argv
    html_path = (os.path.join(DOCS, "VECTO_AirDrag_ReleaseNotes.html") if keep_html
                 else os.path.join(tempfile.gettempdir(), "VECTO_AirDrag_ReleaseNotes.html"))
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(page)

    edge = next((e for e in EDGE if os.path.exists(e)), None)
    if not edge:
        sys.exit("Microsoft Edge not found: open the HTML file and print it to PDF: " + html_path)
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([edge, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={profile}", f"--print-to-pdf={PDF}",
                        "file:///" + html_path.replace("\\", "/")], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    if not keep_html:
        os.remove(html_path)
    print("Written:", PDF)


if __name__ == "__main__":
    main()
