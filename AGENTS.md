# AGENTS.md — guia do repositório para agentes de IA

Este repositório é o **Manual Omnichannel** da plataforma **AtenderBem / Habilis**:
um site estático em HTML, em português do Brasil, que documenta o produto a partir
da interface real (telas, campos, limites, rotinas). É a fonte de verdade sobre o
produto para parceiros, clientes e para os próprios agentes que operam ou
desenvolvem na plataforma.

Este arquivo serve a Codex, Claude Code, ChatGPT, Cursor e qualquer outro agente que
trabalhe no repositório ou consulte o manual como base de conhecimento.

## Endereços públicos

- Site: <https://ivannhabilis.github.io/manual_atenderbem/>
- Texto completo do manual (um arquivo): <https://ivannhabilis.github.io/manual_atenderbem/llms-full.txt>
- Índice no formato llms.txt: <https://ivannhabilis.github.io/manual_atenderbem/llms.txt>
- Manual por tema, em Markdown: `llm/NN-<tema>.md` (lista em `llms.txt`)
- Este guia: <https://ivannhabilis.github.io/manual_atenderbem/AGENTS.md>

Repositório: `github.com/ivannhabilis/manual_atenderbem` (público, branch `main`).
O GitHub Pages publica a raiz do repositório; `.nojekyll` mantém os arquivos como estão.

## Responder pergunta sobre o produto

1. Identifique o capítulo pelo assunto (tabela abaixo ou `llms.txt`).
2. Procure o termo no texto extraído, que é mais rápido de varrer que o HTML:
   `grep -n -i "termo" llms-full.txt` ou `grep -n -i "termo" llm/<tema>.md`.
   Busque pelo rótulo exato que a plataforma usa (`Fila`, `Atendimento`, `TMA`,
   `Cliente insatisfeito`, `URA`, `Tronco`, `Oportunidade`) e por sinônimos.
3. Leia a **seção inteira**, não só a linha que casou: limites, exceções e
   "pontos de atenção" costumam ficar em tabela ou em `div.callout`.
4. Responda na ordem em que o operador precisa da informação: o que é → onde fica
   na tela (caminho de menu) → o que preencher → limites e pontos de atenção.
5. Cite a fonte pelo capítulo (e pela seção): o título de cada capítulo do texto
   corresponde ao `h1` da página e ao nome do arquivo `.html`.
6. Se o manual não cobre o assunto, **diga isso** e não invente comportamento,
   campo, limite, preço ou código de erro. Preferir "o manual não traz esse dado"
   a preencher a lacuna com plausibilidade.

### Onde a resposta mora

