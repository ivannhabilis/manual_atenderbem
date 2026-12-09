#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_nav.py — padroniza o CABEÇALHO (mega-menu por tema) em todas as páginas
do Manual Omnichannel, injeta índice (TOC) automático, âncoras de título e
gera o índice de busca (assets/search-index.js).

Idempotente: pode ser reexecutado após qualquer edição de conteúdo.

Uso:  python3 tools/build_nav.py
"""
import os
import re
import json
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ----- estrutura do menu (caminhos relativos à raiz do site) -----
BASE_ITEM = ("Início", "index.html")

GROUPS = [
    ("Operação", [
        ("dashboard.html", "Dashboard e Indicadores"),
        ("agentes.html", "Agentes (Agent Dashboard)"),
        ("produtividade.html", "Monitoramento de Produtividade"),
        ("tarefas.html", "Tarefas (My tasks)"),
        ("chat-interno.html", "Chat Interno"),
        ("contatos.html", "Contatos e Empresas"),
    ]),
    ("Vendas & CRM", [
        ("crm.html", "CRM e Funil de Vendas"),
        ("carrinho-sincronizado.html", "Carrinho Sincronizado com CRM"),
        ("tabelas-de-preco.html", "Tabelas de Preço"),
        ("base/config/cataloglist/index.html", "Catálogo de Produtos"),
        ("catalogo-campos-adicionais.html", "Campos Adicionais de Produto"),
        ("documentos-a-partir-de-modelo.html", "Documentos a partir de Modelo"),
    ]),
    ("Canais & WhatsApp", [
        ("canais-whatsapp-meta.html", "WhatsApp, Cloud API e Meta"),
        ("canais-whatsapp-uso-custos.html", "Uso e Custos da Conta WhatsApp (Meta)"),
        ("campanhas.html", "Campanhas de Disparo Ativo"),
        ("webchat-identidade.html", "WebChat V2: Identidade do Visitante"),
    ]),
    ("IA & Automação", [
        ("ia.html", "IA Básica e IA Avançada"),
        ("ia-controle-remoto.html", "Controle Remoto da Tela pelo Assistente"),
        ("ia-assistentes-desempenho-custos.html", "Desempenho e Custos dos Assistentes"),
        ("integracoes.html", "Integrações e Automações"),
        ("automacoes-elementos.html", "Automações e URA — Catálogo de Elementos"),
        ("automacoes-variaveis.html", "Automações: Variáveis e Expressões"),
        ("automacoes-exemplos.html", "Automações: Exemplos Prontos"),
        ("automacoes-mensagens.html", "Automações: Mensagens e Conteúdo"),
        ("automacoes-fluxo-logica.html", "Automações: Fluxo, Lógica e Gatilhos"),
        ("automacoes-atendimento.html", "Automações: Atendimento e Fila"),
        ("automacoes-contatos-dados.html", "Automações: Contatos e Dados"),
        ("automacoes-crm-carrinho.html", "Automações: CRM e Carrinho"),
        ("automacoes-catalogo-pedidos.html", "Automações: Catálogo e Pedidos"),
        ("automacoes-tickets.html", "Automações: Tickets"),
        ("automacoes-ia-assistentes.html", "Automações: IA e Assistentes"),
        ("automacoes-telefonia.html", "Automações: Telefonia (voz)"),
        ("automacoes-pesquisas-webchat.html", "Automações: Pesquisas e WebChat"),
        ("automacoes-integracoes.html", "Automações: Integrações e Webhooks"),
        ("automacoes-admin.html", "Automações: Tarefas e Administração"),
    ]),
    ("Suporte & Qualidade", [
        ("tickets.html", "Tickets (Mesa de Ajuda)"),
        ("tickets-faq.html", "FAQ — Tickets e Automações"),
        ("pesquisas.html", "Pesquisas e Satisfação"),
        ("suporte-visual-remoto.html", "Suporte Visual Remoto"),
        ("suporte-operacional.html", "Playbook de Suporte"),
    ]),
    ("Telefonia (PABX)", [
        ("pabx.html", "PABX Fácil e Telefonia VoIP"),
        ("pabx-simplepbx.html", "SimplePBX (Telefonia Simplificada)"),
        ("pabx-ura-exemplo-clinica.html", "URA telefônica: estudo de caso (clínica)"),
        ("pabx-troncos.html", "Troncos SIP"),
        ("pabx-rotas.html", "Rotas de Entrada/Saída"),
        ("pabx-ramais.html", "Ramais"),
        ("pabx-filas.html", "Filas de Telefonia"),
        ("pabx-ura-audios.html", "URAs e Áudios"),
        ("pabx-horarios.html", "Horários de Funcionamento"),
        ("pabx-custom.html", "Custom & ARI"),
        ("pabx-cdr-auditoria.html", "CDR e Auditoria"),
        ("pabx-cli-troubleshooting.html", "CLI e Troubleshooting"),
    ]),
    ("Relatórios & Gestão", [
        ("relatorios.html", "Relatórios"),
        ("relatorios-personalizados.html", "Relatórios Personalizados"),
        ("relatorios-cubos.html", "Relatórios: Cubos e Medidas"),
        ("datastore.html", "Datastore (SQLite da instância)"),
    ]),
    ("Configurações & Admin", [
        ("configuracoes.html", "Configurações"),
        ("extensoes.html", "Extensões (SDK)"),
        ("extensoes-criar-publicar-instalar.html", "Extensões: Criar e Instalar"),
        ("extensoes-bastidores.html", "Extensões: Bastidores do Projeto"),
        ("extensoes-tour-guiado.html", "Extensões: Tour Guiado"),
        ("webapps.html", "Webapps (editor e instalação)"),
        ("tour-guiado-planejamento.html", "Tour Guiado no Sistema (Planejamento)"),
        ("backups.html", "Backups e Restauração"),
        ("mural-de-novidades.html", "Mural de Novidades (Comunicados)"),
        ("novidades-14-2.html", "Novidades da versão 14.2"),
        ("novidades-14-4.html", "Novidades das versões 14.3 e 14.4"),
        ("links-compartilhamento.html", "Links de Compartilhamento"),
    ]),
    ("Base de Conhecimento", [
        ("faq.html", "Base de Conhecimento (FAQ)"),
        ("faq-canais-conexoes.html", "FAQ — Canais e Conexões"),
        ("faq-whatsapp-business.html", "FAQ — WhatsApp Business"),
        ("faq-ia-assistentes.html", "FAQ — IA e Assistentes"),
        ("faq-automacao-fluxos.html", "FAQ — Automação e URA"),
        ("faq-crm-contatos.html", "FAQ — CRM e Contatos"),
        ("faq-catalogo-vendas.html", "FAQ — Catálogo e Vendas"),
        ("faq-tickets.html", "FAQ — Tickets e SLA"),
        ("faq-relatorios-metricas.html", "FAQ — Relatórios e Métricas"),
        ("faq-telefonia-pabx.html", "FAQ — Telefonia e PABX"),
        ("faq-admin-operacao.html", "FAQ — Administração e Operação"),
    ]),
]

EXTRA_PAGES = ["base/config/cataloglist/index.html"]


def slug(text):
    text = re.sub(r"<[^>]+>", "", text)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text or "secao"


def strip_tags(text):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", text)).strip()


def page_files():
    pages = [f for f in sorted(os.listdir(ROOT)) if f.endswith(".html")]
    for extra in EXTRA_PAGES:
        if os.path.exists(os.path.join(ROOT, extra)) and extra not in pages:
            pages.append(extra)
    return pages


def rel_prefix(relpath):
    depth = relpath.count("/")
    return "../" * depth


def nav_active(relpath, target):
    return relpath == target


def build_header(relpath):
    p = rel_prefix(relpath)
    links = []
    links.append(
        '<a class="navlink{}" href="{}index.html">Início</a>'.format(
            " active" if nav_active(relpath, "index.html") else "", p
        )
    )
    for title, items in GROUPS:
        group_hit = any(nav_active(relpath, href) for href, _ in items)
        entries = []
        for href, label in items:
            cls = " class=\"active\"" if nav_active(relpath, href) else ""
            entries.append('<a{} href="{}{}">{}</a>'.format(cls, p, href, label))
        links.append(
            '<div class="navgroup">\n'
            '        <button class="navbtn" type="button" aria-haspopup="true" aria-expanded="false">{}'
            '<span class="caret" aria-hidden="true">&#9660;</span></button>\n'
            '        <div class="navdropdown">\n          {}\n        </div>\n'
            "      </div>".format(title, "\n          ".join(entries))
        )
    return (
        '<header class="topbar">\n'
        '  <div class="brand"><span class="dot"></span><a href="{}index.html">Manual Omnichannel</a></div>\n'
        '  <nav class="navmenu" aria-label="Navegação principal">\n    {}\n  </nav>\n'
        "</header>".format(p, "\n    ".join(links))
    )


SCRIPT_TAGS = (
    '<script src="{p}assets/search-index.js" defer></script>\n'
    '<script src="{p}assets/site.js" defer></script>'
)


def ensure_scripts(html, relpath):
    html = re.sub(r"\s*<script src=\"[^\"]*assets/(search-index|site)\.js\"[^>]*></script>", "", html)
    p = rel_prefix(relpath)
    tags = SCRIPT_TAGS.format(p=p)
    if "</body>" in html:
        return html.replace("</body>", tags + "\n</body>")
    return html + "\n" + tags + "\n"


def inject_heading_ids(html):
    """Dá id a h2/h3 (dentro de <main>) que ainda não têm; devolve (html, [(nivel, texto, id)])."""
    out_headings = []
    used = set()

    def make_unique(base):
        sid = base
        i = 2
        while sid in used:
            sid = "{}-{}".format(base, i)
            i += 1
        used.add(sid)
        return sid

    def repl(m):
        level, attrs, inner = m.group(1), m.group(2), m.group(3)
        text = strip_tags(inner)
        if not text:
            return m.group(0)
        idm = re.search(r'id="([^"]+)"', attrs)
        if idm:
            sid = idm.group(1)
            used.add(sid)
        else:
            sid = make_unique(slug(text))
            attrs = attrs + ' id="{}"'.format(sid)
        out_headings.append((int(level), text, sid))
        return "<h{}{}>{}</h{}>".format(level, attrs, inner, level)

    html = re.sub(r"<h([23])([^>]*)>(.*?)</h\1>", repl, html, flags=re.S)
    return html, out_headings


def build_toc(headings):
    h2s = [h for h in headings if h[0] == 2]
    if len(h2s) < 4:
        return ""
    items = []
    for lvl, text, sid in headings:
        cls = ' class="toc-h3"' if lvl == 3 else ""
        items.append('<li{}><a href="#{}">{}</a></li>'.format(cls, sid, text))
    return (
        "<!-- AUTO-TOC -->\n"
        '  <nav class="toc" aria-label="Índice do capítulo">\n'
        "    <h3>Neste capítulo</h3>\n    <ol>\n      " + "\n      ".join(items) + "\n    </ol>\n  </nav>\n"
        "  <!-- /AUTO-TOC -->"
    )


def insert_toc(html, toc):
    html = re.sub(r"\n\s*<!-- AUTO-TOC -->.*?<!-- /AUTO-TOC -->", "", html, flags=re.S)
    if not toc:
        return html
    # insere logo após o subtítulo, ou após o <h1>, ou logo após abrir o <main>
    m = re.search(r'(<p class="subtitle">.*?</p>)', html, flags=re.S)
    if m:
        return html[:m.end()] + "\n\n  " + toc + html[m.end():]
    m = re.search(r"(<h1[^>]*>.*?</h1>)", html, flags=re.S)
    if m:
        return html[:m.end()] + "\n\n  " + toc + html[m.end():]
    m = re.search(r"(<main[^>]*>)", html)
    if m:
        return html[:m.end()] + "\n  " + toc + html[m.end():]
    return html


def main():
    index = []
    changed = []
    for relpath in page_files():
        full = os.path.join(ROOT, relpath)
        with open(full, encoding="utf-8") as fh:
            html = fh.read()
        original = html

        # páginas de redirecionamento (URLs antigas mantidas vivas): não recebem
        # cabeçalho, índice nem entram na busca — o destino é quem é indexado
        if 'http-equiv="refresh"' in html:
            continue

        # 1. cabeçalho padronizado
        header = build_header(relpath)
        if re.search(r'<header class="topbar"[^>]*>.*?</header>', html, flags=re.S):
            html = re.sub(r'<header class="topbar"[^>]*>.*?</header>', header, html, count=1, flags=re.S)
        else:
            html = re.sub(r"(<body[^>]*>)", r"\1\n\n" + header, html, count=1)

        # 2. âncoras de título + índice automático (somente dentro de <main>)
        html = re.sub(r"\n\s*<!-- AUTO-TOC -->.*?<!-- /AUTO-TOC -->", "", html, flags=re.S)
        m = re.search(r"<main\b.*?</main>", html, flags=re.S)
        if m:
            new_main, headings = inject_heading_ids(m.group(0))
            html = html[:m.start()] + new_main + html[m.end():]
        else:
            html, headings = inject_heading_ids(html)
        html = insert_toc(html, build_toc(headings))

        # 3. scripts de navegação/busca
        html = ensure_scripts(html, relpath)

        if html != original:
            with open(full, "w", encoding="utf-8") as fh:
                fh.write(html)
            changed.append(relpath)

        # 4. entrada no índice de busca
        tm = re.search(r"<title>(.*?)</title>", html, flags=re.S)
        title = strip_tags(tm.group(1)) if tm else relpath
        title = title.split("—")[0].split("|")[0].strip() or relpath
        sections = [{"h": h[1], "a": h[2]} for h in headings if h[0] in (2, 3)]
        index.append({"t": title, "u": relpath, "s": sections})

    index.sort(key=lambda e: e["t"].lower())
    out = os.path.join(ROOT, "assets", "search-index.js")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("/* Gerado por tools/build_nav.py — índice de busca (títulos e seções). */\n")
        fh.write("window.MANUAL_INDEX = ")
        fh.write(json.dumps(index, ensure_ascii=False, indent=1))
        fh.write(";\n")

    print("Páginas atualizadas: {}".format(len(changed)))
    for c in changed:
        print("  -", c)
    print("Índice de busca: {} páginas, {} seções.".format(len(index), sum(len(e["s"]) for e in index)))
    print("Arquivo: assets/search-index.js")


if __name__ == "__main__":
    main()
