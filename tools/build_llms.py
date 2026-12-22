#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_llms.py — gera a versão em texto do manual, para consumo por
assistentes de IA (ChatGPT, Codex, Claude e afins).

Saídas, todas na raiz do repositório:
  llms.txt            índice no formato llms.txt (https://llmstxt.org)
  llms-full.txt       manual inteiro em Markdown, capítulo após capítulo
  llm/NN-<tema>.md    o mesmo conteúdo dividido pelos temas do menu, para
                      anexar como arquivos em Projetos / GPTs personalizados

O HTML das páginas continua sendo a fonte da verdade: este script só extrai
o texto. Rode depois de `python3 tools/build_nav.py`, que injeta o cabeçalho,
as âncoras dos títulos e o índice de busca. É idempotente (sem data nem
contador volátil), então repetir não cria diff.
"""
import importlib.util
import json
import os
import re
import unicodedata
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://ivannhabilis.github.io/manual_atenderbem"

spec = importlib.util.spec_from_file_location("bn", os.path.join(ROOT, "tools", "build_nav.py"))
bn = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bn)
GROUPS = bn.GROUPS

# --------------------------------------------------------------------------
# HTML -> árvore -> Markdown
# --------------------------------------------------------------------------

VOID = {"br", "img", "hr", "meta", "link", "input", "source", "wbr", "col"}
# Tags cujo conteúdo não interessa ao texto do manual (menu, scripts, SVG).
SKIP_TAGS = {"script", "style", "svg", "head", "nav", "footer", "header", "form",
             "button", "select", "input", "template", "noscript", "iframe"}
SKIP_CLASSES = ("breadcrumb", "pagenav", "toc")


class Node:
    __slots__ = ("tag", "attrs", "children")

    def __init__(self, tag, attrs):
        self.tag = tag
        self.attrs = attrs
        self.children = []


class TreeBuilder(HTMLParser):
    """Monta uma árvore simples e fecha tags opcionais (td/th/tr/li/p)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", {})
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        if tag in ("td", "th"):
            while self.stack[-1].tag in ("td", "th"):
                self.stack.pop()
        elif tag == "tr":
            while self.stack[-1].tag in ("td", "th", "tr"):
                self.stack.pop()
        elif tag == "li":
            while self.stack[-1].tag == "li":
                self.stack.pop()
        elif tag == "p":
            while self.stack[-1].tag == "p":
                self.stack.pop()
        node = Node(tag, dict(attrs))
        self.stack[-1].children.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, dict(attrs)))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if data:
            self.stack[-1].children.append(data)


def collapse(text):
    text = re.sub(r"\s+", " ", text)
    # o espaço antes de pontuação sobra quando a tag inline é fechada antes do ponto
    return re.sub(r"\s+([.,;:!?])", r"\1", text)


def raw_text(node):
    """Texto cru de um nó (usado em <pre>, preservando quebras e espaços)."""
    if isinstance(node, str):
        return node
    if node.tag in SKIP_TAGS:
        return ""
    return "".join(raw_text(c) for c in node.children)


def inline(node):
    """Converte um nó em Markdown de linha (sem blocos)."""
    if isinstance(node, str):
        return collapse(node)
    tag = node.tag
    if tag in SKIP_TAGS:
        return ""
    if tag == "code":
        txt = collapse(raw_text(node)).strip()
        if not txt:
            return ""
        if "`" in txt:
            return "`` " + txt + " ``"
        return "`" + txt + "`"
    if tag in ("strong", "b"):
        inner = inline_children(node).strip()
        return "**" + inner + "**" if inner else ""
    if tag in ("em", "i"):
        inner = inline_children(node).strip()
        return "*" + inner + "*" if inner else ""
    if tag == "a":
        txt = inline_children(node).strip()
        href = node.attrs.get("href", "")
        if href.startswith("http"):
            return "[%s](%s)" % (txt or href, href)
        return txt
    if tag == "br":
        return "\n"
    if tag == "img":
        return ""
    return inline_children(node)


def inline_children(node):
    return "".join(inline(c) for c in node.children)


def has_skip_class(node):
    cls = node.attrs.get("class", "")
    return any(c in cls.split() for c in SKIP_CLASSES)


