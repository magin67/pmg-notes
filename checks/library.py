"""Index the vault once. Resolve wikilinks using the source path, not the current OS."""
from collections import Counter, defaultdict
from dataclasses import dataclass
import datetime
from pathlib import Path
import posixpath as pos
import re
from urllib.parse import unquote
import yaml

from .execution import ROOT, SKIP

FRONT = re.compile(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", re.S)
FENCE = re.compile(r"(?ms)^[ \t]*(\x60{3,}|~{3,})[^\n]*\n.*?^[ \t]*\1[ \t]*$|\x60[^\x60\n]*\x60")
LINK = re.compile(
    r"(!?)\[\[([^\n]*?)\]\]|(!?)\[(?:[^\[\]\n]|\[[^]\n]*\])*\]"
    r"\((<[^>\n]+>|(?:[^()\n]|\([^()\n]*\))*)\)"
)
DISPLAY = re.compile(r"\$\$(.*?)\$\$", re.S)
INLINE = re.compile(r"(?<![$\\])\$(?!\$)([^$\n]+)(?<!\\)\$(?!\$)")
HEAD = re.compile(r"^#{1,6}\s+(.+)$", re.M)
INDEX = "pmg-thematic-index"
MAP = "pmg-library-map"
HOME = "pmg-home"


class UniqueLoader(getattr(yaml, "CSafeLoader", yaml.SafeLoader)):
    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep=deep)
        if len(result) != len(node.value):
            raise yaml.YAMLError("duplicate YAML key")
        return result


def blank(match):
    return "\n" * match[0].count("\n")


def normal_math(expr):
    """Allow decimal commas and translated prose. Never evaluate TeX."""
    expr = re.sub(r"\\text\{[^{}]*\}", "@", expr)
    expr = re.sub(r"(?<=\d)\{,\}(?=\d)", ".", expr)
    return re.sub(r"\s+", "", expr)


@dataclass
class Page:
    name: str
    text: str
    meta: dict
    body: str
    source: str
    offset: int

    @classmethod
    def load(cls, name, text):
        match = FRONT.match(text)
        if not match:
            raise ValueError("missing YAML header")
        data = yaml.load(match[1], Loader=UniqueLoader)
        if not isinstance(data, dict):
            raise ValueError("expected a YAML mapping")
        body = text[match.end():]
        return cls(name, text, data, body, FENCE.sub(blank, body), match[0].count("\n"))

    @property
    def folder(self):
        return pos.dirname(self.name)

    def math(self):
        source = re.sub(r"^> ?", "", self.source, flags=re.M)
        return ([normal_math(m[1]) for m in DISPLAY.finditer(source)],
                Counter(normal_math(m[1]) for m in INLINE.finditer(source)))


