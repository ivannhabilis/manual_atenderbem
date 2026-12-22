# Manual Omnichannel — Operação

> Tema 1 de 9 do Manual Omnichannel (AtenderBem / Habilis). Texto extraído das páginas publicadas em https://ivannhabilis.github.io/manual_atenderbem/ (o HTML equivalente traz as capturas de tela; este arquivo traz o conteúdo escrito).
> Capítulos neste arquivo: 6. Cada capítulo é uma página do site com o mesmo nome.

## Capítulos

- Dashboard e Indicadores (KPI) — https://ivannhabilis.github.io/manual_atenderbem/dashboard.html
- Agent Dashboard (Painel de Agentes) — https://ivannhabilis.github.io/manual_atenderbem/agentes.html
- Monitoramento de Produtividade — https://ivannhabilis.github.io/manual_atenderbem/produtividade.html
- Tarefas (My tasks) — https://ivannhabilis.github.io/manual_atenderbem/tarefas.html
- Chat Interno — https://ivannhabilis.github.io/manual_atenderbem/chat-interno.html
- Contatos e Empresas — https://ivannhabilis.github.io/manual_atenderbem/contatos.html

---

# Dashboard e Indicadores (KPI)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/dashboard.html*

**Resumo.** O painel principal de atendimento. É a primeira tela após o login e também é acessado pelo endereço `/base/reports/kpidashboard`.

> **Observação sobre a plataforma:** na AtenderBem, o endereço de “Dashboard de KPIs” (`/base/reports/kpidashboard`) abre a tela de **Service Interactions** (Interações de Serviço), que reúne os principais indicadores de atendimento. É aqui que você acompanha, em tempo real, o desempenho do dia.

*Figura: Painel de Service Interactions (KPIs) com período “Hoje” e fila “Todas”.*

## 1. Filtros no topo da tela

Antes de ler os números, defina o recorte desejado. Dois filtros aparecem no topo:

| Filtro | O que faz |
|---|---|
| Queue (Fila) | Mostra dados de uma fila específica ou de “All” (todas as filas). |
| Period (Período) | Define o intervalo de tempo, por exemplo “Today” (Hoje). |

Após ajustar os filtros, clique no botão **Atualizar** para aplicar.

## 2. Cartões de KPI (Indicadores principais)

Cada cartão mostra o valor atual e a variação em relação a um período anterior (seta verde = alta, vermelha = queda, azul = estável).

| Indicador | Significado |
|---|---|
| Service Interactions | Total de interações de atendimento no período. |
| Unique customers | Clientes únicos atendidos. |
| Messages sent | Mensagens enviadas pela equipe. |
| Messages received | Mensagens recebidas dos clientes. |
| Avg. services / agent | Média de atendimentos por agente. |
| TMA | Tempo Médio de Atendimento (formato HH:MM:SS). |

> **Dica:** o anel circular verde (100%) exibido no topo é um indicador de meta/ocupação. Os valores variam conforme o período selecionado.

## 3. Gráfico de contatos por hora

A barra roxa mostra a distribuição dos contatos ao longo do dia (00h a 23h). Você pode alternar entre duas visões:

- **Contacts per hour** — contatos por hora do dia.
- **Contacts per day of the month** — contatos por dia do mês.

Na legenda, as cores representam os tipos de contato: **Chats**, **Calls** (ligações) e **Abandoned** (abandonados).

## 4. Gráficos de distribuição (pizza)

Dois gráficos de pizza permitem visualizar de onde vêm os atendimentos:

- **Services by queue** vs **Services by channel** — atendimentos por fila ou por canal (ex.: TG do Ivann, IvannCorporativo, Lex Digital - Teste, TESTES_robson).
- **Services by IVR filter** vs **Services by closure** — atendimentos por filtro de URA (IVR) ou por tipo de encerramento.

## 5. Tabela de agentes

Na parte inferior, uma tabela detalha o desempenho por atendente:

| Coluna | Descrição |
|---|---|
| Agent | Nome do atendente. |
| Service Interactions | Quantidade de atendimentos. |
| Days | Dias com atividade no período. |
| Avg. Serv. / Day | Média de atendimentos por dia. |
| Messages Sent | Mensagens enviadas. |
| Messages Received | Mensagens recebidas. |
| TMA | Tempo médio de atendimento do agente. |

Os cabeçalhos das colunas são clicáveis para ordenação.

## 6. Passo a passo — leitura diária do dashboard

1. Faça login na plataforma AtenderBem com suas credenciais de acesso.
2. Confirme os filtros **Queue = All** e **Period = Today**.
3. Observe os cartões de KPI e as setas de variação.
4. Analise o pico de contatos no gráfico “por hora” para dimensionar a equipe.
5. Verifique a tabela de agentes para identificar gargalos de TMA.
6. Clique em **Atualizar** a qualquer momento para refrescar os dados.

> **Atenção:** os dados deste manual foram capturados em um ambiente com poucos atendimentos de exemplo. Seus números reais serão diferentes — o importante é entender o que cada indicador representa.

## 7. Aba Integrations (Mensagens)

Na mesma tela de Service Interactions, há a aba **Integrations**, que monitora o desempenho de envio de mensagens pelas integrações (ex.: WhatsApp/API).

*Figura: Aba Integrations com métricas de mensagens e tabela por integração/fila.*

### Métricas de mensagens

- **Total messages** — total de mensagens processadas.
- **Sent successfully** — envios com sucesso.
- **Problems with the number** — problemas com o número.
- **Other issues** — outros problemas.
- **Total failures** — total de falhas.
- **Messages replied** — mensagens respondidas.

O gráfico "Messages per hour" (ou "per day of the month") mostra **Submissions**, **Replies** e **Failures** ao longo do dia.

### Tabela de integrações

Colunas: **Integration**, **Queue**, **Sends**, **Failures**, **Responses**. Abaixo, um gráfico de "Submissions by integration" / "Replies by integration".

## 8. Opções de filtro e recortes comparáveis

O filtro de **Fila** aceita todas as filas, uma fila específica ou múltiplas filas ao mesmo tempo. O filtro de **Período** oferece os recortes abaixo:

| Recorte | Uso operacional |
|---|---|
| Hoje / Ontem | Acompanhamento diário e comparação imediata. |
| Esta semana / Semana anterior | Comparação entre ciclos semanais completos ou em andamento. |
| Este mês / Mês anterior | Acompanhamento de volume e desempenho mensal. |
| Últimos 30 dias / Últimos 365 dias | Análise de tendência em janelas móveis. |
| Personalizado | Conciliação de um intervalo definido pela operação. |

> **Boa prática de comparação:** mantenha o mesmo conjunto de filas e o mesmo critério de período ao comparar resultados. Depois de alterar qualquer recorte, use **Atualizar** antes de registrar os números.

## 9. Regras de contabilização dos indicadores

O Dashboard inicial tem como referência a **data de abertura** do atendimento. Essa regra explica diferenças legítimas entre esta tela, o Painel de Agentes e o Histórico de Chats.

| Dado | Como é contabilizado |
|---|---|
| Atendimentos | Atendimentos abertos dentro do período selecionado, inclusive os que permaneceram na espera ou foram encerrados automaticamente. |
| Clientes únicos | Cada cliente é contado uma vez, mesmo que tenha interagido mais de uma vez no recorte. É por isso que "Clientes únicos" e "Atendimentos" mostram números diferentes na mesma tela, com os dois corretos. |
| Mensagens enviadas | Inclui mensagens manuais e respostas automáticas enviadas pelo sistema. |
| Mensagens recebidas | Soma tudo o que o cliente enviou no período, inclusive mensagens que chegaram fora do horário e não geraram atendimento. |
| TMA | Considera atendimentos abertos e encerrados integralmente dentro do período filtrado. |
| Atendimentos por canal | Filas do mesmo tipo de canal são agrupadas em um único elemento do gráfico. |
| Linha sem agente | Reúne tudo o que passou pelo período sem chegar a um atendente: espera, encerramento por robô, regra do sistema ou timeout da URA. Costuma ser a maior linha da tabela e não tem equivalente direto na soma por agente — em um recorte real de 30 dias, ela concentrou 147 de 269 atendimentos. |
| Atribuídos, respondidos e encerrados | São três contadores diferentes por agente: atendimentos atribuídos (chegaram a ele), respondidos (ele respondeu, mesmo sem encerrar) e encerrados (ele fechou). O mesmo atendimento pode entrar em um e não nos outros; nenhum dos três é a "soma" dos demais. |
| Card x soma da tabela | O cartão de Atendimentos e a soma das linhas da tabela podem divergir em uma ou duas unidades no mesmo recorte, porque a tabela tem a linha sem agente e agrupa por responsável. Divergência de 1 ou 2 no mesmo período é esperada. |

