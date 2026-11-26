#!/usr/bin/env python3
"""Сборка учебника: Markdown (src/chapters) -> HTML -> PDF (Chromium/Playwright).
Двухпроходная сборка: 1) рендер, 2) номера страниц в оглавлении и алфавитный указатель.
Запуск: python3 src/build.py
"""
import re, os, glob, json, html, subprocess, sys
import markdown
from pypdf import PdfReader

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(ROOT), "Amazon_FBA_Masterclass_UAE_USA.pdf")
HTML = os.path.join(ROOT, "book.html")
DATE = "26 ноября 2026"

def slug_factory():
    seen = {}
    def slugify(value, sep):
        s = re.sub(r"[^\w\s-]", "", value, flags=re.U).strip().lower()
        s = re.sub(r"[\s_]+", "-", s)[:60] or "sec"
        n = seen.get(s, 0); seen[s] = n + 1
        return s if n == 0 else f"{s}-{n}"
    return slugify

SHOT_RE = re.compile(r"^@shot\s+(.+)$", re.M)

def render_shot(m):
    parts = [p.strip() for p in m.group(1).split("|")]
    img, cap, src = parts[0], parts[1], parts[2]
    marks = parts[3] if len(parts) > 3 else ""
    overlay = []
    for mk in filter(None, [x.strip() for x in marks.split(";")]):
        name, coords = mk.split("@")
        c = [float(v) for v in coords.split(",")]
        if name == "box":
            overlay.append(f'<div class="bx" style="left:{c[0]}%;top:{c[1]}%;width:{c[2]}%;height:{c[3]}%"></div>')
        else:
            overlay.append(f'<div class="mk" style="left:{c[0]}%;top:{c[1]}%">{html.escape(name)}</div>')
    cap_html = markdown.markdown(cap.replace(" // ", "\n\n"), extensions=["sane_lists"])
    return (f'<figure class="shot"><div class="shot-wrap"><img src="img/{img}">'
            f'<span class="shot-badge">РЕАЛЬНЫЙ СКРИНШОТ</span>{"".join(overlay)}</div>'
            f'<figcaption>{cap_html}<span class="src">Источник: <a href="{src}">{html.escape(src)}</a>, снимок публичной страницы сделан {DATE}. '
            f'Пометки (цифры, рамки) добавлены автором учебника.</span></figcaption></figure>')

def md_to_html(text, slugify):
    text = text.replace("{{DATE}}", DATE)
    text = re.sub(r"^(\s*)- \[ \] ", r"\1- ☐ ", text, flags=re.M)
    text = SHOT_RE.sub(render_shot, text)
    md = markdown.Markdown(extensions=["tables", "attr_list", "md_in_html", "admonition", "toc",
                                       "footnotes", "def_list", "sane_lists", "fenced_code"],
                           extension_configs={"toc": {"slugify": slugify, "toc_depth": "1-6"}})
    return md.convert(text)

def collect():
    slugify = slug_factory()
    files = sorted(glob.glob(os.path.join(ROOT, "chapters", "*.md")))
    sections, heads = [], []
    for f in files:
        h = md_to_html(open(f, encoding="utf-8").read(), slugify)
        for lvl, hid, title in re.findall(r'<h([1-6]) id="([^"]+)">(.*?)</h\1>', h, flags=re.S):
            heads.append((int(lvl), hid, html.unescape(re.sub("<[^>]+>", "", title)).strip()))
        sections.append(f'<section class="chapter">{h}</section>')
    return sections, heads

def toc_html(heads, pages=None):
    out = ['<section class="toc"><h1 id="toc">Оглавление</h1><ul>']
    for i, (lvl, hid, title) in enumerate(heads):
        if lvl > 2:
            continue
        pg = str(pages[i]) if pages and i < len(pages) and pages[i] else "000"
        out.append(f'<li class="l{lvl}"><a href="#{hid}"><span class="t">{html.escape(title)}</span>'
                   f'<span class="pg">{pg}</span></a></li>')
    out.append("</ul></section>")
    return "".join(out)

def cover():
    return f'''<section class="cover"><div class="ring"></div><div class="ring2"></div>
<div style="font-weight:700;letter-spacing:2px;color:#ffe3b3">ПРОФЕССИОНАЛЬНЫЙ УЧЕБНИК · ИЗДАНИЕ 2026/27</div>
<div class="cover-title">AMAZON FBA<br>MASTERCLASS:<br>UAE &amp; USA</div>
<div class="sub">От нуля до профессионального продавца — для предпринимателя из Узбекистана, живущего в Дубае</div>
<span class="flag">🇦🇪 Amazon.ae</span><span class="flag">🇺🇸 Amazon.com</span><span class="flag">🇨🇳 Alibaba · 1688</span>
<div class="meta">17 модулей · 3 сквозных кейса · финансовые модели · шаблоны · экзамен · план на 90 дней<br>
Дата последнего обновления: <b>{DATE}</b>. Комиссии, налоги и пошлины меняются — проверяйте пометки «Требует проверки».<br>
Учебник не является юридической, налоговой или инвестиционной консультацией.</div></section>'''