def render_list(node, depth=0, ordered=False):
    lines = []
    number = 0
    for li in node.children:
        if not isinstance(li, Node) or li.tag != "li":
            continue
        number += 1
        buf, nested, extra = [], [], []
        for child in li.children:
            if isinstance(child, Node) and child.tag in ("ul", "ol"):
                nested.append(child)
            elif isinstance(child, Node) and child.tag in ("p",):
                part = inline_children(child).strip()
                if part:
                    buf.append(part)
            elif isinstance(child, Node) and child.tag in ("table", "pre", "blockquote", "div"):
                block = render_block(child)
                if block:
                    extra.append(block)
            else:
                buf.append(inline(child) if isinstance(child, Node) else collapse(child))
        text = collapse(" ".join(buf)).strip()
        marker = "%d." % number if ordered else "-"
        lines.append("  " * depth + marker + " " + text)
        for sub in nested:
            lines.append(render_list(sub, depth + 1, sub.tag == "ol"))
        for block in extra:
            lines.append("\n".join("  " * (depth + 1) + ln for ln in block.splitlines()))
    return "\n".join(ln for ln in lines if ln.strip())


def cell_text(node):
    """Uma célula de tabela em uma linha só (GFM não aceita quebra)."""
    parts = []

    def walk(n):
        if isinstance(n, str):
            parts.append(collapse(n))
            return
        tag = n.tag
        if tag in SKIP_TAGS:
            return
        if tag == "br":
            parts.append(" / ")
            return
        if tag == "code":
            parts.append(inline(n))
            return
        if tag in ("ul", "ol"):
            for li in n.children:
                if isinstance(li, Node) and li.tag == "li":
                    walk(li)
                    parts.append(" • ")
            return
        if tag in ("p", "div", "li", "dt", "dd") and parts:
            parts.append(" ")
        for c in n.children:
            walk(c)

    walk(node)
    text = collapse(" ".join(parts)).strip()
    text = re.sub(r"(\s*•\s*)+$", "", text)
    return text.replace("|", "\\|")


def render_table(node):
    rows = []

    def collect(n):
        for c in n.children:
            if not isinstance(c, Node):
                continue
            if c.tag in ("thead", "tbody", "tfoot"):
                collect(c)
            elif c.tag == "tr":
                cells = [cell_text(x) for x in c.children
                         if isinstance(x, Node) and x.tag in ("td", "th")]
                if any(cells):
                    rows.append(cells)

    collect(node)
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    out = ["| " + " | ".join(rows[0]) + " |",
           "|" + "|".join(["---"] * width) + "|"]
    for row in rows[1:]:
        out.append("| " + " | ".join(row) + " |")
    return "\n".join(out)


def render_figure(node):
    caption = ""

    def find(n):
        nonlocal caption
        for c in n.children:
            if isinstance(c, Node):
                if c.tag == "figcaption":
                    caption = collapse(inline_children(c)).strip()
                elif not caption:
                    find(c)

    find(node)
    return ("*Figura: %s*" % caption) if caption else ""


def render_blockquote(node):
    inner = render_blocks(node)
    if not inner:
        return ""
    return "\n".join("> " + ln if ln.strip() else ">" for ln in inner.splitlines())


def render_block(node):
    tag = node.tag
    if tag in SKIP_TAGS or has_skip_class(node):
        return ""
    if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
        text = collapse(inline_children(node)).strip()
        if not text:
            return ""
        return "#" * int(tag[1]) + " " + text
    if tag == "p":
        return collapse(inline_children(node)).strip()
    if tag == "hr":
        return "---"
    if tag == "pre":
        body = raw_text(node).strip("\n").rstrip()
        return "```\n" + body + "\n```" if body.strip() else ""
    if tag == "ul":
        return render_list(node, 0, False)
    if tag == "ol":
        return render_list(node, 0, True)
    if tag == "table":
        return render_table(node)
    if tag == "figure":
        return render_figure(node)
    if tag == "blockquote":
        return render_blockquote(node)
    if tag == "dl":
        lines = []
        term = ""
        for c in node.children:
            if isinstance(c, Node) and c.tag == "dt":
                term = collapse(inline_children(c)).strip()
            elif isinstance(c, Node) and c.tag == "dd":
                lines.append("- **%s** — %s" % (term, collapse(inline_children(c)).strip()))
        return "\n".join(lines)
    if "callout" in node.attrs.get("class", ""):
        return render_blockquote(node)
    return render_blocks(node)


