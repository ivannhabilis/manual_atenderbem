# Manual Omnichannel — AtenderBem / Habilis

Guia de instrução em formato de blog (HTML estático, responsivo) da plataforma
**AtenderBem** (Habilis — Gestão de Atendimentos).

## Conteúdo

Site estático em HTML + CSS, sem dependências. Cada módulo da plataforma
tem sua própria página, com capturas de tela reais e explicações didáticas.

Páginas:
- `index.html` — página inicial com cards de todos os capítulos
- `dashboard.html` — Dashboard e Indicadores (KPI) e aba Integrations
- `agentes.html` — Agent Dashboard (monitoramento de agentes)
- `produtividade.html` — Monitoramento de Produtividade
- `tarefas.html` — Tarefas (My tasks)
- `chat-interno.html` — Chat Interno
- `contatos.html` — Contatos e Empresas
- `crm.html` — CRM e Funil de Vendas
- `carrinho-sincronizado.html` — Carrinho Sincronizado com CRM
- `tabelas-de-preco.html` — Tabelas de Preço (preço/promoção/estoque/oferta por loja, atacado ou contrato; elemento `setPriceTable` e variáveis `chat_pricetable_*`)
- `base/config/cataloglist/index.html` — Catálogo de Produtos
- `catalogo-campos-adicionais.html` — Campos Adicionais de Produto (campos próprios do catálogo, tipos, importação, API/fluxos e visibilidade para a IA)
- `documentos-a-partir-de-modelo.html` — Documentos a partir de um Modelo (.docx com variáveis; geração por CRM, tarefa ou automação)
- `canais-whatsapp-meta.html` — WhatsApp, Cloud API e Meta
- `canais-whatsapp-uso-custos.html` — Uso e custos da conta WhatsApp por fila (mensagens pagas e gratuitas, custo por categoria, origem do tráfego, desempenho de templates, insights da Meta, valores de referência e rotas `/metausage/*`)
- `campanhas.html` — Campanhas de disparo ativo por template (assistente em quatro etapas, audiência em CSV com a ordem das colunas, opções por botão do template, liberação e agendamento, limite por hora, painel de entrega/resposta e conversão em CRM)
- `webchat-identidade.html` — WebChat V2: identidade do visitante (token de sessão, assinatura HMAC do clientId, modo estrito, vínculos do contato)
- `ia.html` — IA Básica e IA Avançada (inclui novidades dos assistentes v14.1)
- `ia-controle-remoto.html` — Controle remoto da tela pelo assistente (conector `remote-control`, consentimento, modos ver/controlar, 16 ferramentas, gerações de `enabledTools`, limites e licenças)
 - `ia-assistentes-desempenho-custos.html` — Desempenho, versões e custo do assistente (indicadores do painel, histórico de alterações com diff, comparação entre versões, relatório de custo por atendimento/contexto/modelo, endpoints de leitura)
