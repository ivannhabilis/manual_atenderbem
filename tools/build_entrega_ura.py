#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera a versão avulsa do estudo de caso da URA telefônica.

Lê o capítulo do manual, embute o CSS, remove a navegação de capítulo e
troca os links relativos por endereços públicos, para o arquivo funcionar
offline e ser enviado a parceiros sem depender do site.

Uso: python3 tools/build_entrega_ura.py
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGEM = os.path.join(ROOT, "pabx-ura-exemplo-clinica.html")
DESTINO = os.path.join(ROOT, "entrega", "estudo-caso-ura-clinica.html")
BASE = "https://raw.githack.com/ivannhabilis/manual_atenderbem/main/"
RAW = "https://raw.githubusercontent.com/ivannhabilis/manual_atenderbem/main/"

CSS_EXTRA = """
/* Índice compacto no material avulso */
@media (min-width: 900px){
  .toc ol { columns: 2; column-gap: 34px; }
  .toc li { break-inside: avoid; margin-bottom: 2px; }
  .toc a { font-size: .95rem; }
}
"""

AVISO = (
    '<div class="callout info"><strong>Material de exemplo para parceiros.</strong> '
    "Versão avulsa do capítulo &ldquo;URA telefônica: estudo de caso&rdquo; do Manual "
    "Omnichannel. Funciona offline; os links de importação apontam para o repositório do manual.</div>"
)


def main():
    html = open(ORIGEM, encoding="utf-8").read()
    css = open(os.path.join(ROOT, "assets", "style.css"), encoding="utf-8").read()
    main_html = re.search(r"<main\b.*?</main>", html, flags=re.S).group(0)

    # navegação de capítulo não faz sentido no arquivo isolado
    main_html = re.sub(r'  <div class="pagenav">.*?</div>\n', "", main_html, flags=re.S)

    # índice só com as seções principais
    toc = re.search(r"<!-- AUTO-TOC -->.*?<!-- /AUTO-TOC -->", main_html, flags=re.S)
    if toc:
        main_html = main_html.replace(toc.group(0), re.sub(r'\s*<li class="toc-h3">.*?</li>', "", toc.group(0), flags=re.S))

    # links: downloads pelo repositório, páginas pelo site
    main_html = main_html.replace('href="automacoes/', 'href="' + RAW + "automacoes/")
    main_html = re.sub(
        r'href="((?:index|pabx|faq|relatorios|automacoes)[a-z0-9/-]*\.html)(#[^"]*)?"',
        lambda m: 'href="%s%s%s"' % (BASE, m.group(1), m.group(2) or ""),
        main_html,
    )

    # troca o breadcrumb pelo aviso de material avulso
    main_html = re.sub(r'<div class="breadcrumb">.*?</div>', AVISO, main_html, count=1, flags=re.S)

    page = (
        '<!DOCTYPE html>\n<html lang="pt-BR">\n<head>\n<meta charset="UTF-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
        "<title>URA telefônica: estudo de caso — material de exemplo</title>\n"
        '<meta name="description" content="Estudo de caso completo de URA telefônica: horário, protocolo, '
        "assistente de IA, menu DTMF, consulta a API externa, CRM, tarefa, ticket, notificação e transferência "
        '— com fluxograma, fluxo importável, checklist de implantação e FAQ.">\n'
        "<style>%s%s</style>\n</head>\n<body>\n%s\n"
        '<footer class="footer"><p>Manual Omnichannel — <strong>AtenderBem / Habilis</strong>. '
        "Uso interno e educativo.</p></footer>\n</body>\n</html>\n"
    ) % (css, CSS_EXTRA, main_html)

    open(DESTINO, "w", encoding="utf-8").write(page)
    print("gerado: %s (%d bytes)" % (DESTINO, len(page)))


if __name__ == "__main__":
    main()