BLOCK_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6", "p", "ul", "ol", "table",
              "pre", "figure", "blockquote", "hr", "div", "section", "article",
              "main", "dl", "details", "summary", "aside"}


def render_blocks(node):
    """Percorre os filhos de um contêiner, separando blocos e texto solto."""
    parts, buf = [], []

    def flush():
        text = collapse("".join(buf)).strip()
        if text:
            parts.append(text)
        buf.clear()

    for child in node.children:
        if isinstance(child, str):
            buf.append(collapse(child))
            continue
        if child.tag in SKIP_TAGS or has_skip_class(child):
            continue
        if child.tag == "br":
            buf.append("\n")
            continue
        if child.tag in BLOCK_TAGS:
            flush()
            block = render_block(child)
            if block.strip():
                parts.append(block.strip())
        else:
            buf.append(inline(child))
    flush()
    return "\n\n".join(p for p in parts if p.strip())


def first_text(root, tag):
    found = ""

    def walk(n):
        nonlocal found
        if found:
            return
        if isinstance(n, Node):
            if n.tag == tag:
                found = collapse(inline_children(n)).strip()
                return
            for c in n.children:
                walk(c)

    walk(root)
    return found


def page_meta(relpath):
    """Título, resumo e corpo em Markdown de uma página do manual."""
    full = os.path.join(ROOT, relpath)
    with open(full, encoding="utf-8") as fh:
        source = fh.read()
    if 'http-equiv="refresh"' in source:
        return None

    builder = TreeBuilder()
    builder.feed(source)
    root = builder.root

    main = None

    def find_main(n):
        nonlocal main
        if main is not None:
            return
        if isinstance(n, Node):
            if n.tag == "main":
                main = n
                return
            for c in n.children:
                find_main(c)

    find_main(root)
    scope = main or root

    title = first_text(scope, "h1")
    subtitle = ""
    body_nodes = []

    def strip_scaffold(n):
        out = []
        for c in n.children:
            if isinstance(c, Node):
                if c.tag == "h1" or has_skip_class(c) or c.tag in ("nav", "h1"):
                    continue
                if c.tag == "p" and "subtitle" in c.attrs.get("class", ""):
                    nonlocal subtitle_holder
                    subtitle_holder.append(collapse(inline_children(c)).strip())
                    continue
                if c.tag in SKIP_TAGS:
                    continue
            out.append(c)
        return out

    subtitle_holder = []
    stripped = Node("main", {})
    stripped.children = strip_scaffold(scope)
    body = render_blocks(stripped)
    subtitle = subtitle_holder[0] if subtitle_holder else ""
    return {"path": relpath, "title": title, "subtitle": subtitle, "body": body}


# --------------------------------------------------------------------------
# Markdown -> saídas
# --------------------------------------------------------------------------

def slugify(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text or "tema"


def one_line(text, limit=240):
    text = collapse(text)
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0]
    return cut.rstrip(",.;:") + "…"