def build_index(pdf_path, terms, skip_from_page):
    r = PdfReader(pdf_path)
    raw = [(p.extract_text() or "").replace("\n", " ") for p in r.pages]
    entries = []
    for t in sorted(set(terms), key=lambda s: s.lower()):
        flags = 0 if t.isupper() else re.I
        rx = re.compile(r"(?<![\w-])" + re.escape(t) + r"(?![\w])", flags)
        pages = [i + 1 for i, tx in enumerate(raw) if i + 1 < skip_from_page and i > 2 and rx.search(tx)]
        if pages:
            shown = pages[:10]
            entries.append(f'<p><b>{html.escape(t)}</b> — {", ".join(map(str, shown))}{" …" if len(pages) > 10 else ""}</p>')
    return '<section class="chapter"><h1 id="alfavitnyj-ukazatel">Алфавитный указатель</h1><p class="small">Номера страниц PDF. Указатель построен автоматически по терминам глоссария.</p><div class="index-cols">' + "".join(entries) + "</div></section>"

def write_html(body):
    css = open(os.path.join(ROOT, "style.css"), encoding="utf-8").read()
    doc = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><title>Amazon FBA Masterclass: UAE & USA</title>
<style>{css}</style></head><body>{body}</body></html>'''
    open(HTML, "w", encoding="utf-8").write(doc)

def render(pdf):
    subprocess.run(["node", os.path.join(ROOT, "render.js"), HTML, pdf], check=True)

def outline_pages(pdf):
    r = PdfReader(pdf)
    res = []
    def walk(items):
        for it in items:
            if isinstance(it, list):
                walk(it)
            else:
                try:
                    res.append(r.get_destination_page_number(it) + 1)
                except Exception:
                    res.append(None)
    walk(r.outline)
    return res

def fix_outline_titles(pdf, titles):
    """Chromium теряет пробелы на переносах строк в закладках — перезаписываем заголовки."""
    from pypdf import PdfWriter
    from pypdf.generic import TextStringObject, NameObject
    w = PdfWriter(clone_from=pdf)
    root = w._root_object.get("/Outlines")
    if root is None:
        return
    items = []
    def walk(node):
        while node is not None:
            node = node.get_object()
            items.append(node)
            if "/First" in node:
                walk(node["/First"])
            node = node.get("/Next")
    walk(root.get_object().get("/First"))
    if len(items) != len(titles):
        print("WARN: outline count", len(items), "!= titles", len(titles))
        return
    for it, t in zip(items, titles):
        it[NameObject("/Title")] = TextStringObject(t)
    w.write(pdf)

def main():
    sections, heads = collect()
    gloss = open(os.path.join(ROOT, "chapters", "90-glossary.md"), encoding="utf-8").read() if os.path.exists(os.path.join(ROOT, "chapters", "90-glossary.md")) else ""
    terms = [re.split(r"\s*[—(]", l.strip())[0].strip() for l in gloss.splitlines()
             if l and not l.startswith((":", "#", "!", " ", "|", "-", ">")) and len(l) < 70]
    terms = [t for t in terms if 2 < len(t) < 40]
    placeholder_index = '<section class="chapter"><h1 id="alfavitnyj-ukazatel">Алфавитный указатель</h1></section>'
    heads_all = heads + [(1, "alfavitnyj-ukazatel", "Алфавитный указатель")]
    tmp = OUT + ".pass1.pdf"
    write_html(cover() + toc_html(heads_all) + "".join(sections) + placeholder_index)
    render(tmp)
    # pass 2 — page numbers
    op = outline_pages(tmp)
    # outline contains: toc h1 + all h1/h2 + index (cover h1 is a div title, not heading)
    hp = op[1:]  # пропускаем «Оглавление»
    index_start = hp[len(heads)] if len(hp) > len(heads) and hp[len(heads)] else 10**6
    gl = [hp[i] for i, h in enumerate(heads) if h[2].startswith("Глоссарий") and i < len(hp) and hp[i]]
    if gl:
        index_start = min(index_start, gl[0])
    idx = build_index(tmp, terms, index_start)
    write_html(cover() + toc_html(heads_all, hp) + "".join(sections) + idx)
    render(OUT)
    os.remove(tmp)
    fix_outline_titles(OUT, ["Оглавление"] + [h[2] for h in heads_all])
    n = len(PdfReader(OUT).pages)
    print(f"OK: {OUT} — {n} страниц, {len([h for h in heads if h[0]<=2])} разделов в оглавлении, {len(heads)} закладок, терминов в указателе: {len(terms)}")

if __name__ == "__main__":
    main()