- `integracoes.html` — Integrações e Automações Externas
- `tickets.html` — Tickets (mesa de ajuda / Kanban)
- `tickets-faq.html` — FAQ de Tickets e Automações
- `pesquisas.html` — Pesquisas e Satisfação
- `suporte-visual-remoto.html` — Suporte Visual Remoto
- `suporte-operacional.html` — Playbook de Suporte Operacional
- `pabx.html` + `pabx-*.html` — PABX Fácil / Telefonia VoIP (troncos, rotas, ramais, filas, URAs, horários, custom, CDR, CLI)
- `pabx-simplepbx.html` — SimplePBX (Telefonia Simplificada): capítulo único da telefonia gerenciada dentro da plataforma — desenho da chamada, trilha de configuração em 12 etapas campo a campo (Geral, ramais, troncos, rotas, grupos, filas, URA, assistente de voz, WhatsApp com voz), referência das telas, gravações, CDR, diagnóstico e a API de telefonia. As antigas páginas `pabx-simplepbx-configuracao.html` e `pabx-simplepbx-api.html` continuam no ar como redirecionamento para os anchors `#trilha` e `#api`.
- `assets/simplepbx/` — capturas de tela do SimplePBX usadas no guia de configuração
- `pabx-ura-exemplo-clinica.html` — estudo de caso de URA telefônica completa (clínica fictícia): horário, protocolo, assistente de IA, menu DTMF, consulta a API externa, CRM, tarefa, ticket, notificação e transferência; com fluxograma, explicação bloco por bloco, guia de adaptação e FAQ
- `automacoes/ura-clinica-sorriso.ivr` e `.txt` — o fluxo do estudo de caso para importar (registro em base64) e para ler em linguagem de fluxo
- `entrega/estudo-caso-ura-clinica.html` — versão avulsa do estudo de caso (arquivo único, CSS embutido, funciona offline) para distribuir a parceiros
- `automacoes-elementos.html` — catálogo dos 153 elementos do editor de Fluxo de Automação e URA (o que fazem, campos, ramos, exemplos)
- `automacoes-variaveis.html` — variáveis e expressões do fluxo: sintaxe, operadores, filtros e as 468 variáveis por categoria
- `automacoes-exemplos.html` — exemplos prontos de fluxos (passo a passo, compilados pelo validador do sistema e com arquivo `.ivr` para importar)
- `automacoes/*.ivr` — 57 fluxos prontos para importar na tela Fluxo de Automação e URA (índice em `automacoes/INDICE.txt`)
- `automacoes-*.html` — capítulos por grupo de elementos (mensagens, fluxo/lógica, atendimento, contatos, CRM/carrinho, catálogo/pedidos, tickets, IA, telefonia, pesquisas/WebChat, integrações, tarefas/admin)
- `assets/automacoes/lista-fluxos.png` — print higienizado da tela Fluxo de Automação e URA
- `enriquecer_dados/automacoes/` — fonte do capítulo: catálogo, especificações, variáveis, exemplos e geradores
- `links-compartilhamento.html` — índice dos links públicos (raw.githack): entregáveis avulsos, kits de extensão e todos os capítulos por assunto
- `entrega/extensoes-explicacao.html` — guia guiado avulso: criar sua primeira extensão (imagens embutidas)
- `entrega/tutorial-modelo-documento.html` — tutorial avulso: gerar documento a partir de um modelo (imagens embutidas)
- `relatorios.html` — Relatórios (menu principal)
- `relatorios-personalizados.html` — Relatórios Personalizados (Custom Reports)
- `relatorios-cubos.html` — Relatórios: Cubos, Medidas e Dimensões (catálogo completo das fontes de dados; gerado por `enriquecer_dados/relatorios/build_cubos_page.py`)
- `datastore.html` — Datastore: banco SQLite da instância (elementos `datastoreQuery`/`datastoreScript`, API `datastore_*`, relatórios com fonte SQLite, ferramenta do assistente e concessão para extensões)
- `configuracoes.html` — Configurações (Filas, Usuários, Pausas, Ajuda)
- `extensoes.html` — Extensões (micro-frontends / SDK)
- `extensoes-criar-publicar-instalar.html` — Extensões: criar, publicar, instalar e distribuir
- `webapps.html` — Webapps: editor, manifest, permissões, publicação em CDN, registro na instância e SDK omniWebapp
- `extensoes-bastidores.html` — Extensões: bastidores do projeto (método, armadilhas, regras de ouro)
- `extensoes-tour-guiado.html` — Extensões: tour guiado (nível 2) que roda dentro do produto
- `assets/tour-extensoes.js` — o script do tour (somente leitura) usado na página acima
- `tour-guiado-planejamento.html` — planejamento para levar o tour guiado ao sistema inteiro
- `ext/kit-extensao-exemplo/` — kit de exemplo para criar uma extensão (manifest + tela + guia)
- `backups.html` — Backups e Restauração
- `mural-de-novidades.html` — Mural de Novidades (comunicados internos e públicos, validade, público por perfil, popup no login e API de leitura)
- `novidades-14-4.html` — Novidades das versões 14.3 e 14.4 (webapps, convidados, campos adicionais, Datastore, tabelas de preço, identidade do WebChat, grupos e etapas por resposta)
- `faq.html` — Base de Conhecimento (FAQ): índice dos capítulos de perguntas frequentes
- `faq-canais-conexoes.html` — FAQ: Canais e Conexões (WhatsApp, Instagram, Facebook, Telegram, Webchat, marketplaces)
- `faq-whatsapp-business.html` — FAQ: WhatsApp Business (políticas, limites, cobrança e qualidade da Meta)
- `faq-ia-assistentes.html` — FAQ: IA e Assistentes
- `faq-automacao-fluxos.html` — FAQ: Automação, URA e Fluxos
- `faq-crm-contatos.html` — FAQ: CRM, Contatos e Oportunidades
- `faq-catalogo-vendas.html` — FAQ: Catálogo, Carrinho e Vendas
- `faq-tickets.html` — FAQ: Tickets e SLA (complementa `tickets-faq.html`)
- `faq-relatorios-metricas.html` — FAQ: Relatórios, Painéis e Métricas
- `faq-telefonia-pabx.html` — FAQ: Telefonia e PABX
- `faq-admin-operacao.html` — FAQ: Administração, Operação e Segurança