## 10. Como conciliar Dashboard, Agentes e Histórico

| Tela | Critério principal | Use para |
|---|---|---|
| Dashboard inicial | Data de abertura; soma tudo, com ou sem agente | Medir novas demandas geradas no período. |
| Tabela de agentes do Dashboard | Atendimentos por responsável, com a linha "sem agente" separada | Ver a distribuição por pessoa e quanto ficou sem responsável. |
| Painel de Agentes | Encerramentos realizados pelo agente no dia, independentemente da data de abertura | Avaliar o ritmo e a produtividade atual da equipe. |
| Histórico de Chats | Escolha da Referência: data de abertura ou de fechamento | Auditar e conciliar os totais, linha a linha. |
| Relatório de agentes | Atribuídos, respondidos e encerrados, cada um com sua regra | Avaliar desempenho individual com os três contadores separados. |

Quando os números não fecham, quase sempre é um destes sete motivos — na ordem em que vale a pena conferir:

1. **Referência de data diferente.** No Histórico de Chats, "Data de abertura" e "Data de fechamento" respondem a perguntas diferentes: um atendimento aberto no fim do período e fechado depois conta só na abertura; um atendimento antigo resolvido agora conta só no fechamento. Em um recorte real de 30 dias, a abertura listou 269 atendimentos e o fechamento, 261 — os dois certos.
2. **Atendimentos ocultos.** O widget *terminate* da URA/Automação pode marcar atendimentos como ocultos. Eles entram no Dashboard, mas **ficam fora do Histórico de Chats** até marcar "Mostrar ocultos". Sem marcar essa opção, o relatório nunca vai reproduzir o painel.
3. **A linha "sem agente".** No Dashboard ela é explícita e costuma ser enorme (espera, robô, timeout). No Histórico esses atendimentos aparecem como linhas sem responsável: se você filtrar por um agente ou somar só as colunas de agente, eles desaparecem da conta.
4. **Clientes únicos contra atendimentos.** Uma pessoa que chamou cinco vezes é 1 cliente único e 5 atendimentos. Comparar "Clientes únicos" com o total de linhas do Histórico dá errado por definição.
5. **Ativos e passivos.** Ativo é quando o cliente escreveu primeiro; passivo é quando a empresa iniciou (disparo, template, campanha) e o cliente respondeu depois. O Dashboard soma os dois; no Histórico, o filtro "Tipo" permite separá-los — e separá-los muda o total.
6. **Atribuído, respondido e encerrado.** São três contadores por agente. Somar "atribuídos" e comparar com a coluna "encerrados" nunca vai bater, nem deveria.
7. **Dia em curso.** O período "Hoje" ainda está sendo escrito: cada mensagem trocada muda o número. Para comparar painel e relatório, use um período já encerrado (ontem, semana passada, mês fechado).

> **Receita prática de conciliação.** Escolha um período fechado; no Histórico de Chats, marque "Mostrar ocultos" e selecione a **Referência** igual à do painel (data de abertura, para comparar com o Dashboard); conte a linha "sem agente" junto com os agentes; e compare **atendimentos com atendimentos** e **clientes únicos com clientes únicos**. Se ainda houver diferença, comece pela linha sem agente — é onde ela costuma estar.

> **Para explicar ao cliente.** "O painel mostra quantas conversas começaram no período, somando também as que foram atendidas por robô ou encerradas automaticamente. O relatório mostra conversa por conversa, e nele você escolhe se a busca é pela data em que a conversa começou ou pela data em que terminou. Por isso os totais são diferentes entre as telas — e cada um está correto para a pergunta que responde."

> **Totais diferentes não indicam necessariamente erro:** confira primeiro a referência de data (abertura x fechamento), o "Mostrar ocultos", a linha sem agente e as filas selecionadas. Não existe hoje um "número único oficial" entre as telas: o Dashboard é um agregado e o Histórico é o registro linha a linha. Para auditar, use o Histórico como fonte de conferência.

---

# Agent Dashboard (Painel de Agentes)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/agentes.html*

**Resumo.** Acompanhe, em tempo real, o status e os indicadores de cada atendente da sua equipe.

*Figura: Tela “Dashboard and Indicators” com a aba Agents ativa e filtros de busca.*

## 1. O que é esta tela

O **Agent Dashboard** é a área de monitoramento da equipe. Ela mostra quem está logado, em pausa ou atendendo, e reúne indicadores de produtividade.

## 2. Abas disponíveis

No topo da área, há abas que alternam a visão do painel:

- **Agents** — lista e status dos atendentes.
- **Productivity** — indicadores de produtividade.
- **Service Interactions** — interações de atendimento.
- **Tickets** — visão de tickets por agente.

## 3. Filtros e busca

| Controle | Função |
|---|---|
| Filter (funil) | Campo de filtro rápido da visão. |
| Filter: Agents | Seleciona o recorte (ex.: Agents). |
| Search | Busca por nome ou termo do agente. |
| State: All | Filtra por estado do agente (todos, online, pausa etc.). |

## 4. Tabela de agentes

A tabela traz colunas para monitorar a operação momento a momento:

- **Agent** — nome do atendente (com ordenação).
- **Now** — bloco com status atual: telefone, chat, tarefas (clipboard), logado e pausa.
- **Today** — consolidado do dia para os indicadores acima.
- **Roles** — funções/cargos atribuídos ao agente.

> **Indicadores de estado:** os quatro círculos coloridos no canto superior mostram contagens de agentes em diferentes estados (offline, ocupado, disponível etc.). Use o filtro *State* para isolar um grupo.

## 5. Quando usar

- Para ver quem está **logado** e quem está em **pausa** agora.
- Para acompanhar a **produtividade** da equipe ao longo do dia.
- Para identificar agentes sem atividade ou sobrecarregados.

## 6. Diferença entre “Agora” e “Hoje”

| Métrica | Leitura correta |
|---|---|
| Chats agora | Quantidade de chats abertos e em andamento sob responsabilidade do agente no momento da consulta. |
| Chats atendidos hoje | Total de chats que o agente encerrou no dia, mesmo quando o atendimento havia sido aberto em data anterior. |

> **Conciliação:** o total diário do Painel de Agentes mede encerramentos feitos pelo agente. Por isso, pode ser diferente do Dashboard inicial, que usa a data de abertura do atendimento. Veja o detalhamento em Dashboard e Indicadores e em Relatórios.

## 7. Capacidade e regras de distribuição

O campo **Número Máximo de Atendimentos** controla o recebimento de novos chats automáticos da fila. A verificação soma todos os atendimentos abertos do agente, sem distinguir origem.

| Situação | Comportamento da distribuição |
|---|---|
| Limite atingido | Se o total de chats abertos for igual ou maior que o limite individual, o agente não recebe novos chamados automáticos da fila. |
| Origens contabilizadas | Entram na conta atendimentos vindos da fila, reaberturas, transferências e preferências. |
| Agendamento reaberto com agente original disponível | O atendimento volta prioritariamente ao agente que fez o fechamento inicial, mesmo que ele já tenha atingido ou ultrapassado o limite. |
| Agendamento reaberto com agente original indisponível | O chat entra na espera comum e respeita as regras e os limites padrão ao ser distribuído a outro agente. |
| Captura manual com “Limitar atendimentos puxados” habilitado | O sistema bloqueia a captura quando o agente já atingiu o teto individual. |
| Captura manual com a opção desabilitada | O limite individual não é aplicado à captura manual. |

### Atendimentos travados

| Permissão | Efeito |
|---|---|
| “Ignorar limites para atendimentos travados” ativada | O atendimento travado é entregue prioritariamente, ignorando o limite da fila e o limite individual. |
| Permissão desativada | O atendimento travado respeita os dois limites e aguarda a liberação de capacidade quando agente ou fila estiverem saturados. |

> **Capacidade aparente acima do limite:** antes de tratar como falha, verifique se houve reabertura agendada para o agente original, atendimento travado com permissão para ignorar limites ou captura manual sem limitação.

## 8. Estados de produtividade