| Assunto | Arquivo principal | Complemento |
|---|---|---|
| Dashboard, indicadores, conciliar números | `dashboard.html` | `faq-relatorios-metricas.html`, `relatorios.html` |
| Painel de agentes, produtividade | `agentes.html`, `produtividade.html` | `faq-admin-operacao.html` |
| Tarefas do agente | `tarefas.html` | `automacoes-admin.html` |
| Chat interno (inclusive grupos de WhatsApp não oficial) | `chat-interno.html` | `faq-canais-conexoes.html` |
| Contatos e empresas | `contatos.html` | `faq-crm-contatos.html` |
| CRM, funil, oportunidades | `crm.html` | `automacoes-crm-carrinho.html` |
| Carrinho sincronizado | `carrinho-sincronizado.html` | `automacoes-catalogo-pedidos.html` |
| Tabelas de preço | `tabelas-de-preco.html` | `catalogo-campos-adicionais.html` |
| Catálogo de produtos | `base/config/cataloglist/index.html` | `faq-catalogo-vendas.html` |
| Documentos a partir de modelo (.docx) | `documentos-a-partir-de-modelo.html` | — |
| WhatsApp Cloud API, canais, templates | `canais-whatsapp-meta.html` | `faq-canais-conexoes.html`, `faq-whatsapp-business.html` |
| Uso e custo da conta WhatsApp (Meta) | `canais-whatsapp-uso-custos.html` | `faq-whatsapp-business.html` |
| Campanhas de disparo ativo | `campanhas.html` | `canais-whatsapp-meta.html` |
| WebChat V2, identidade do visitante | `webchat-identidade.html` | `automacoes-pesquisas-webchat.html` |
| IA básica e avançada, assistentes | `ia.html` | `faq-ia-assistentes.html` |
| Controle remoto da tela pelo assistente | `ia-controle-remoto.html` | `ia.html` |
| Desempenho, versões e custo do assistente | `ia-assistentes-desempenho-custos.html` | `ia.html` |
| Integrações, webhooks, API | `integracoes.html` | `automacoes-integracoes.html` |
| Automação e URA: catálogo de elementos | `automacoes-elementos.html` | `automacoes-fluxo-logica.html` |
| Automação e URA: variáveis e expressões | `automacoes-variaveis.html` | `automacoes-elementos.html` |
| Automação e URA: exemplos prontos | `automacoes-exemplos.html` | `automacoes/*.ivr`, `automacoes/*.txt` |
| Automação por tema (mensagens, tickets, IA, telefonia…) | `automacoes-mensagens.html`, `automacoes-tickets.html`, `automacoes-ia-assistentes.html`, `automacoes-telefonia.html` e demais `automacoes-*.html` | `faq-automacao-fluxos.html` |
| Tickets, Kanban, SLA | `tickets.html` | `tickets-faq.html`, `faq-tickets.html` |
| Pesquisas e satisfação | `pesquisas.html` | `automacoes-pesquisas-webchat.html` |
| Telefonia, PABX Fácil (Asterisk/FreePBX) | `pabx.html` e `pabx-*.html` | `faq-telefonia-pabx.html` |
| SimplePBX (telefonia gerenciada) | `pabx-simplepbx.html` | `faq-telefonia-pabx.html` |
| Estudo de caso de URA telefônica | `pabx-ura-exemplo-clinica.html` | `automacoes/ura-clinica-sorriso.*` |
| Relatórios, relatórios personalizados, cubos | `relatorios.html`, `relatorios-personalizados.html`, `relatorios-cubos.html` | `faq-relatorios-metricas.html` |
| Datastore (SQLite da instância) | `datastore.html` | `relatorios-personalizados.html` |
| Extensões (SDK, criar, publicar, instalar) | `extensoes.html`, `extensoes-criar-publicar-instalar.html` | `extensoes-bastidores.html`, `extensoes-tour-guiado.html` |
| Webapps (página do parceiro no atendimento) | `webapps.html` | `extensoes.html` |
| Configurações, filas, usuários, pausas | `configuracoes.html` | `faq-admin-operacao.html` |
| Backups e restauração | `backups.html` | `faq-admin-operacao.html` |
| Mural de novidades, versão 14.2/14.3/14.4 | `mural-de-novidades.html`, `novidades-14-2.html`, `novidades-14-4.html` | — |
| Rotas (paths) do sistema | `PATHS.md` | `configuracoes.html` |
| Fluxos prontos para importar | `automacoes/INDICE.txt` | `automacoes-exemplos.html` |
| Suporte operacional, playbook | `suporte-operacional.html` | `suporte-visual-remoto.html` |

## Estrutura do repositório

```
*.html                    79 capítulos publicados (raiz) + index.html (home)
llms.txt                  índice para LLM — GERADO, não editar
llms-full.txt             manual inteiro em Markdown — GERADO, não editar
llm/NN-<tema>.md          o mesmo conteúdo dividido em 9 temas — GERADO
llm/INSTRUCOES-CHATGPT.md instruções prontas para GPT personalizado / Projetos
assets/                   style.css, site.js, search-index.js (gerado) e capturas de tela
automacoes/               fluxos prontos: *.ivr (registro base64 para Importar), *.txt (linguagem de fluxo), INDICE.txt
base/                     pastas espelhadas do catálogo de rotas (o catálogo de produtos vive aqui)
entrega/                  entregáveis avulsos (HTML único, CSS embutido) para enviar a terceiros
ext/                      kits de extensão de exemplo (manifest.json + tela + guia)
tools/                    build_nav.py, gerar_links.py, build_llms.py, build_entrega_ura.py
PATHS.md                  catálogo das 124 rotas do sistema, cruzado com o bundle e o MCP
GUIA_COLABORACAO.md       SOP do colaborador humano (edição manual, revisão visual, commit)
README.md                 descrição do projeto e lista de páginas
enriquecer_dados/         dados de origem e geradores (2,2 GB, FORA do git — ver abaixo)
```