## Navegação (cabeçalho) e busca

O cabeçalho de todas as páginas é gerado e padronizado por `tools/build_nav.py`
(mega-menu agrupado por tema: Operação, Vendas & CRM, Canais & WhatsApp,
IA & Automação, Suporte & Qualidade, Telefonia (PABX), Relatórios & Gestão,
Configurações & Admin). O mesmo script injeta um índice (TOC) automático em
capítulos com 4+ seções, dá âncoras (`id`) aos títulos e gera o índice de busca
`assets/search-index.js`.

Recursos em runtime (`assets/site.js`):
- busca de assunto (botão "Buscar" no topo, atalho `Ctrl+K`), que pesquisa em
  títulos de capítulo e em todas as seções;
- menu móvel (hambúrguer) abaixo de 900px.

Depois de editar/adicionar páginas ou títulos, reexecute para atualizar menu,
âncoras e índice de busca (é idempotente):

```bash
python3 tools/build_nav.py
```

Pasta `assets/`: folha de estilo (`style.css`) e imagens (capturas reais da plataforma).

## Material em texto para assistentes de IA (ChatGPT / Codex)

- `AGENTS.md` — guia do repositório para agentes de IA (o Codex lê automaticamente): mapa de assuntos, como responder pergunta do produto, regras editoriais e rotina de publicação.
- `llms.txt` — índice no formato llms.txt (temas, capítulos, links e resumos).
- `llms-full.txt` — os 79 capítulos em Markdown, num arquivo único.
- `llm/NN-<tema>.md` — o mesmo conteúdo dividido pelos temas do menu, para anexar em Projetos/GPTs do ChatGPT.
- `llm/INSTRUCOES-CHATGPT.md` — o que anexar e o texto de instruções pronto para colar no ChatGPT.

Os três últimos são gerados por `tools/build_llms.py`. Depois de qualquer edição, a sequência é:

```bash
python3 tools/gerar_links.py
python3 tools/build_nav.py
python3 tools/build_llms.py
```

## Idioma

O conteúdo do manual está em **pt-BR**. A plataforma AtenderBem não possui
seletor de idioma: seus rótulos são fixos e combinam termos em português
("Atualizar", "TMA", "Hoje", "Relatório de…") com alguns em inglês
("Service Interactions", "Queue", "Today"). As capturas de tela refletem a
interface exatamente como ela aparece.

## Como visualizar

Abra `index.html` no navegador, ou sirva localmente:

```bash
cd manual-omnichannel
python3 -m http.server 8000
# acesse http://localhost:8000
```

## Observações

- As capturas de tela foram tiradas em um ambiente com dados de exemplo;
  seus números reais serão diferentes.
- Novos capítulos seguem a convenção de `AGENTS.md` (título, subtítulo,
  chamadas `.callout`, tabelas `table.doc` e figuras com legenda) e entram no
  menu pela lista `GROUPS` de `tools/build_nav.py`.

## Publicação no GitHub Pages (opcional)

Este projeto é um site estático e pode ser publicado via GitHub Pages:
nas configurações do repositório, em *Pages*, escolha a branch `main` e a
pasta raiz (`/`). O `index.html` será a página inicial.

## Catálogo de paths (estrutura de pastas)

`PATHS.md` — catálogo completo dos paths (rotas) do sistema, extraído do
bundle de produção e cruzado com sessão real + MCP. Cada path virou uma
pasta espelhada na raiz do projeto (ex.: `/base/config/userslist` →
`base/config/userslist/`, parâmetros `:id` viram `[id]`). São 124 paths
navegáveis catalogados. As pastas contêm `.gitkeep` e aguardam o conteúdo
do manual (páginas HTML + capturas) por módulo.