class Library:
    def __init__(self, base=ROOT / "pmg-library"):
        self.base = Path(base)
        self.pages = {}
        self.issues = []
        self.keys = defaultdict(dict)
        self.aliases = {}
        self.graph = defaultdict(set)
        self.refs = defaultdict(list)
        self.files = set()
        self.by_name = defaultdict(list)
        for file in sorted(self.base.rglob("*")):
            path = file.relative_to(self.base)
            if set(path.parts) & SKIP or not file.is_file() or file.is_symlink():
                continue
            if file.suffix != ".md":
                name = path.as_posix()
            else:
                name = path.with_suffix("").as_posix()
                try:
                    page = Page.load(name, file.read_text(encoding="utf-8-sig"))
                except (ValueError, yaml.YAMLError) as exc:
                    self.error(name, str(exc))
                    continue
                self.pages[name] = page
                lang, key = page.meta.get("lang"), page.meta.get("translation_key")
                if key:
                    if lang not in ("ru", "en") or not name.startswith(str(lang) + "/"):
                        self.error(name, "lang does not match path")
                    elif lang in self.keys[key]:
                        self.error(name, f"duplicate {lang} translation_key {key}")
                    else:
                        self.keys[key][lang] = name
                elif pos.basename(name) != "index":
                    self.error(name, "missing translation_key")
                for alias in page.meta.get("aliases", []):
                    if alias in self.aliases:
                        self.error(name, f"duplicate alias {alias}")
                    self.aliases[alias] = name
            self.files.add(name)
            self.by_name[pos.basename(name)].append(name)
        self.mate = {}
        for key, names in self.keys.items():
            if set(names) != {"ru", "en"}:
                self.error(next(iter(names.values())), f"missing translation for {key}")
            else:
                ru, en = names["ru"], names["en"]
                self.mate[ru], self.mate[en] = en, ru
        self.series = {p.folder: name for name, p in self.pages.items() if p.meta.get("tags")}
        self.headings = {k: Counter(h.strip() for h in HEAD.findall(p.source))
                         for k, p in self.pages.items()}
        for name, page in self.pages.items():
            self.scan(page)

    def error(self, name, message):
        self.issues.append(("ERROR", name, message))

    def warn(self, name, message):
        self.issues.append(("REVIEW", name, message))

    def resolve(self, page, target, wiki=True):
        if not target:
            return page.name
        target = target.removesuffix(".md")
        local = pos.normpath(pos.join(page.folder, target))
        if not wiki or target.startswith("."):
            if local in self.files:
                return local
        if target.lstrip("/") in self.files:
            return target.lstrip("/")
        if wiki:
            if local in self.files:
                return local
            hits = self.by_name.get(target, [])
            if "/" in target:
                hits = [f for f in self.files if f.endswith("/" + target)]
            if len(hits) == 1:
                return hits[0]
        return self.aliases.get(target)

    def scan(self, page):
        # Protect links before stripping TeX. Some target headings contain $z$.
        source = re.sub(r"\[\[.*?\]\]|\$\$[\s\S]*?\$\$|(?<!\\)\$[^$\n]+\$",
                        lambda m: m[0] if m[0].startswith("[[") else blank(m), page.source)
        for match in LINK.finditer(source):
            wiki = match[2] is not None
            raw = match[2].replace(r"\|", "|").split("|")[0] if wiki else match[4].strip("<>")
            raw = unquote(raw.strip())
            path, _, anchor = raw.partition("#")
            line = page.offset + 1 + source.count("\n", 0, match.start())
            if re.match(r"^(?:https?:|mailto:|data:|//)", raw, re.I):
                hit = re.match(r"https://github.com/magin67/pmg-notes/(?:blob|tree)/v5/(.*)", path)
                if hit and not (self.base.parent / hit[1].split("?")[0]).exists():
                    self.refs[page.name].append((line, None, "", path))
                continue
            name = self.resolve(page, path, wiki)
            self.refs[page.name].append((line, name, anchor, raw))
            if name in self.pages:
                self.graph[page.name].add(name)

    def check_links(self, page):
        for line, target, anchor, raw in self.refs[page.name]:
            if not target:
                self.error(page.name, f"line {line}: missing or ambiguous target {raw}")
            elif anchor and self.headings.get(target, {}).get(anchor, 0) != 1:
                self.error(page.name, f"line {line}: missing or ambiguous heading {raw}")

    def check_metadata(self, page):
        m, name = page.meta, page.name
        if name not in self.mate:
            return
        for key in ("title", "description", "revision", "updated"):
            if not m.get(key):
                self.error(name, "missing " + key)
        if type(m.get("revision")) is not int or m.get("revision", 0) < 1:
            self.error(name, "expected a positive revision")
        if m.get("translation_key") in {"pmg-core-specification", "pmg-terminology"}:
            history = re.findall(r"^\|\s*(\d+)\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|", page.body, re.M)
            if not history or history[0] != (str(m.get("revision")), str(m.get("updated"))):
                self.error(name, "revision history and YAML disagree")
        for key in ("order", "folder_order"):
            if key in m and not str(m[key]).isdigit():
                self.error(name, f"invalid {key}")
        if m.get("tags") and (str(m.get("order")) != "0" or not 2 <= len(m["tags"]) <= 4):
            self.error(name, "series navigator needs order 0 and 2–4 tags")
        if m.get("status", "draft") not in {"draft", "published"}:
            self.warn(name, "unrecognized editorial status")
        try:
            if datetime.date.fromisoformat(str(m.get("date", m["updated"]))) > datetime.date.fromisoformat(str(m["updated"])):
                self.error(name, "updated precedes date")
        except (ValueError, KeyError):
            self.error(name, "invalid date")
        for i, line in enumerate(page.body.splitlines(), 1 + page.offset):
            if re.match(r"^\s*>.*\x60\x60\x60mermaid", line):
                self.error(name, f"line {i}: Mermaid in a callout")
        lines = re.sub(r"^> ?", "", page.source, flags=re.M).splitlines()
        display = False
        for i, line in enumerate(lines):
            n = page.offset + i + 1
            if line.strip() == "$$":
                neighbor = i + 1 if display else i - 1
                if 0 <= neighbor < len(lines) and lines[neighbor].strip():
                    self.warn(name, f"line {n}: missing blank line around display")
                display = not display
            elif "$$" in line or line.strip() == "$":
                self.error(name, f"line {n}: misplaced math delimiter")
            elif not display and len(re.findall(r"(?<!\\)\$", line)) % 2:
                self.error(name, f"line {n}: unmatched inline delimiter")
        if display:
            self.error(name, "unclosed display")

    def check_terminology(self, page):
        for pattern, reason in [(r"\b[Оо]стовный\b", "остовной"),
                                (r"\\longrightarrow[a-zA-Z]", "missing space after arrow"),
                                (r"\}in\{0,1\}", r"use \in\{0,1\}")]:
            for hit in re.finditer(pattern, page.source):
                line = page.offset + page.source.count("\n", 0, hit.start()) + 1
                self.error(page.name, f"line {line}: {hit[0]} → {reason}")

    def with_language_link(self, name):
        """Return a suggestion only. The caller chooses whether to save it."""
        page, other = self.pages[name], self.mate[name]
        if other in self.graph[name]:
            return page.text
        label = "English" if name.startswith("ru/") else "Русский"
        start, sep, rest = page.body.partition("\n\n")
        if not sep or start.lstrip().startswith(("#", ">", "|", "$")):
            raise ValueError(f"{name}: choose placement manually")
        return (page.text[:-len(page.body)] + start + sep +
                f"[[{other}|{label}]]\n\n" + rest)

    def check_translation(self, ru, detailed=False):
        en = self.mate[ru]
        p, q = self.pages[ru], self.pages[en]
        for key in ("folder_order", "order", "status"):
            if str(p.meta.get(key)) != str(q.meta.get(key)):
                self.error(ru, f"RU/EN {key} mismatch")
        if q.meta.get("translated_revision", q.meta.get("source_revision")) != p.meta.get("revision"):
            self.warn(ru, "missing or different source revision")
        if "source_revision" in q.meta and "translated_revision" in q.meta:
            self.warn(en, "two source revision fields")
        for a, b in ((ru, en), (en, ru)):
            if b not in self.graph[a]:
                self.warn(a, "missing language link")
        targets = {self.mate[t] for t in self.graph[ru] if t in self.mate and t != ru and t.startswith("ru/")}
        other = {t for t in self.graph[en] if t in self.mate and t != en and t.startswith("en/")}
        if targets != other:
            self.warn(ru, "different RU/EN links: " + ", ".join(sorted(targets ^ other)))
        a, b = p.math(), q.math()
        if len(a[0]) != len(b[0]):
            self.warn(ru, f"display count {len(a[0])}/{len(b[0])}")
        elif a[0] != b[0]:
            diff = [str(i) for i, (l, r) in enumerate(zip(a[0], b[0]), 1) if l != r]
            self.warn(ru, "compare display math #" + ", ".join(diff))
        if a[1] != b[1] and (detailed or sum((a[1] - b[1]).values()) + sum((b[1] - a[1]).values()) >= 8):
            self.warn(ru, f"compare inline math (RU only: {list((a[1]-b[1]).elements())[:3]}, "
                          f"EN only: {list((b[1]-a[1]).elements())[:3]})")
        for label, pattern in [("headings", r"^#{2,6} "), ("callouts", r"^> \[!"),
                               ("paragraphs", r"^(?![>#|\s$])[^ \n].{40,}$")]:
            counts = [len(re.findall(pattern, DISPLAY.sub("", pg.source), re.M)) for pg in (p, q)]
            if abs(counts[0] - counts[1]) > (0 if label != "paragraphs" or detailed else 3):
                self.warn(ru, f"{label} {counts[0]}/{counts[1]}")

    def check_navigation(self):
        for lang in ("ru", "en"):
            home, index = (self.keys[key].get(lang) for key in (HOME, INDEX))
            if not home or not index:
                self.error(lang, "missing homepage or thematic index")
                continue
            seen, todo = set(), [home]
            while todo:
                name = todo.pop()
                if name not in seen and name.startswith(lang + "/"):
                    seen.add(name)
                    todo.extend(self.graph[name])
            for name in sorted(set(self.mate) - seen):
                if name.startswith(lang + "/"):
                    self.error(name, "unreachable from language homepage")
            total = 0
            for folder, nav in self.series.items():
                if not folder.startswith(lang + "/"):
                    continue
                members = [p for p in self.pages.values() if p.folder == folder
                           and p.name != nav and p.name in self.mate]
                orders = Counter(str(p.meta.get("order")) for p in members)
                if "0" in orders or len(orders) != len(members):
                    self.error(nav, "series order collision")
                for p in members:
                    if p.name not in self.graph[nav]:
                        self.error(nav, f"missing member link {p.name}")
                count = sum(p.meta.get("translation_key") != "introductory-reading" for p in members)
                total += count
                rows = [s for s in self.pages[index].body.splitlines() if s.startswith("|") and "[[" + nav + "\\" in s]
                if nav not in self.graph[index] or len(rows) != 1 or not rows[0].endswith(f"| {count} |"):
                    self.error(nav, f"check thematic index row (expected {count} notes)")
            for key in (HOME, INDEX, MAP):
                target = self.keys[key].get(lang)
                if not target:
                    self.error(lang, f"missing {key}")
                    continue
                if not re.search(rf"\b{total} (?:содержательн|substantive)", self.pages[target].body):
                    self.warn(target, f"verify stated total ({total})")
        if "ru" in self.keys[INDEX] and "en" in self.keys[INDEX]:
            def tags(lang):
                tags = {}
                for line in self.pages[self.keys[INDEX][lang]].body.splitlines():
                    matches = re.findall(r"\[([^\]]+)\]\(https://magin67.github.io/pmg-notes/tags/", line)
                    if len(matches) == 2:
                        tags[matches[0]] = matches[1]
                return tags
            mapping = tags("ru")
            if {b: a for a, b in mapping.items()} != tags("en"):
                self.error(INDEX, "different tag dictionaries")
            for name in self.series.values():
                if name.startswith("ru/") and name in self.mate:
                    actual = self.pages[self.mate[name]].meta.get("tags", [])
                    if {mapping.get(t) for t in self.pages[name].meta["tags"]} != set(actual):
                        self.error(name, "tag translation mismatch")

    def select_series(self, arg):
        code = arg.upper().translate(str.maketrans("AOC", "АОС"))
        folders = {f for f, n in self.series.items() if arg.casefold() in
                   (pos.basename(n).casefold(), self.pages[n].meta["translation_key"].casefold())}
        for name in self.keys[MAP].values():
            page = self.pages[name]
            for i, target, _, _ in self.refs[name]:
                if target in self.pages and page.text.splitlines()[i-1].startswith("| " + code + " |"):
                    folders.add(self.pages[target].folder)
        return {name for name, p in self.pages.items() if p.folder in folders and name in self.mate}