`pabx-simplepbx-configuracao.html` e `pabx-simplepbx-api.html` são stubs de
redirecionamento (`meta refresh`) para âncoras de `pabx-simplepbx.html`: não têm
conteúdo próprio e ficam fora de `build_nav`, da busca e dos arquivos em `llm/`.

### Ordem de autoridade das fontes

1. **HTML das páginas** — fonte da verdade: tem as tabelas completas, as capturas
   de tela e o texto revisado.
2. **`llms-full.txt` e `llm/*.md`** — extração automática do HTML, para busca e
   leitura por LLM. Nunca editar à mão.
3. **`llms.txt`** — índice gerado a partir dos títulos e subtítulos.
4. **`assets/search-index.js`** — índice de busca do site, gerado pelo `build_nav`.
5. **`enriquecer_dados/`** — catálogos e dados de referência usados na geração de
   alguns capítulos (ex.: `enriquecer_dados/automacoes/titulos_ui.json`,
   `elementos.json`). É **local, não versionado** (está no `.gitignore`); num clone
   limpo essa pasta não existe e os geradores que dependem dela não rodam. A
   extração para `llm/` não depende dela.

## Editar o manual — regras obrigatórias

- **Convenção editorial:** os textos devem parecer escritos por alguém da equipe.
  Proibido escrever qualquer coisa que denuncie autoria artificial ou processo de
  elaboração ("elaborado a partir da interface real", "documento genérico",
  "evidência observada", "não foram inventadas funcionalidades"). Rodapé padrão:
  `Manual Omnichannel — AtenderBem / Habilis. Uso interno e educativo.`
- **Sem nome de instância:** o repositório é público. Nunca citar o domínio da
  instância de teste ou de cliente; usar `sua-instancia.atenderbem.com` ou texto
  genérico. Capturas de tela também não podem exibir nome de instância nem dados
  reais de cliente (PII-safe); números de exemplo são sempre fictícios.
- **Sem credenciais.** Nenhum login, token, chave de API ou senha no repositório.
- **O cabeçalho não é editado à mão.** `<header class="topbar">`, o TOC
  (`<!-- AUTO-TOC -->`), as âncoras `id` dos títulos e o `assets/search-index.js`
  são gerados; quem os reescreve é o `tools/build_nav.py`.
- **Página nova** (checklist):
  1. criar o `.html` na raiz com `<!DOCTYPE>` + `<head>` + `<main class="container article">`
     + breadcrumb + `<h1>` + `p.subtitle` (sem header — o script injeta);
  2. registrar o par `(arquivo, rótulo)` na lista `GROUPS` do `tools/build_nav.py`;
  3. acrescentar o `a.card` correspondente em `index.html`;
  4. listar a página no `README.md`;
  5. rodar, nesta ordem:
     ```bash
     python3 tools/gerar_links.py    # reescreve links-compartilhamento.html (sem header)
     python3 tools/build_nav.py      # injeta header, TOC, âncoras e busca em TODAS as páginas
     python3 tools/build_llms.py     # regenera llms.txt, llms-full.txt e llm/
     ```
- **Nunca apagar ou sobrescrever um arquivo já publicado** (entrega, exemplo,
  `.txt`, `.ivr`): quem tem o link antigo passa a receber 404. Publique ao lado e,
  se for consolidar páginas irmãs, deixe a URL antiga como stub
  `<meta http-equiv="refresh" content="0; url=<pagina>#<anchor>">`.
- **Imagens** ficam em `assets/<modulo>/` e entram sempre em
  `<figure class="figure"><img ...><figcaption>...</figcaption></figure>`, com
  legenda que explique o que olhar.
- **Classes CSS disponíveis** (`assets/style.css`): `.callout info|warn|tip`,
  `table.doc` dentro de `.table-wrap`, `ol.steps`, `.figure > figcaption`, `.faq`,
  `.badge`, `.toc`. Evitar estilo inline.

## Gerar/atualizar o material para IA

`python3 tools/build_llms.py` regenera, de forma idempotente (sem data no
conteúdo, então rodar duas vezes não cria diff):

- `llms.txt` — índice no formato llms.txt: um bloco por tema do menu, cada
  capítulo com link para a página HTML e o resumo do subtítulo;
