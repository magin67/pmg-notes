"""Check actual HTML, including redirects. No HTTP requests."""
from pathlib import Path
import posixpath as pos
import re
from urllib.parse import unquote, urljoin, urlsplit

from lxml import etree, html
import yaml

from .execution import ROOT


def check_site(directory):
    base = Path(directory)
    config = yaml.safe_load((ROOT / "quartz.config.yaml").read_text(encoding="utf-8"))
    host = urlsplit("https://" + config["configuration"]["baseUrl"].strip("/") + "/")
    files = {f.relative_to(base).as_posix() for f in base.rglob("*") if f.is_file()}
    if "index.html" not in files:
        yield "ERROR", "Missing site homepage"
        return
    anchors, links, redirects = {}, [], {}
    for name in sorted(f for f in files if f.endswith(".html")):
        try:
            doc = html.fromstring((base / name).read_bytes(), parser=html.HTMLParser(encoding="utf-8"))
        except (ValueError, etree.ParserError) as exc:
            yield "ERROR", f"{name}: {exc}"
            continue
        anchors[name] = set(doc.xpath("//*[@id]/@id"))
        for target in doc.xpath("//meta[@http-equiv='refresh']/@content"):
            match = re.search(r"url=(.+)", target, re.I)
            if match:
                links.append((name, match[1], True))
        for target in doc.xpath("//a/@href | //img/@src"):
            links.append((name, target, False))
        for article in doc.xpath("//article"):
            if article.xpath('.//*[@class="katex-error" or @mathcolor="#cc0000" '
                             'or contains(@style,"color:#cc0000")]'):
                yield "ERROR", f"{name}: KaTeX error"
            for node in article.xpath(".//pre | .//code | .//script | .//style | .//span[@class='katex']"):
                node.drop_tree()
            for match in re.finditer(r"\[\[.{1,300}?\]\]", article.text_content()):
                yield "ERROR", f"{name}: literal wikilink {match[0][:130]}"
    checked = 0
    for name, raw, redirect in links:
        url = urlsplit(urljoin(host.geturl() + name, raw))
        if url.netloc != host.netloc or url.scheme not in {"http", "https"}:
            continue
        path = unquote(url.path)
        if path == host.path.rstrip("/"):
            path = host.path
        if not path.startswith(host.path):
            yield "ERROR", f"{name}: link outside base URL {raw}"
            continue
        path = path[len(host.path):]
        candidates = [path, path + ".html", pos.join(path, "index.html")]
        target = next((f for f in candidates if f in files), None)
        if not target:
            yield "ERROR", f"{name}: missing {raw}"
            continue
        if redirect:
            redirects[name] = target
        if url.fragment and target in anchors and unquote(url.fragment) not in anchors[target]:
            yield "ERROR", f"{name}: missing anchor {raw}"
        checked += 1
    for start in redirects:
        path, seen = start, set()
        while path in redirects:
            if path in seen:
                yield "ERROR", f"{start}: redirect loop"
                break
            seen.add(path)
            path = redirects[path]
    yield "OK", f"HTML {len(anchors)}, internal URLs {checked}, redirects {len(redirects)}"
