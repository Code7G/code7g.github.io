"""Check every link and image in the site's HTML files, offline.

Run from anywhere: python tools/check_links.py
Exits with 1 if anything is broken. External links are listed, not fetched.

Checks:
- href/src that point inside the site resolve to an existing file (a folder means its index.html),
  including absolute https://code7g.github.io/ URLs and root-relative "/..." links.
- "#fragment" targets exist as an id on the target page.
- mailto: links use one of the known contact addresses.
- every <img> has an alt attribute and width/height, and its file exists.
- no page contains an em-dash (U+2014).
- each page's canonical link is its own address (a copied page keeps the old one).
- the App Store switch (APP_STORE in assets/js/site.js): each address is empty or has the right form, the
  address is nowhere else, every part about the App Store sits in a <template> for a known app, and an app
  that is on has its iPhone policy and terms, linked from its page and from both lists.
"""
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://code7g.github.io"
# Motivational Alarm keeps its own support address.
ALLOWED_MAIL = {"coder.7g@gmail.com", "contact.motivationalalarm@gmail.com"}
EM_DASH = chr(0x2014)
SCRIPT = os.path.join(ROOT, "assets", "js", "site.js")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []  # (attr, value, line)
        self.ids = set()
        self.img_problems = []
        self.canonical = None
        self.templates = []  # the app of each open <template>, innermost last
        self.store_apps = []  # (app, line) of every App Store attribute
        self.store_buttons = set()  # apps with a button on this page
        self.store_problems = []

    def handle_endtag(self, tag):
        if tag == "template" and self.templates:
            self.templates.pop()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        line = self.getpos()[0]
        if tag == "template":
            self.templates.append(a.get("data-app-store"))
        for attr in ("data-app-store", "data-app-store-off", "data-app-store-move"):
            if attr in a:
                self.store_apps.append((a[attr], line))
                if attr == "data-app-store" and tag != "template":
                    self.store_problems.append((line, "data-app-store works only on a <template>"))
        if "data-app-store-link" in a:
            if not self.templates or not self.templates[-1]:
                self.store_problems.append((line, "App Store button outside its <template>: it would always show"))
            else:
                self.store_buttons.add(self.templates[-1])
        if "apps.apple.com" in (a.get("href") or ""):
            self.store_problems.append((line, "App Store address in the page: it belongs in APP_STORE in assets/js/site.js"))
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        if "id" in a:
            self.ids.add(a["id"])
        for attr in ("href", "src"):
            if a.get(attr):
                self.links.append((attr, a[attr], line))
        if tag == "meta" and a.get("property") == "og:image":
            self.links.append(("content", a.get("content", ""), line))
        if tag == "img":
            if "alt" not in a:
                self.img_problems.append((line, "img without alt"))
            if not a.get("width") or not a.get("height"):
                self.img_problems.append((line, "img without width/height"))


def html_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for f in filenames:
            if f.endswith(".html"):
                yield os.path.normpath(os.path.join(dirpath, f))


def resolve(page_path, url):
    """Return the local file a site-internal URL points to, or None for external URLs."""
    parts = urlsplit(url)
    if parts.scheme in ("http", "https"):
        if not url.startswith(SITE):
            return None
        base = ROOT
    elif parts.scheme:
        return None
    else:
        base = ROOT if parts.path.startswith("/") else os.path.dirname(page_path)
    path = unquote(parts.path)
    if path == "":
        return page_path
    target = os.path.normpath(os.path.join(base, path.lstrip("/")))
    if path.endswith("/") or os.path.isdir(target):
        target = os.path.join(target, "index.html")
    return target


def app_store_switch():
    """The APP_STORE lines of site.js as {app: address}, plus problems with them."""
    text = open(SCRIPT, encoding="utf-8").read()
    block = re.search(r"var APP_STORE = \{\n(.*?)\n    \};", text, re.S)
    if not block:
        return {}, ["APP_STORE not found"]
    switch, problems = {}, []
    for line in block.group(1).split("\n"):
        m = re.fullmatch(r'\s*"([a-z0-9-]+)": "([^"]*)",?\s*', line)
        if not m:
            problems.append(f"APP_STORE: can't read the line {line.strip()}")
            continue
        app, address = m.groups()
        switch[app] = address
        if address and not re.fullmatch(r"https://apps\.apple\.com/app/id[0-9]+", address):
            problems.append(f"APP_STORE: {app} has {address}, expected https://apps.apple.com/app/id<number>")
    return switch, problems


def check_app_store(pages, problems):
    switch, found = app_store_switch()
    problems += [(SCRIPT, 0, msg) for msg in found]
    index = {os.path.relpath(p, ROOT).replace(os.sep, "/"): p for p in pages}
    for path, p in pages.items():
        problems += [(path, line, msg) for line, msg in p.store_problems]
        problems += [(path, line, f"'{app}' is not in APP_STORE") for app, line in p.store_apps if app not in switch]
    for app, address in switch.items():
        page = index.get(f"apps/{app}/index.html")
        for where in (page, index.get("apps/index.html")):
            if where is None or app not in pages[where].store_buttons:
                problems.append((where or SCRIPT, 0, f"no App Store button for {app}"))
        if not address or page is None:
            continue
        for kind in ("privacy", "terms"):
            legal = index.get(f"apps/{app}/{kind}/ios/index.html")
            if legal is None:
                problems.append((SCRIPT, 0, f"{app} is on, but apps/{app}/{kind}/ios/ is missing"))
                continue
            for source in (page, index[f"{kind}/index.html"], index[f"apps/{app}/{kind}/index.html"]):
                if not any(resolve(source, url) == legal for _attr, url, _line in pages[source].links):
                    problems.append((source, 0, f"no link to apps/{app}/{kind}/ios/"))
    on = [app for app, address in switch.items() if address]
    print("On the App Store: " + (", ".join(on) if on else "none (every App Store button is off)"))


def main():
    pages, problems, external = {}, [], set()
    for path in html_files():
        p = Page()
        text = open(path, encoding="utf-8").read()
        p.feed(text)
        pages[path] = p
        if EM_DASH in text:
            problems.append((path, 0, "contains an em-dash"))
        for line, msg in p.img_problems:
            problems.append((path, line, msg))
        if p.canonical and resolve(path, p.canonical) != path:
            problems.append((path, 0, f"canonical link points to another page: {p.canonical}"))

    for path, p in pages.items():
        for _attr, url, line in p.links:
            if url.startswith("mailto:"):
                addr = url[7:].split("?")[0]
                if addr not in ALLOWED_MAIL:
                    problems.append((path, line, f"unexpected mail address {addr}"))
                continue
            target = resolve(path, url)
            if target is None:
                external.add(url)
                continue
            if not target.startswith(ROOT):
                problems.append((path, line, f"{url} points outside the site"))
                continue
            if not os.path.isfile(target):
                problems.append((path, line, f"{url} -> missing {os.path.relpath(target, ROOT)}"))
                continue
            frag = urlsplit(url).fragment
            if frag and target.endswith(".html") and frag not in pages.get(target, Page()).ids:
                problems.append((path, line, f"{url}: no id '{frag}' on target page"))

    print(f"Checked {len(pages)} pages.")
    check_app_store(pages, problems)
    print(f"External links ({len(external)}, not fetched):")
    for u in sorted(external):
        print("  " + u)
    if problems:
        print(f"\n{len(problems)} problem(s):")
        for path, line, msg in problems:
            print(f"  {os.path.relpath(path, ROOT)}:{line}: {msg}")
        return 1
    print("\nNo problems found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