- `llms-full.txt` — todos os 79 capítulos em Markdown, na ordem dos temas;
- `llm/01-operacao.md` … `llm/09-base-de-conhecimento.md` — um arquivo por tema,
  para anexar em Projetos/GPTs do ChatGPT (limite de arquivos).

O conversor vive no próprio script (constrói a árvore do HTML com `html.parser` e
emite Markdown: títulos, listas, tabelas GFM, blocos de código, citações e
legendas de figura; descarta menu, breadcrumb, TOC, `pagenav` e SVG; ignora os
stubs `meta refresh`). Se um capítulo ganhar marcação nova que o conversor não
trate, é ali que se corrige — não no arquivo gerado.

## Verificação antes de concluir uma alteração

```bash
cd /home/hermes/manual-omnichannel
python3 tools/build_nav.py && python3 tools/build_llms.py
git status --short                       # deve aparecer só o que você mexeu
grep -rniE "fastcorte|interface real|documento genérico|evidência observada" \
  --include="*.html" . | head             # nada que exponha instância ou autoria
curl -s -A 'Mozilla/5.0' -o /dev/null -w '%{http_code}\n' \
  https://raw.githack.com/ivannhabilis/manual_atenderbem/main/<pagina>.html
```

- Não existe suíte de testes. A verificação é: scripts rodando sem erro, diff só
  com o esperado, página abrindo no navegador e, quando for layout, medindo
  (`document.documentElement.scrollWidth == window.innerWidth`).
- `curl` nesses domínios precisa de User-Agent de navegador; `HEAD` sem UA leva
  403 no raw.githack e um link vivo parece quebrado.
- `raw.githack` e o GitHub Pages têm alguns minutos de cache: para conferir algo
  recém-publicado, use a URL fixada pelo sha do commit.

## Publicar

Ordem permanente: **toda alteração termina commitada e enviada** (o manual não
publicado é manual inexistente).

```bash
./git-push.sh "docs(<tema>): <resumo do que mudou>"
git log origin/main..HEAD --oneline      # deve sair vazio
```

O `git-push.sh` usa o `GITHUB_TOKEN` do arquivo de credenciais local
(`~/.hermes/.env`, fora do repositório) e envia para `main` em
`github.com/ivannhabilis/manual_atenderbem`.

Use as ferramentas padrão do Git; `git add -A` é aceitável aqui porque o
`.gitignore` já cobre o acervo pesado (ver abaixo).

## Ideias que o manual já decidiu (para não contradizê-lo)

- Indicadores: **não existe "número único oficial"**. Painel de indicadores
  (por data de abertura, soma tudo), Histórico de Chats (linha a linha, filtros de
  data de referência) e Relatório de agentes (atribuídos ≠ respondidos ≠
  encerrados) são bases diferentes de propósito. Ver `dashboard.html` §9 e §10 e
  `faq-relatorios-metricas.html`.
- Definição de métrica vem do texto do próprio produto (rótulo, tooltip do
  cabeçalho da grade, dicionário de textos do bundle) — não de suposição.
- O que roda no servidor proprietário (critérios finos de modelo, prompt,
  limiares) não é público nem configurável: o manual declara o comportamento
  observável e a limitação, sem inventar fórmula.
- Automação: o texto de fluxo (linguagem de fluxo) é o que a API usa; o arquivo
  `.ivr` é o que a tela importa/exporta (base64 de um JSON de registro). O botão
  Importar **não** aceita o `.txt`.
- O manual cobre a plataforma até a **versão 14.4**; capítulos de novidades
  (`novidades-14-2.html`, `novidades-14-4.html`) registram o que entrou.

## Limites do ambiente (quando o agente tem só o repositório)

- `enriquecer_dados/` (2,2 GB) não está no git: geradores que leem de lá
  (`build_cubos_page.py`, `build_exemplos.py` etc.) não rodam num clone limpo.
- As capturas de tela em `assets/` são a referência visual; não há navegador nem
  instância acessível num clone limpo, então não tente "confirmar na tela" — e não
  afirme o que não está no manual.
- Segredos e acesso à instância real ficam no ambiente do operador
  (`~/.hermes/.env`, `~/.hermes/secrets/`), fora do repositório.