Quando o módulo de monitoramento de produtividade está habilitado e configurado, a aba **Productivity** classifica a atividade em tempo real com base no perfil de scoring, nos sites e aplicativos abertos e na interação com o computador.

| Estado | Critério documentado |
|---|---|
| Produtivo | Score entre 71 e 100. |
| Atenção | Score entre 51 e 70. |
| Improdutivo | Score entre 0 e 50. |
| Ocioso / Ausente | Cerca de dois minutos sem movimento do mouse ou digitação. |
| Mídia | Reprodução de mídia na tela principal; é uma exceção à classificação automática de ociosidade. |

Quando há múltiplas penalidades ao mesmo tempo, elas não são somadas: o sistema aplica somente a regra de maior impacto. O perfil de scoring deve ser compatível com as ferramentas usadas por cada equipe.

> **Não confunda estados:** disponibilidade operacional (online, em pausa, ocupado) e classificação de produtividade (produtivo, atenção, improdutivo, ausente ou mídia) respondem a perguntas diferentes e devem ser analisadas em conjunto.

> **Requisitos (conforme o material de origem):** o módulo é **exclusivo da versão Desktop** e o monitoramento roda por um aplicativo que deve ser executado nas máquinas monitoradas. No cadastro do usuário, é preciso ativar a permissão *“Habilitar monitoramento de produtividade”* e vincular um *Perfil de Scoring* na aba de monitoramento. Detalhes de configuração em Monitoramento de Produtividade.

## 9. Relatórios de produtividade no Painel e Indicadores

O material de origem descreve dois relatórios analíticos acessíveis em `Painel e Indicadores`: **Produtividade - Equipe** (visão consolidada) e **Produtividade - Agente** (visão individual). Ambos contam com filtros de período (ex.: este mês, últimos 7 dias, personalizado) e botão *Atualizar*.

### 9.1. Produtividade - Equipe (visão consolidada)

| Bloco | O que apresenta |
|---|---|
| KPIs gerais | Score médio da equipe; composição de tempo (Produtivo, Atenção, Improdutivo, Ausente, Mídia); horas produtivas; tempo logado; agentes em risco (score médio abaixo de 40); total de agentes monitorados. |
| Tendência diária do score | Evolução da média diária da equipe ao longo do período, para identificar quedas atípicas ou picos de rendimento. |
| Distribuição de scores | Quantos agentes estão em cada faixa (0–20, 20–40, 40–60, 60–80, 80–100). |
| Calendário de produtividade | Mapa de calor mensal com a pontuação média do time por dia, colorido conforme o nível atingido. |
| Ranking de agentes | Agente, score, % de cada estado, tempo logado, melhor streak e trocas de contexto. |
| Aplicativos mais utilizados | Aplicativo/processo, tempo total, divisão de tempo por categoria e score médio da aplicação. |
| Distribuição de tempo por agente | Barras empilhadas 100% comparando a proporção de cada estado entre os colaboradores. |

### 9.2. Produtividade - Agente (visão individual)

| Bloco | O que apresenta |
|---|---|
| KPIs gerais | Score médio, distribuição percentual de tempo por estado, tempo logado, melhor streak e trocas de contexto. |
| Tendência e distribuição diária | Flutuação diária do score e proporção de tempo por data; calendário com melhor e pior dia do período. |
| Métricas detalhadas | Streak produtivo e improdutivo (com data), automações executadas, capturas e os apps mais produtivo e mais improdutivo. |
| Aplicativos mais utilizados | Tempo total por programa, com horas produtivas, de atenção, improdutivas, média diária e score do aplicativo. |
| Detalhamento diário | Histórico dia a dia com score do dia, horas por categoria, total logado, streak produtivo, trocas de contexto, mídia e automações. |

> **Interpretação combinada:** use o Painel de Agentes para a leitura *em tempo real* e os relatórios de produtividade para a leitura *histórica e comparativa*. O detalhamento completo dos conceitos (scores, streaks, trocas de contexto e governança) está em Monitoramento de Produtividade.

## 10. Rotina de supervisão

1. Filtre o estado operacional para localizar agentes disponíveis, ocupados, em pausa ou offline.
2. Compare **Chats agora** com o limite individual antes de concluir que há sobrecarga.
3. Confira as exceções de distribuição quando a carga estiver acima do teto configurado.
4. Use **Chats atendidos hoje** para acompanhar encerramentos e o Dashboard inicial para medir novas demandas.
5. Se o monitoramento estiver habilitado, interprete o estado de produtividade conforme o perfil de scoring da equipe, não de forma isolada, e confirme tendências nos relatórios por equipe e por agente.

---

# Monitoramento de Produtividade

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/produtividade.html*

**Resumo.** Configure os critérios de atividade, acompanhe equipe e agentes e relacione os sinais do Desktop ao tempo apontado em Tarefas.

> **Escopo e versão da fonte:** o módulo é documentado a partir da versão **12.0.1** e é exclusivo da **versão Desktop**. A interface e a disponibilidade podem variar em versões posteriores ou conforme as permissões da instância. Confirme os nomes exibidos no seu ambiente antes de publicar uma política operacional.

## 1. O que o módulo mede — e o que não mede

O Monitoramento de Produtividade coleta, na máquina em que o aplicativo Desktop está em execução, sinais sobre aplicações e janelas, estado de uso e interação com o computador. Esses sinais são comparados com regras e perfis de scoring definidos pela organização, gerando um score e estados operacionais.

| Componente | Função | Leitura correta |
|---|---|---|
| Aplicações | Relaciona executáveis detectados nas máquinas monitoradas. | Mostra qual software foi identificado; sua relevância depende do cargo e do contexto. |
| Regras de Matching | Compara título de janela, nome do processo ou ambos com padrões configurados. | Permite diferenciar usos dentro de uma mesma aplicação, como sites abertos no navegador. |
| Perfis de Scoring | Agrupa aplicações e regras com pontuações, penalidades e automações. | Representa o conjunto de critérios aplicável a uma função ou equipe. |
| Painel de Produtividade | Exibe o estado atual da equipe no Painel de Agentes. | É uma leitura em tempo real baseada na configuração vigente. |
| Relatórios | Consolidam score, tempo, aplicativos, streaks e trocas de contexto. | Servem para analisar tendências no período, não para concluir intenção individual. |
| Tarefas | Registra atividades, responsáveis, prazos, progresso e tempo apontado no cronômetro. | É evidência de execução declarada em um processo; complementa, mas não substitui, o monitoramento. |

> **Limite de interpretação:** score, tempo em aplicativo, ociosidade e trocas de contexto são sinais técnicos. Isoladamente, eles não medem qualidade, complexidade, criatividade, atendimento fora do computador nem o resultado entregue.

## 2. Requisitos e ativação no Desktop

### 2.1 Preparar a máquina monitorada

Segundo o manual do módulo, o aplicativo é distribuído como um pacote portátil: não há um instalador tradicional, mas é necessário baixar, descompactar e executar o programa em cada máquina que será monitorada.

