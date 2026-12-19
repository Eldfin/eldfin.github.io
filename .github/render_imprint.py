"""Write the public legal notices into the deployment, outside Git history."""
from html import escape
import json
import os
from pathlib import Path
import sys

publisher = json.loads(os.environ["ELDFIN_IMPRINT"])
lines = publisher["address"]
if len(lines) < 2 or not all(isinstance(line, str) and line.strip() for line in lines):
    raise ValueError("Incomplete publisher address")
email = "eldfin.trainingreplay@gmail.com"
provider = "impressum-ohne-adresse.de"
address_lines = [
    f'c/o <a href="https://{provider}/">{provider}</a>'
    if line == f"c/o {provider}" else escape(line)
    for line in lines
]
address = "<br>".join(address_lines)
email = escape(email)
root = Path(sys.argv[1])
labels = json.loads(Path(__file__).with_name("tr-imprint-labels.json").read_bytes())
# Keep a single public address per existing notice, independent of the UI language.
localized = json.dumps(labels, ensure_ascii=False).replace("<", "\\u003c")
notice_script = """<script>
const translations = """ + localized + """;
const lang = new URLSearchParams(location.search).get("lang");
if (Object.hasOwn(translations, lang)) {
  const [title, contact, apps] = translations[lang];
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
  document.title = title + " · Eldfin";
  document.querySelector("h1").textContent = title;
  document.querySelector("#contact").textContent = contact;
  document.querySelector("header nav a").textContent = apps;
}
</script>"""

for page in (root / "essviora").rglob("index.html"):
    text = page.read_text(encoding="utf-8")
    if "<!-- eldfin-controller -->" in text:
        page.write_text(text.replace("<!-- eldfin-controller -->", escape(lines[0].split(" · ")[0])), encoding="utf-8")

for lang, path, title, contact, home in [
    ("de", "impressum", "Impressum", "Kontakt", "/"),
    ("en", "en/legal-notice", "Legal notice", "Contact", "/en/"),
]:
    directory = root / path
    directory.mkdir(parents=True, exist_ok=True)
    other_language = ('<a href="/en/legal-notice/" hreflang="en" lang="en">English</a>' if lang == "de"
                      else '<a href="/impressum/" hreflang="de" lang="de">Deutsch</a>')
    (directory / "index.html").write_text(f'''<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, noarchive"><meta name="referrer" content="no-referrer">
<meta name="color-scheme" content="dark"><meta name="theme-color" content="#0b1017">
<title>{title} · Eldfin</title>
<link rel="icon" href="/assets/eldfin.png"><link rel="stylesheet" href="/assets/site.css?v=2">
</head><body><div class="wrap">
<header><a class="brand" href="{home}"><img width="34" height="34" src="/assets/eldfin.png" alt="">Eldfin</a>
<nav><a href="{home}">Apps</a>{other_language}</nav></header>
<main class="legal"><h1>{title}</h1><address dir="ltr">{address}</address>
<p><span id="contact">{contact}</span><br><a dir="ltr" href="mailto:{email}">{email}</a></p></main>
{notice_script}
</div></body></html>
''', encoding="utf-8")