def build():
    pages = {}
    for _, items in GROUPS:
        for relpath, _label in items:
            meta = page_meta(relpath)
            if meta is not None:
                pages[relpath] = meta

    total_pages = len(pages)
    total_chars = sum(len(p["body"]) for p in pages.values())

    intro = (
        "Documentação da plataforma de atendimento omnichannel **AtenderBem** (Habilis): "
        "filas e atendimento, WhatsApp e canais, IA e assistentes, automações e URA, CRM, "
        "catálogo e carrinho, tickets, telefonia (PABX/SimplePBX), relatórios, extensões e "
        "webapps. Texto em português do Brasil, escrito a partir da interface do produto. "
        "Cada capítulo corresponde a uma página do site "
        "[Manual Omnichannel](%s/) e a um arquivo de texto do repositório." % SITE
    )

    # ---------- llm/NN-tema.md + llms-full.txt ----------
    full_parts = ["# Manual Omnichannel — AtenderBem / Habilis (texto completo)", "", "> " + intro, ""]
    llms_index_themes = []
    os.makedirs(os.path.join(ROOT, "llm"), exist_ok=True)
    written = []

    for gi, (theme, items) in enumerate(GROUPS, start=1):
        chunk = []
        chapters = []
        for relpath, label in items:
            meta = pages.get(relpath)
            if not meta:
                continue
            chapters.append(meta)
        if not chapters:
            continue
        fname = "%02d-%s.md" % (gi, slugify(theme))
        rel_chunk = "llm/" + fname

        lines = [
            "# Manual Omnichannel — %s" % theme,
            "",
            "> Tema %d de %d do Manual Omnichannel (AtenderBem / Habilis). "
            "Texto extraído das páginas publicadas em %s/ "
            "(o HTML equivalente traz as capturas de tela; este arquivo traz o conteúdo escrito)."
            % (gi, len(GROUPS), SITE),
            "> Capítulos neste arquivo: %d. Cada capítulo é uma página do site com o mesmo nome."
            % len(chapters),
            "",
            "## Capítulos",
            "",
        ]
        for ch in chapters:
            lines.append("- %s — %s" % (ch["title"] or ch["path"], "%s/%s" % (SITE, ch["path"])))
        lines.append("")
        lines.append("---")
        lines.append("")
        for ch in chapters:
            lines.append("# %s" % (ch["title"] or ch["path"]))
            lines.append("")
            lines.append("*Fonte: %s/%s*" % (SITE, ch["path"]))
            lines.append("")
            if ch["subtitle"]:
                lines.append("**Resumo.** %s" % ch["subtitle"])
                lines.append("")
            lines.append(ch["body"])
            lines.append("")
            lines.append("---")
            lines.append("")
        chunk_text = "\n".join(lines).rstrip() + "\n"
        with open(os.path.join(ROOT, "llm", fname), "w", encoding="utf-8") as fh:
            fh.write(chunk_text)
        written.append((rel_chunk, theme, len(chapters)))

        llms_index_themes.append((theme, rel_chunk, chapters))

        full_parts.append("# Tema: %s" % theme)
        full_parts.append("")
        for ch in chapters:
            full_parts.append("# %s" % (ch["title"] or ch["path"]))
            full_parts.append("")
            full_parts.append("Fonte: %s/%s" % (SITE, ch["path"]))
            full_parts.append("")
            if ch["subtitle"]:
                full_parts.append("Resumo: %s" % ch["subtitle"])
                full_parts.append("")
            full_parts.append(ch["body"])
            full_parts.append("")
            full_parts.append("---")
            full_parts.append("")

    full_text = "\n".join(full_parts).rstrip() + "\n"
    with open(os.path.join(ROOT, "llms-full.txt"), "w", encoding="utf-8") as fh:
        fh.write(full_text)

    # ---------- llms.txt ----------
    out = [
        "# Manual Omnichannel — AtenderBem / Habilis",
        "",
        "> " + intro,
        "",
        "## Como usar este índice",
        "",
        "O manual inteiro cabe em `llms-full.txt`. Quem preferir carregar por assunto "
        "usa os arquivos de `llm/`, um por tema do menu do site. As páginas HTML "
        "listadas em cada seção são as originais, com as capturas de tela.",
        "",
        "- Manual completo em um arquivo: %s/llms-full.txt" % SITE,
        "- Guia do repositório para agentes de IA: %s/AGENTS.md" % SITE,
        "- Catálogo de rotas do sistema: %s/PATHS.md" % SITE,
        "- Fluxos de automação prontos para importar: %s/automacoes/INDICE.txt" % SITE,
        "",
    ]
    for theme, rel_chunk, chapters in llms_index_themes:
        out.append("## %s" % theme)
        out.append("")
        out.append("Arquivo em texto: %s/%s" % (SITE, rel_chunk))
        out.append("")
        for ch in chapters:
            description = one_line(ch["subtitle"], 230) if ch["subtitle"] else ""
            entry = "- [%s](%s/%s)" % (ch["title"] or ch["path"], SITE, ch["path"])
            if description:
                entry += ": " + description
            out.append(entry)
        out.append("")
    llms_txt = "\n".join(out).rstrip() + "\n"
    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as fh:
        fh.write(llms_txt)

    print("llms.txt: %d temas, %d capítulos" % (len(llms_index_themes), total_pages))
    print("llms-full.txt: %.1f KB (%d caracteres de texto)" % (len(full_text) / 1024.0, total_chars))
    for rel_chunk, theme, n in written:
        size = os.path.getsize(os.path.join(ROOT, rel_chunk)) / 1024.0
        print("  %-34s %2d capítulos  %7.1f KB" % (rel_chunk, n, size))


if __name__ == "__main__":
    build()