1. **Confirme a versão e o escopo.** Verifique se a instância oferece o módulo a partir da versão documentada (12.0.1) e se o colaborador utilizará a versão Desktop.
2. **Baixe o aplicativo.** Use o endereço indicado no acervo oficial: [files.atenderbem.com/omni-app-final.zip](https://files.atenderbem.com/omni-app-final.zip). Como links de distribuição podem mudar, valide a origem com o suporte antes de implantar em massa.
3. **Descompacte o arquivo.** Extraia o conteúdo para uma pasta permitida na máquina.
4. **Execute o aplicativo.** Inicie o programa extraído para ativar a coleta.
5. **Autorize no firewall.** Confirme a permissão solicitada pelo sistema operacional, de acordo com a política de segurança da empresa.
6. **Informe a instância.** Preencha a identificação/endereço da instância solicitado pelo aplicativo, sem registrar credenciais em documentação ou chamados.
7. **Autentique o usuário.** Entre no aplicativo com o usuário e a senha correspondentes. Não compartilhe contas entre colaboradores.

### 2.2 Habilitar e vincular o usuário

1. **Prepare as regras.** Cadastre ou revise Aplicações, Regras de Matching e o Perfil de Scoring adequado à função.
2. **Abra o cadastro.** Acesse as configurações individuais do Agente ou Supervisor.
3. **Ative a permissão.** Na aba **Permissões**, habilite a opção **Habilitar monitoramento de produtividade**.
4. **Escolha o perfil.** Na aba **Monitoramento**, vincule o Perfil de Scoring que representa o trabalho desse usuário.
5. **Defina automações de estado.** Se necessário, associe fluxos aos estados Improdutivo, Atenção, Ausente, Ausente (Reproduzindo Mídia) e ao Relatório Diário.
6. **Valide a coleta.** Com o Desktop aberto e autenticado, confirme no Painel de Agentes se o usuário e seu estado aparecem; depois use **Atualizar** nos relatórios para sincronizar os dados mais recentes.

> **Ordem recomendada:** configure primeiro os critérios, depois vincule o perfil ao usuário. Ativar a coleta sem um perfil coerente pode produzir uma leitura tecnicamente válida, porém inadequada à função exercida.

## 3. Configuração de Aplicações

A seção **Aplicações** lista executáveis identificados pelo monitoramento. O manual informa que uma Inteligência Artificial atribui inicialmente uma pré-definição de score e penalidades; todos esses valores são editáveis e devem ser revisados conforme as diretrizes da operação.

### 3.1 Identificação e classificação

| Campo | Significado | Cuidados |
|---|---|---|
| Nome | Nome do executável detectado no Desktop do agente. | Confirme se o processo corresponde de fato ao aplicativo esperado. |
| Publisher | Empresa responsável pela publicação do aplicativo. | Use como apoio de identificação, não como prova isolada de finalidade. |
| Classificação | Categoria geral: Produtivo, Neutro ou Improdutivo. | A mesma ferramenta pode ter usos diferentes por equipe. |
| Title Matching | Habilita regras de matching por título de janela para a aplicação. | Ative quando for necessário distinguir páginas, sistemas ou contextos no mesmo programa. |
| Marcar como suspeito | Sinaliza a aplicação para revisão e monitoramento. | Trate o marcador como triagem; ele não comprova uso indevido. |

### 3.2 Scores e estados da janela

| Configuração | Quando é aplicada | Exemplo de leitura |
|---|---|---|
| Score em Foco | Quando o aplicativo ou site está aberto e sendo usado ativamente. | Valoriza a ferramenta principal da atividade. |
| Penalidade Visível | Quando está visível na tela, mas sem uso ativo. | Diferencia uma janela exposta de uma janela em foco. |
| Penalidade Minimizado | Quando permanece minimizado na barra de tarefas. | Registra o estado sem presumir interação ativa. |
| Penalidade Reproduzindo Mídia | Quando reproduz áudio ou vídeo, visível ou minimizado. | Permite tratar mídia conforme a finalidade definida no perfil. |

Aplicações também podem disparar fluxos diferentes para os estados **Em Foco**, **Visível**, **Minimizado** e **Reproduzindo Mídia**. O **Cooldown**, em segundos, determina quanto o sistema aguardará antes de disparar novamente o mesmo fluxo.

## 4. Regras de Matching

As Regras de Matching definem quais sites ou contextos serão reconhecidos e como serão pontuados. Elas são especialmente úteis quando vários trabalhos acontecem dentro de um navegador ou de uma aplicação compartilhada.

| Campo | Como configurar |
|---|---|
| Nome | Use um nome claro que identifique o site, sistema ou finalidade da regra. |
| Tipo de Match | Escolha como o sistema comparará a aplicação ou o site com a regra. |
| Padrão | Informe os termos ou links considerados. Para vários valores, separe-os com barra vertical ( `\|` ). |
| Alvo | Defina se a busca ocorrerá no título da aba/janela, no nome do processo ou em ambos. |
| Case Sensitive | Ative somente quando maiúsculas e minúsculas precisarem ser diferenciadas. |
| Prioridade | Controle a ordem de avaliação: regras de maior prioridade são verificadas primeiro. |
| Scores e automações | Defina score em foco, penalidades por estado, fluxos correspondentes e cooldown, com a mesma lógica usada em Aplicações. |

> **Evite regras amplas:** um padrão genérico pode classificar contextos diferentes como se fossem iguais. Valide título, processo, diferenciação de maiúsculas/minúsculas e prioridade com cenários reais antes de usar os resultados na gestão.

## 5. Perfis de Scoring

Um perfil reúne critérios adequados a um escopo de trabalho. O próprio manual sugere perfis distintos para áreas como Vendas, Suporte e Marketing, pois as ferramentas necessárias variam por função.

1. **Crie um Novo Perfil.** Informe um nome descritivo e, opcionalmente, uma descrição que explique o público e o objetivo.
2. **Abra Ver Scores.** Use essa opção para escolher as regras que integrarão o perfil.
3. **Use Adicionar Score.** Vincule uma Aplicação ou Regra de Matching já cadastrada.
4. **Defina o comportamento.** Ajuste pontuações, penalidades e fluxos de automação para cada cenário de uso daquela ferramenta.
5. **Vincule aos usuários.** Aplique o perfil na aba Monitoramento de cada Agente ou Supervisor correspondente.
6. **Faça uma calibração.** Compare o resultado com tarefas, escala e contexto operacional; corrija classificações ou regras antes de ampliar o uso.

### 5.1 Checklist de desenho do perfil

- O perfil corresponde à função real e não apenas ao departamento nominal?
- Ferramentas de apoio, treinamento, comunicação e pesquisa foram classificadas com contexto?
- Aplicações compartilhadas possuem matching suficiente para separar finalidades?
- Prioridades resolvem sobreposições entre regras mais gerais e mais específicas?
- Penalidades e automações foram testadas sem gerar alertas repetitivos?
- Exceções previstas, como reuniões, mídia de treinamento e trabalho fora do Desktop, foram documentadas?

## 6. Score, faixas, ociosidade e mídia

O sistema avalia a aplicação em foco em relação às aplicações em segundo plano. Quando mais de uma penalidade é detectada, elas **não são cumulativas**: somente a regra de maior impacto, isto é, a maior penalidade, é aplicada.

| Faixa ou estado | Classificação | Interpretação operacional |
|---|---|---|
| 0 a 50 | 🔴 Improdutivo | O conjunto de regras vigente resultou em baixa pontuação. Revise aplicação, contexto e tarefa antes de concluir a causa. |
| 51 a 70 | 🟡 Atenção | Faixa intermediária, associada no relatório a aplicações secundárias ou neutras. |
| 71 a 100 | 🟢 Produtivo | Uso classificado como aderente às aplicações e atividades de alta relevância do perfil. |
| Cerca de 2 minutos sem mouse ou teclado | ⚪ Ocioso / Ausente | Ausência de interação detectada; não significa necessariamente ausência de trabalho. |
| Mídia na tela principal sem interação | 🔵 Mídia | Exceção à ociosidade quando há reprodução de áudio ou vídeo. |

> **Duas divisões diferentes:** a classificação operacional usa as faixas **0–50**, **51–70** e **71–100**. Já o gráfico **Distribuição de Scores** do relatório de equipe agrupa agentes em intervalos analíticos **0–20, 20–40, 40–60, 60–80 e 80–100**. Não trate os intervalos do gráfico como novos estados.

No relatório de equipe, **Agentes em Risco** é a quantidade de membros com score médio **abaixo de 40** no período selecionado. Esse limiar é um indicador específico do painel e não altera a faixa geral “Improdutivo”, que vai de 0 a 50.

## 7. Painel em tempo real e relatório da equipe

### 7.1 Painel de Produtividade no Painel de Agentes

O Painel de Produtividade fica dentro do **Painel de Agentes** e mostra informações da equipe em tempo real. O estado de cada agente é calculado com as regras e o Perfil de Scoring previamente vinculados. Use-o para acompanhamento do momento atual; para tendências e comparação por período, consulte os relatórios.

### 7.2 Produtividade - Equipe

A visão consolidada permite comparar colaboradores, observar a distribuição de tempo e identificar os softwares mais usados. Há filtros de **Período**, como Este mês, Últimos 7 dias e personalizado, além do botão **Atualizar**.

| Bloco | Conteúdo | Como usar |
|---|---|---|
| KPIs gerais | Score Médio (0–100), Horas Produtivas, Tempo Logado, Agentes em Risco e Total de Agentes. | Faça a leitura inicial do período e valide se o universo de agentes está correto. |
| Composição de tempo | Percentuais em Produtivo, Atenção, Improdutivo, Ausente e Mídia. | Observe mudanças de composição entre períodos equivalentes. |
| Tendência diária | Evolução da média diária do score. | Localize quedas e picos para investigar contexto, escala, incidentes ou mudanças de perfil. |
| Distribuição de scores | Quantidade de agentes nas faixas 0–20, 20–40, 40–60, 60–80 e 80–100. | Avalie dispersão e consistência; não confunda com as três classificações operacionais. |
| Calendário de produtividade | Mapa de calor mensal com o score médio do time por dia. | Compare dias equivalentes e considere feriados, treinamentos e escalas. |
| Ranking de agentes | Agente, Score, percentuais por estado, Tempo Logado, Melhor Streak e Trocas Ctx. | Use como ponto de investigação, nunca como diagnóstico automático de desempenho. |
| Aplicativos mais utilizados | Aplicativo/Processo, Tempo Total, divisão por estado e Score Médio da Aplicação. | Encontre classificações incoerentes e necessidades de ajuste no perfil. |
| Tempo por agente | Barras horizontais 100% empilhadas com os cinco estados. | Compare proporções sem ignorar diferenças de jornada ou função. |

## 8. Relatório individual do agente

**Produtividade - Agente** detalha um colaborador por dia e permite investigar hábitos de foco, trocas de contexto e uso de ferramentas. Use o mesmo período e a mesma versão de perfil quando for comparar resultados.

| Bloco | O que apresenta |
|---|---|
| KPIs | Score Médio, percentuais em Produtivo/Atenção/Improdutivo/Ausente/Mídia, Tempo Logado, Melhor Streak e Trocas de Contexto. |
| Tendência e distribuição diária | Flutuação do score e colunas empilhadas com a proporção de tempo por data. |
| Calendário | Score diário mensal, com identificação automática do Melhor Dia e Pior Dia do período. |
| Métricas detalhadas | Streak Produtivo, Streak Improdutivo, Automações, Capturas, App Mais Produtivo e App Mais Improdutivo. |
| Aplicativos mais utilizados | Tempo total, horas por classificação, média diária de uso e score atribuído a cada aplicativo. |
| Detalhamento diário | Data, Score do Dia, tempos por estado, Total Logado, Streak Prod., Trocas Ctx., Mídia e Automações. |

### 8.1 Como interpretar streaks e trocas de contexto

- **Melhor Streak:** maior sequência ininterrupta classificada como trabalho produtivo.
- **Streak Produtivo:** recorde de minutos em foco contínuo, acompanhado da data de ocorrência.
- **Streak Improdutivo:** maior período contínuo classificado em atividades improdutivas, também com a data.
- **Trocas de Contexto:** quantidade ou média de alternâncias entre janelas e aplicações; pode indicar multitarefa, mas também um fluxo legítimo que exige consultar vários sistemas.

> **Leitura conjunta:** um streak longo pode refletir concentração, mas não garante qualidade. Muitas trocas podem refletir dispersão ou simplesmente o processo normal de atender, consultar CRM, registrar uma tarefa e responder ao cliente. Cruze a métrica com o trabalho realizado.

## 9. Aplicativos, automações e capturas

### 9.1 Aplicativos nos relatórios

A visão de equipe consolida o uso de cada aplicativo por todos os agentes; a visão individual mostra o uso pelo agente selecionado e sua média diária. O score exibido para uma aplicação depende das regras configuradas. Se uma ferramenta aparece no extremo produtivo ou improdutivo sem representar o trabalho real, revise Aplicações, Matching, prioridade e Perfil de Scoring.

### 9.2 Automações vinculadas ao monitoramento

Os fluxos podem ser associados tanto ao estado de uma aplicação/regra quanto ao estado geral do usuário. O módulo fornece variáveis exclusivas na aba **Monitoramento**:

| Variável | Conteúdo documentado | Uso recomendado |
|---|---|---|
| `pm_trigger_reason` | Motivo que disparou a automação. | Crie condições e caminhos diferentes em um único fluxo conforme a origem do gatilho. |
| `pm_current_score` | Score atual de produtividade do usuário. | Ramifique o fluxo por pontuação, preservando contexto e limites de repetição. |

1. **Defina o objetivo.** Escolha uma ação útil e proporcional, como registrar um evento ou orientar revisão da configuração.
2. **Selecione o gatilho.** Associe o fluxo a Em Foco, Visível, Minimizado ou Reproduzindo Mídia; ou aos estados gerais disponíveis no cadastro do usuário.
3. **Use variáveis de monitoramento.** Avalie `pm_trigger_reason` e/ou `pm_current_score` em condições para evitar duplicar fluxos.
4. **Configure o Cooldown.** Determine em segundos o intervalo até uma nova execução do mesmo fluxo.
5. **Teste cenários.** Verifique foco, segundo plano, minimização, mídia, ausência e retomada antes de aplicar a toda a equipe.
6. **Acompanhe o resultado.** Consulte os contadores de Automações nos relatórios e ajuste regras que estejam disparando em excesso.

### 9.3 Capturas de tela e gravação de vídeo

O editor de automações do módulo inclui elementos de **captura de tela** e **gravação de vídeo**, capazes de registrar visualmente a atividade no momento da execução do fluxo. O relatório individual apresenta o total de **Capturas** no período.

> **Privacidade e segurança:** capture apenas quando houver finalidade definida, base organizacional apropriada, comunicação transparente e controle de acesso. Limite retenção e consulta, evite registrar dados pessoais ou credenciais e nunca compartilhe imagens do colaborador em canais abertos. O contador de capturas não informa, sozinho, conteúdo, motivo ou legitimidade.

## 10. Relação entre Produtividade e Tarefas

Os dois módulos observam dimensões diferentes. O monitoramento classifica sinais do uso do Desktop; Tarefas registra o compromisso operacional e o tempo apontado pelo agente. Uma análise responsável cruza essas dimensões sem esperar igualdade entre elas.

| Dimensão | Monitoramento de Produtividade | Tarefas |
|---|---|---|
| Origem | Sinais coletados automaticamente no aplicativo Desktop. | Cadastro manual, CRM ou automação. |
| Unidade principal | Score, estado, duração em aplicativos, streaks e trocas de contexto. | Tarefa, responsável, prazo, progresso, checklist e tempo de execução. |
| Tempo | Tempo logado e tempo distribuído por estado conforme as regras. | Tempo apontado no cronômetro após o agente iniciar a tarefa. |
| Contexto | Inferido por aplicação/processo/título e pelo perfil associado. | Declarado no título, descrição, contato, CRM, etiquetas e checklist. |
| Automação | Gatilhos por estado, aplicação/regra, score e relatório diário. | Criação, conclusão, exclusão de pendências, vencimento e ação personalizada. |
| Uso gerencial | Identificar padrões e calibrar critérios de uso do Desktop. | Acompanhar demanda, prazos, execução, capacidade e conclusão. |

### 10.1 Rotina de apontamento em Tarefas

1. **Abra a tarefa correta.** Confirme título, responsável, prazo e vínculo com contato ou oportunidade.
2. **Inicie no Play / Iniciar Tarefa.** O cronômetro passa a registrar o tempo dedicado à atividade.
3. **Mantenha uma tarefa por vez.** Ao iniciar outra, a anterior é interrompida automaticamente.
4. **Pause ou interrompa quando necessário.** Nesse momento, atualize manualmente o percentual de progresso se for pertinente.
5. **Finalize.** Use Concluir para encerrar ou Concluir e Criar Nova para registrar o próximo passo.

### 10.2 Como conciliar os dados

1. **Alinhe o período.** Compare o mesmo intervalo no relatório de produtividade e em Painel e Indicadores › Tarefas.
2. **Valide a jornada.** Confira Tempo Logado e o tempo total apontado; eles podem divergir porque nem todo tempo logado pertence a uma tarefa cronometrada.
3. **Leia o contexto.** Use títulos, etiquetas, CRM e checklist para explicar quais aplicações eram necessárias à execução.
4. **Revise divergências.** Se uma tarefa legítima coincide com score baixo, investigue perfil, matching, aplicação e prioridade antes de avaliar o agente.
5. **Compare resultado e processo.** Observe tarefas criadas, concluídas, pendentes, tempo médio e conclusão no prazo junto com score e composição de tempo.
6. **Corrija a causa certa.** Ajuste regra quando a classificação estiver errada; oriente o uso do cronômetro quando faltar apontamento; trate impedimentos de processo quando ambos estiverem corretos.

> **Não há equivalência automática:** “Horas Produtivas” e “Tempo Total de Execução” das tarefas usam fontes e lógicas diferentes. Uma tarefa pode exigir reunião, leitura, telefonia ou espera; e o Desktop pode classificar atividade produtiva sem que uma tarefa esteja com o cronômetro iniciado.

Para detalhes de criação, delegação, CRM, vencimento, ações personalizadas e indicadores, consulte o guia de Tarefas.

## 11. Interpretação ética e governança

O monitoramento deve apoiar melhoria de processo, dimensionamento e diagnóstico de ferramentas — não vigilância indiscriminada. Uma política clara reduz falsos diagnósticos e protege colaboradores, clientes e a própria organização.

### 11.1 Princípios mínimos

- **Finalidade:** declare por que os dados são coletados e quais decisões podem apoiar.
- **Transparência:** informe sinais coletados, estados, critérios, automações, capturas, retenção e responsáveis pelo acesso.
- **Proporcionalidade:** colete e retenha apenas o necessário; reserve captura e vídeo para situações justificadas.
- **Contexto:** compare funções, jornadas e períodos equivalentes; considere reuniões, treinamento, acessibilidade, trabalho offline e incidentes.
- **Contestação:** ofereça um processo para o colaborador explicar contexto e solicitar revisão de classificação ou dado.
- **Segurança:** restrinja acesso aos relatórios e registros visuais, audite consultas e descarte dados conforme a política definida.
- **Revisão humana:** não aplique medida disciplinar ou avaliação de desempenho somente com score, ranking, ociosidade ou captura.

### 11.2 Perguntas antes de agir sobre um indicador

1. O Desktop estava aberto, autenticado e coletando durante todo o período?
2. O Perfil de Scoring era o correto para a função e estava atualizado?
3. A aplicação ou regra foi classificada de forma coerente com a tarefa executada?
4. Havia reunião, mídia de treinamento, atendimento por telefone, trabalho offline ou pausa legítima?
5. O cronômetro da tarefa foi usado de forma consistente?
6. O padrão se repete em períodos comparáveis ou é um evento isolado?
7. O colaborador teve oportunidade de contextualizar o dado?

## 12. Troubleshooting

| Sintoma | Verificações | Ação segura |
|---|---|---|
| Usuário não aparece no painel | Versão Desktop; aplicativo executado; firewall autorizado; instância correta; login individual; permissão “Habilitar monitoramento de produtividade”. | Corrija o requisito ausente, reautentique e valide novamente no Painel de Agentes. |
| Usuário aparece, mas sem classificação coerente | Perfil vinculado; regras adicionadas em Ver Scores; aplicações detectadas; matching e prioridade. | Teste uma aplicação conhecida e revise o perfil antes de usar os dados. |
| Site dentro do navegador recebe score inesperado | Title Matching ativado; padrão; alvo; Case Sensitive; regras sobrepostas. | Torne o padrão mais específico e posicione a regra correta com prioridade maior. |
| Aplicativo desconhecido ou marcado como suspeito | Nome do executável, Publisher, usuário afetado e finalidade operacional. | Faça triagem com TI e com o usuário; não conclua uso indevido apenas pelo rótulo. |
| Estado Ocioso/Ausente inesperado | Houve cerca de 2 minutos sem mouse/teclado? A atividade ocorria fora do computador? Havia mídia na tela principal? | Registre o contexto e avalie tendências; não “corrija” a regra de ociosidade sem evidência na fonte. |
| Mídia não aparece como esperado | Reprodução efetiva de áudio/vídeo, tela principal e configuração da aplicação/regra. | Repita um teste controlado e revise a penalidade e o gatilho de mídia. |
| Score cai mais do que o esperado | Qual regra de maior penalidade foi aplicada; aplicação em foco e aplicações em segundo plano. | Lembre que penalidades não se somam; identifique a regra de maior impacto e ajuste-a se estiver incorreta. |
| Automação dispara repetidamente | Cooldown, gatilho, condições com `pm_trigger_reason` e `pm_current_score`. | Aumente o intervalo quando apropriado e restrinja as condições; teste antes de republicar. |
| Automação não dispara | Fluxo associado ao estado correto, regra/perfil aplicado, condição satisfeita e Desktop coletando. | Teste cada gatilho separadamente e confirme o registro em Automações no relatório. |
| Capturas não aparecem no total | Elemento de captura presente no fluxo e fluxo efetivamente executado no período filtrado. | Valide primeiro a execução da automação; mantenha requisitos de privacidade e acesso. |
| Relatório parece desatualizado | Período selecionado, agente/equipe correta e coleta ativa. | Clique em Atualizar e revalide os filtros. |
| Horas Produtivas diferem do cronômetro de Tarefas | Fonte de cada métrica, tarefa iniciada no Play, interrupções automáticas ao começar outra tarefa e tempo logado sem tarefa. | Não force conciliação 1:1; corrija apontamentos ausentes ou classificações equivocadas conforme a causa. |
| Resultados mudaram após ajuste de perfil | Regras, scores, penalidades, prioridades e usuários vinculados. | Documente a data da mudança e evite comparar períodos com critérios diferentes sem ressalva. |

> **Ao abrir um chamado:** informe versão, tela, período, perfil, regra/aplicação e comportamento observado. Remova dados pessoais e não envie senhas, tokens, conteúdo de captura ou gravações sem necessidade e autorização.

## 13. Checklist de implantação e revisão

1. Confirmar versão compatível, uso do Desktop e política de monitoramento aprovada.
2. Instalar o pacote portátil em ambiente controlado, autorizar firewall e autenticar uma conta de teste.
3. Revisar Aplicações detectadas e não aceitar automaticamente as pré-definições de IA.
4. Criar Regras de Matching específicas e validar prioridade, alvo e Case Sensitive.
5. Criar perfis por função e vincular somente aos usuários correspondentes.
6. Testar foco, visível, minimizado, mídia, ausência, retomada e penalidade de maior impacto.
7. Testar automações e cooldown; validar as variáveis e o registro de execuções.
8. Se usar captura ou vídeo, aprovar finalidade, acesso, retenção e comunicação antes de ativar.
9. Comparar o painel em tempo real com os relatórios de equipe e agente usando o mesmo período.
10. Cruzar produtividade com Tarefas, resultados e contexto; corrigir regra, apontamento ou processo conforme a causa.
11. Registrar mudanças de perfil e revisar periodicamente ferramentas, exceções e falsos positivos.

---

# Tarefas (My tasks)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/tarefas.html*

**Resumo.** Crie e acompanhe suas tarefas pendentes e concluídas sem sair do painel de trabalho.

> **Fonte deste capítulo:** *Guia Prático do Módulo de Tarefas* (material de apoio ao suporte), complementado pela observação da interface **My tasks**. Os campos, regras e indicadores descritos abaixo constam do material de origem.

*Figura: Painel “My tasks” com abas “To do” e “Completed” e botão de adicionar.*

## 1. Visão geral do módulo

O módulo de **Tarefas** organiza rotinas operacionais, fluxos de suporte e processos de vendas. Ele permite criar atividades **avulsas** (para organização individual da rotina) ou **associadas ao CRM** (vinculadas a oportunidades de negócio).

### Exemplos de casos de uso

- 🗂️
  **Organização pessoal e operacional** — registro de lembretes e acompanhamento das rotinas diárias.
- 🔁
  **Follow-up e acompanhamento de bugs** — controle de pendências com clientes, garantindo o retorno assim que uma demanda ou correção for concluída.
- 📈
  **Esteira de vendas no CRM** — padronização dos passos de qualificação, prospecção e atendimento vinculados a uma oportunidade.

## 2. Onde o painel aparece

O painel de tarefas (**My tasks**) foi observado como um painel lateral sobreposto a outras telas da plataforma. Na captura, ele estava aberto sobre uma tela de relatório; portanto, funciona como um *drawer* sem rota própria observada.

Recursos visíveis na interface observada:

- **To do - All** — tarefas pendentes (todas).
- **Completed** — tarefas já concluídas.
- Ícones de **busca**, **filtro** e **ordenação** no topo do painel.
- Botão flutuante **+** (roxo) no canto inferior para adicionar uma nova tarefa.

> **Dica:** mantenha o painel “My tasks” aberto para visualizar compromissos enquanto atende — ele não interfere nas outras telas.

## 3. Criação manual de tarefas (avulsas e CRM)

As tarefas podem ser criadas manualmente pelo **menu geral** ou diretamente **dentro do card de uma oportunidade no CRM**. Ao criar dentro de uma oportunidade, o contato associado já é vinculado automaticamente à tarefa.

## 4. Campos de configuração da tarefa

A tabela abaixo reproduz os campos descritos no material de origem:

| Campo | Descrição e comportamento |
|---|---|
| Título | Nome da atividade. Recomenda-se utilizar verbos claros e intuitivos (ex.: “Iniciar chat com o cliente”, “Retorno sobre correção”). |
| Responsável | Usuário que executará a tarefa. Administradores podem delegar tarefas para múltiplos usuários simultaneamente; agentes criam tarefas atribuídas a si mesmos. |
| Vencimento (data e hora) | Prazo limite para conclusão. Permite disparar uma automação no vencimento quando o horário for atingido. |
| Agendamento de atividades | Agenda uma ação pré-definida no horário agendado (ex.: iniciar ligação, iniciar chat, marcar reunião). |
| Ação personalizada | Executa um fluxo automático no horário agendado da tarefa. |
| Progresso (%) | Percentual de conclusão da tarefa (ex.: marcar 10% na etapa inicial). |
| Descrição e checklist | Detalhamento do procedimento e divisão em subetapas operacionais. |
| Anexos | Upload de documentos, arquivos ou gravação direta de áudio pelo próprio sistema. |
| Contatos associados | Vincula contatos da agenda à tarefa (preenchido automaticamente se a tarefa for gerada pelo CRM). |
| Etiquetas (Tags) | Marcadores visuais para categorização e relatórios. |

> **Aviso de configuração:**
>
> - Para vincular uma automação ao **Vencimento**, o fluxo correspondente deve estar com a opção *“Permitir execução em tarefas”* ativada.
> - Para que uma etiqueta apareça disponível nas tarefas, ela deve estar cadastrada com a chave *“Tarefas”* habilitada.

## 5. Ações personalizadas

As **Ações Personalizadas** permitem criar rotinas automáticas sob medida acionadas pelas tarefas.

- **Caminho de configuração:** `CRM e Tarefas > Ações Personalizadas`.
- **Campos:** nome intuitivo, ícone de identificação, descrição breve e seleção do fluxo de automação.
- **Momento da execução:** a ação associada é disparada no início do horário agendado da tarefa.

> **Atenção ao contexto:** certifique-se de que o fluxo chamado pela ação utilize apenas variáveis existentes no contexto em que a tarefa foi criada, evitando falhas de execução.

## 6. Gestão e visualização da equipe

- **Filtro de responsáveis:** na tela geral de tarefas, gestores e administradores podem filtrar a listagem por agentes específicos.
- **Abas de controle:** visualização segregada entre tarefas *A Fazer* e *Concluídas* dentro do período selecionado.
- **Permissões de administrador:** o perfil administrador tem permissão para visualizar, editar e salvar alterações em tarefas pertencentes a qualquer usuário da equipe.

## 7. Rotina operacional do agente e apontamento de horas

O sistema dispõe de um cronômetro integrado para rastrear o tempo dedicado a cada atividade:

`[ Iniciar Tarefa (Play) ] ➔ [ Cronômetro Ativo ] ➔ [ Concluir ou Interromper ]`

1. **Iniciar execução:** ao começar o trabalho, o agente clica no botão *Play / Iniciar Tarefa*.
2. **Regra de unicidade:** o operador só pode executar uma tarefa por vez. Se iniciar uma nova tarefa com outra em andamento, a anterior será interrompida automaticamente.
3. **Pausar / interromper:** ao pausar, o agente pode atualizar manualmente o percentual de **Progresso (%)** da atividade.
4. **Finalização:** ao término, o operador pode *Concluir* (finaliza o apontamento e encerra a tarefa) ou *Concluir e Criar Nova* (finaliza a atual e abre a tela de cadastro para registrar o próximo passo imediatamente).

## 8. Automações e integração com o CRM

É possível automatizar a criação, a conclusão e a exclusão de tarefas em qualquer estágio do funil. Os elementos de automação de tarefas são:

| Elemento | Comportamento |
|---|---|
| Adicionar Tarefa | Cria a tarefa no sistema. Se for avulsa, os campos padrão são preenchidos; se for vinculada a uma oportunidade no CRM, preencha o campo de vínculo com a variável ID da oportunidade. |
| Marcar Tarefa como Concluída | Altera o status da tarefa para concluída via automação, recebendo o ID da Tarefa. |
| Limpar Tarefas Não Concluídas | Elemento do módulo CRM. Recebe o ID da Oportunidade, mantém as tarefas concluídas e exclui permanentemente todas as tarefas pendentes vinculadas àquela oportunidade. |

> **Cuidado com a exclusão em massa:** o bloco *Limpar tarefas não concluídas* realiza **exclusões definitivas**. Utilize-o apenas quando as pendências anteriores realmente não forem mais necessárias para histórico.

> **Atenção (automação de vencimento):** para acionar um fluxo no vencimento via automação, é necessário informar *manualmente* o ID do fluxo de automação no campo respectivo.

## 9. Relatórios e métricas

O painel analítico fica em `Painel e Indicadores > Tarefas`. Os indicadores do painel geral são:

| Indicador | O que mostra |
|---|---|
| Tarefas criadas e concluídas | Volume total gerado e finalizado no período. |
| Tarefas pendentes | Saldo de atividades em aberto. |
| Tempo total de execução | Soma das horas contabilizadas pelos cronômetros dos agentes. |
| Tempo médio por tarefa | Total de tempo gasto dividido pelo número de tarefas executadas. |
| Etiquetas utilizadas | Gráficos com a distribuição das tarefas por categoria/etiqueta e índice de conclusão no prazo. |
| Produtividade por agente | Quantidade de tarefas abertas, concluídas e médias de tempo individualizadas. |

> **Leitura combinada:** o tempo de execução das tarefas alimenta os indicadores de jornada do módulo de produtividade. Veja a relação entre Monitoramento de Produtividade e Tarefas e, para os relatórios gerais, o capítulo de Relatórios.

## 10. Boas práticas

1. **Padronização de títulos:** estabeleça um padrão descritivo nos nomes das tarefas para facilitar a localização e a clareza operacional de toda a equipe.
2. **Cuidado com a exclusão em massa:** use o bloco de automação “Limpar tarefas não concluídas” somente quando as pendências anteriores realmente não forem mais necessárias para histórico.
3. **Cultura do cronômetro:** oriente a equipe a utilizar o botão de play/stop das tarefas de forma consistente, para manter os relatórios de tempo médio e capacidade operacional confiáveis.

## 11. Perguntas frequentes

### Posso ter mais de uma tarefa em execução ao mesmo tempo?

Não. O material de origem descreve uma regra de unicidade: se uma nova tarefa for iniciada com outra em andamento, a anterior é interrompida automaticamente.

### Toda tarefa criada no CRM já vem vinculada a um contato?

Sim, conforme o material de origem: ao criar a tarefa dentro do card de uma oportunidade, o contato associado já é vinculado automaticamente.

### Quem pode ver e editar tarefas de outros usuários?

Gestores e administradores podem filtrar a listagem por agente específico; o perfil administrador também pode visualizar, editar e salvar alterações em tarefas de qualquer usuário da equipe.

---

# Chat Interno

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/chat-interno.html*

**Resumo.** Converse com a equipe sem expor o cliente. Troque mensagens, anexos e use atalhos de produtividade.

> **Fonte deste capítulo:** observação da interface **Internal Chat**, complementada pela política *[HABILIS] política de comunicação de problemas* (modelo **4Q + 1S** e boas práticas) e pelos comunicados de versão (encaminhamento de mídias para o chat interno em filas oficiais Cloud API). Não há seção oficial dedicada exclusivamente ao Chat Interno no acervo consultado.

*Figura: Chat interno com barra de busca de contatos e campo de mensagem.*

## 1. Para que serve

O **Internal Chat** é um canal de conversa entre colaboradores da empresa. Diferente do atendimento ao cliente, aqui a comunicação fica restrita à equipe — útil para alinhar respostas, pedir ajuda a um colega ou repassar contexto.

## 2. Como usar

1. Na barra lateral esquerda, use o campo **Search** para encontrar o colega ou grupo.
2. Selecione a conversa desejada (o texto inicial mostra “No chat selected”).
3. Digite a mensagem no campo inferior e envie pelo ícone de avião de papel.

## 3. Recursos do campo de mensagem

| Recurso | Como acessar / o que faz |
|---|---|
| Emoji | Ícone de sorriso para inserir emojis. |
| Anexo | Clipe de papel para enviar arquivos. |
| Modelos | Balão de comentário para usar respostas/modelos. |
| Atalhos | Digite `/` para ver atalhos; `Ctrl + Alt` abre a lista de atalhos de teclado. |

> **Boa prática:** use o chat interno para dúvidas rápidas entre agentes, mantendo o canal de atendimento ao cliente focado no cliente.

## 4. Encaminhamento de mídias

Em atendimentos de filas oficiais **Cloud API**, a plataforma permite encaminhar mídias recebidas para o Chat Interno ou para outro atendimento — funcionalidade registrada nos comunicados de versão. Use esse recurso para compartilhar uma evidência com a equipe sem precisar baixar e reenviar o arquivo por um canal externo.

1. Confirme se a mídia pertence ao atendimento e se é necessária para a análise.
2. Use a opção de encaminhamento disponível na própria mídia.
3. Selecione o Chat Interno e confira o colega ou grupo de destino antes de concluir.
4. Envie junto uma mensagem curta explicando o contexto e a ação esperada.

> **Compartilhamento responsável:** encaminhe somente o conteúdo necessário e apenas a destinatários autorizados. O Chat Interno mantém a comunicação dentro da equipe, mas não elimina os cuidados com dados sensíveis.

## 5. Como pedir ajuda ou escalar um problema

Para reduzir idas e vindas, estruture a mensagem antes de encaminhar o caso. A política operacional recomenda o modelo **4Q + 1S**:

| Parte | O que informar |
|---|---|
| O quê? | Descrição clara e objetiva do problema, sem julgamento ou suposição. |
| Como? | Contexto técnico ou operacional, horário, sistema envolvido e evidências disponíveis. |
| Por quê? | Impacto, consequência, risco ou motivo da prioridade. |
| Quem? | Equipe, operação ou público afetado, sem expor dados pessoais desnecessários. |
| Sugestão | Providência já tomada e hipótese de solução ou próximo passo. |

### Modelo de mensagem interna

| Campo | Preenchimento |
|---|---|
| Referência | ID interno do atendimento ou ticket e data/hora. |
| Status | Em análise, crítico ou resolvido. |
| Problema e impacto | O que ocorre, em qual fluxo e qual é o efeito operacional. |
| Evidências | Logs, captura de tela, vídeo curto ou URL estritamente necessários. |
| Ações executadas | Testes e providências já realizados. |
| Próximo passo | Pedido objetivo, sugestão e responsável pelo acompanhamento. |

## 6. Boas práticas de comunicação interna

- **Seja direto, mas completo:** informe o essencial sem omitir contexto relevante.
- **Inclua evidências úteis:** registros, horários e referências reduzem perguntas repetidas.
- **Evite alarmismo:** descreva fatos e impactos com postura analítica.
- **Indique o responsável:** quando o caso já estiver escalado, diga claramente quem acompanha e qual é o próximo passo.
- **Mantenha o cliente atualizado:** a discussão interna não deve interromper os retornos no canal de atendimento.
- **Use o canal definido pela operação:** registre decisões e encaminhamentos no local formal adotado pela equipe.
- **Em transferências:** encaminhe um resumo do atendimento e acrescente as informações relevantes que não estiverem no resumo automático.

> **Antes de enviar:** confira destino, contexto, evidências, ação solicitada e responsável. Uma mensagem estruturada acelera a decisão e reduz retrabalho.

## 7. Limites da evidência e próximos passos

A interface observada documenta a busca de contatos e o campo de mensagem com emoji, anexo, modelos e atalhos; o encaminhamento de mídias consta dos comunicados de versão, aplicável às filas oficiais Cloud API. Comportamentos adicionais (histórico persistente, criação de grupos, notificações e permissões específicas do chat) **não foram confirmados** e não devem ser inferidos a partir deste capítulo.

- Para escalar um caso estruturado, veja também o Playbook de Suporte Operacional.
- Para registrar pendências e follow-ups originados de uma conversa interna, use Tarefas (My tasks).
- Para o acompanhamento de atendimentos ao cliente, consulte Tickets.

---

# Contatos e Empresas

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/contatos.html*

**Resumo.** Consulte a base de clientes, alterne entre contatos e empresas e controle quem acessa cada contato.

> **Fontes deste capítulo:** observação da interface **Contacts**, o documento de apoio *🔐Grupos de Acesso* (seção “Agenda de Contatos”) e as definições do Manual de Uso oficial. O que não pôde ser confirmado está marcado explicitamente.

*Figura: Grade de contatos com 510 registros, filtros por coluna e ações em lote.*

## 1. Visão geral

O módulo **Contacts** é a base de dados de pessoas e empresas que interagem com a plataforma. Ele possui duas abas principais:

- **Contacts** — pessoas físicas/clientes.
- **Companies** — empresas.

## 2. Colunas da grade de contatos

| Coluna | Conteúdo |
|---|---|
| ID | Identificador do contato. |
| Name | Nome do contato. |
| Number | Telefone/número. |
| Document | Documento (CPF/CNPJ) quando preenchido. |
| Instagram | Usuário do Instagram, se houver. |
| Tags | Rótulos de classificação. |
| Preferred agents (rótulo truncado na captura) | Campos de preferência/agente de referência do contato. O rótulo completo e seu conteúdo não foram confirmados — na captura o cabeçalho estava parcialmente encoberto pelo painel “My tasks”. |

## 3. Ferramentas e filtros observados

- **Manage duplicates** — botão parcialmente encoberto pelo painel de tarefas na captura; o rótulo foi identificado como “Manage duplicates”. O comportamento **não foi acionado** nesta inspeção somente leitura.
- **Seleção em lote** — há uma caixa de seleção no cabeçalho e uma por linha visível.
- **Filtros por coluna** — há ícones de lupa abaixo de *ID, Name, Number, Document, Instagram, Tags* e *Preferred agents*.

## 4. Grupos de Contatos e controle de acesso

Conforme o documento de apoio *Grupos de Acesso*, na área de agenda de contatos o recurso chama-se **Grupo de Contatos**. Ele serve para segmentar a base de clientes, definindo **quais usuários podem acessar determinados contatos**.

| Situação | Comportamento conforme o material de origem |
|---|---|
| Contato vinculado a um Grupo de Contatos | Fica acessível aos usuários que pertencem àquele grupo de acesso. |
| Permissão “Acesso a todos os contatos” ativa | Exceção: o usuário consegue visualizar a agenda completa, independentemente do grupo de acesso configurado. |
| Administradores | Não são afetados por restrições: administradores são membros automáticos de todos os grupos e possuem acesso a todas as funcionalidades. |

> **Onde configurar:** a criação do grupo e a vinculação de membros são feitas em Configurações → *Grupos de Acesso* (criação do grupo) e no cadastro individual de cada usuário, no campo “Grupos de acesso”. Consulte também o capítulo de Configurações.

## 5. Contatos nos demais módulos

| Relação | O que o acervo informa |
|---|---|
| Etiquetas | Segundo o Manual de Uso oficial, etiquetas são rótulos que podem ser atribuídos a contatos, empresas, oportunidades de vendas, tickets de suporte e outros registros, para organizar, categorizar e filtrar informações. |
| Tickets por e-mail | O envio de e-mails de ticket exige que o contato do cliente possua endereço de e-mail cadastrado ( `Contatos > Cadastro do Cliente > Campo E-mail` ). É um pré-requisito das notificações automáticas — detalhes no capítulo de Tickets. |
| CRM e tarefas | Ao criar uma tarefa dentro do card de uma oportunidade, o contato associado é vinculado automaticamente. Veja CRM e Funil de Vendas e Tarefas. |

## 6. Limites da evidência

A aba **Contacts** possuía registros visíveis; a aba **Companies** estava disponível, mas não foi aberta na captura. A paginação não estava na área visível. Ações de importação, exportação, inclusão e edição **não foram confirmadas** nesta varredura e não devem ser inferidas a partir da tela.

> **Observado:** a captura contém contatos com campos como número, documento e Instagram. O cabeçalho “Preferred agents” estava truncado pela sobreposição do painel “My tasks”; o nome completo do campo não foi confirmado.

---
