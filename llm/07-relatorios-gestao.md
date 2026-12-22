# Manual Omnichannel — Relatórios & Gestão

> Tema 7 de 9 do Manual Omnichannel (AtenderBem / Habilis). Texto extraído das páginas publicadas em https://ivannhabilis.github.io/manual_atenderbem/ (o HTML equivalente traz as capturas de tela; este arquivo traz o conteúdo escrito).
> Capítulos neste arquivo: 4. Cada capítulo é uma página do site com o mesmo nome.

## Capítulos

- Relatórios — https://ivannhabilis.github.io/manual_atenderbem/relatorios.html
- Relatórios Personalizados (Custom Reports) — https://ivannhabilis.github.io/manual_atenderbem/relatorios-personalizados.html
- Cubos, Medidas e Dimensões dos Relatórios — https://ivannhabilis.github.io/manual_atenderbem/relatorios-cubos.html
- Datastore: banco de dados próprio da instância — https://ivannhabilis.github.io/manual_atenderbem/datastore.html

---

# Relatórios

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/relatorios.html*

**Resumo.** Acesse o histórico detalhado da operação: chats, filas, pausas, gravações, produtividade e mais.

*Figura: Menu de Relatórios com as opções disponíveis na plataforma.*

## 1. Abrindo os relatórios

No menu lateral de **Reports**, selecione o tipo de relatório desejado. As opções disponíveis são:

- 💬
  **Chat History** — histórico de atendimentos (Service report).
- 🔁
  **Scheduled Reopenings** — reaberturas agendadas.
- 🤝
  **Opportunity History** — histórico de oportunidades (CRM).
- 👤
  **Agents** — relatório por agente.
- 🏷️
  **Queues** — relatório por fila.
- ☕
  **Break Report** — relatório de pausas.
- 🎙️
  **CDR and Recordings** — registros de chamadas e gravações.
- 🚫
  **Abandoned** — atendimentos abandonados.
- 🎫
  **Tickets** — relatórios de tickets (submenu).
- 📤
  **Records in AutoSend** — registros em envio automático.
- 📊
  **Monitoring** — monitoramento.
- 😴
  **Inactive Users** — usuários inativos.
- ⚡
  **Productivity** — relatórios de produtividade (submenu).

## 2. Exemplo: Chat History (Service report)

O relatório de histórico de chat traz filtros e uma grade detalhada:

*Figura: Chat History com filtros e grade de atendimentos do dia.*

### Filtros

| Filtro | Descrição |
|---|---|
| Number | Filtrar por número do cliente. |
| Protocol | Filtrar por protocolo do atendimento. |
| Queue | Filtrar por fila. |
| Type | Filtrar por tipo (All = todos). |
| Reference | Ordenar/referênciar por (ex.: Open date). |
| Period | Período (ex.: Today). |
| Show hidden | Exibir registros ocultos. |
| Keywords | Buscar por palavras-chave. |

### Colunas da grade

ID, Customer, Label, Result, Duration, State (OPEN/CLOSED), Date, Closing date, Customer rating, AI Evaluation, Dissatisfied customer, além das funções de ação. Ao final, há o totalizador “Customer Count”.

> **Exportação:** relatórios com grade costumam oferecer botões para exportar para Excel e escolher colunas (Column Chooser).

## 3. Conciliação de relatórios: por que os números divergem

É comum que Dashboard, Painel de Agentes, Relatório de Agentes e Histórico de Chats apresentem totais diferentes para o mesmo período. **Não há erro nos dados:** cada tela possui uma regra de filtragem própria. Enquanto uma foca no momento em que o atendimento foi *aberto*, outra foca no momento em que foi *encerrado*, e uma terceira lista tudo o que aconteceu no período.

### 3.1 A regra de ouro de cada tela

| Tela / Relatório | O que mede por padrão | Principal benefício |
|---|---|---|
| Dashboard Inicial | Apenas os atendimentos abertos dentro do período do filtro. | Analisar o volume de novas demandas geradas na data. |
| Painel de Agentes | A produtividade real do agente no dia (atendimentos fechados hoje ). | Avaliar o desempenho e o ritmo atual da equipe. |
| Relatório de Agentes | Ações de encerramento do agente no momento em que acontecem (independe de quando o chat abriu). | Medir a produtividade individual pelo encerramento. |
| Histórico de Chats | Auditoria geral — permite alternar o filtro entre Data de Abertura e Data de Fechamento. | Realizar checagens detalhadas e a conciliação com os demais relatórios. |

> **Impacto no TMA:** no Dashboard Inicial o TMA (Tempo Médio de Atendimento) considera apenas a média dos atendimentos **abertos e encerrados integralmente dentro do período**. Um chat aberto ontem e fechado hoje *não* entra nessa média — e também não aparece para o agente no Dashboard filtrado como “Hoje”.

### 3.2 Métricas do Relatório e do Painel de Agentes

Além de “Chats agora” e “Chats atendidos hoje”, o Relatório de Agentes expõe indicadores calculados a partir dos eventos do atendimento. Nada é estimado: todos os tempos vêm de carimbos de hora gravados pelo sistema (abertura do chat, atribuição ao agente, envio da primeira resposta, cada nova mensagem e encerramento) e cada coluna é apenas uma **contagem** ou uma **média** desses carimbos dentro do período filtrado. Os tempos são sempre exibidos no formato **hh:mm:ss**.

**O caminho do atendimento, em linguagem simples:** o cliente abre o chat (*aberto*) → o chat é entregue a um agente (*atribuído*) → o agente responde pela primeira vez (*primeira resposta*) → cliente e agente trocam mensagens, e cada resposta do agente a uma mensagem do cliente é uma *troca de turno* → o atendimento termina (*encerrado*). Se o chat termina sem nenhuma resposta do agente, ele entra em *encerrados sem resposta*.

**Grupo “Chats” — os cinco primeiros contadores.** As cinco primeiras colunas do grupo não trazem texto no cabeçalho, apenas um ícone; ao passar o mouse, o sistema mostra o nome completo da coluna. Na ordem em que aparecem:

| Posição | Nome oficial da coluna (tooltip do sistema) | O que conta |
|---|---|---|
| 1º ícone | Total de chats encerrados pelo agente no período | Atendimentos que o próprio agente finalizou (clicou em encerrar). Não inclui chats encerrados pela automação, pelo cliente ou por outro usuário. |
| 2º ícone | Total de chats atribuídos ao agente no período | Atendimentos que passaram pelo agente, mesmo que ele não os tenha encerrado. |
| 3º ícone | Total de clientes únicos atribuídos ao agente no período | Clientes distintos entre os atendimentos atribuídos: se o mesmo cliente falou três vezes, conta 1. |
| 4º ícone | Total de atendimentos respondidos pelo agente no período | Atendimentos que receberam pelo menos uma resposta do agente enquanto estavam com ele. |
| 5º ícone | Total de clientes únicos respondidos pelo agente no período | Mesma regra de “cliente distinto”, aplicada aos atendimentos respondidos. |

> **Leitura rápida dos contadores:** o 2º ícone é “quanto trabalho chegou” e o 1º é “quanto foi concluído”. Quando o 2º é muito maior que o 1º, o agente está recebendo mais do que fechando — normalmente por transferência, por chat que retorna à fila ou por encerramento automático.

**Métricas de tempo.** As siglas abaixo aparecem à direita dos contadores. A coluna “-A” existe para separar a espera do cliente (que inclui a fila) do tempo que esteve efetivamente com o agente:

| Sigla | Nome oficial (tooltip do sistema) | Quando é calculado | O que considera |
|---|---|---|---|
| TMA | Tempo médio para atendimento | Quando o atendimento é encerrado pelo agente. | Tempo médio da abertura até o fechamento, independente de quanto tempo ficou com aquele agente específico. |
| TMA-A | Tempo médio para atendimento (na perspectiva do agente) | Quando o atendimento é removido do agente (fechamento, transferência ou outro motivo). | Tempo médio a partir do momento em que foi atribuído ao agente; se voltou mais de uma vez para o mesmo agente, soma todas as passagens. |
| TMPR | Tempo médio para primeira resposta | Na primeira resposta enviada pelo agente. | Tempo médio de primeira resposta desde a abertura; conta uma resposta por dia para cada ID de atendimento. |
| TMPR-A | Tempo médio para primeira resposta (na perspectiva do agente) | Na resposta do agente. | Tempo médio de primeira resposta desde o momento em que foi atribuído ao agente; conta uma resposta por dia para cada ID de atendimento. |
| TMR | Tempo médio de resposta: média, por troca de turno, do tempo entre a primeira mensagem do cliente e a primeira resposta do agente | Em cada troca de turno (cada mensagem do cliente seguida de resposta do agente). | Média do tempo de reação do agente a cada mensagem do cliente. É o “ritmo da conversa”, e não a duração do atendimento. |
| TMR-IA | Tempo médio de resposta com as mensagens de continuidade da IA | Nas trocas de turno em que a resposta foi enviada por automação de continuidade da IA. | Mesma conta do TMR, restrita às mensagens automáticas de continuidade. A coluna só é exibida em instâncias com IA Premium habilitada. |
| ESR | Encerrados sem resposta | Quando o atendimento é encerrado — por quem quer que seja. | Quantidade de atendimentos que terminaram sem nenhuma resposta do agente: o cliente saiu sem ser atendido (timeout, encerramento pelo próprio cliente, automação ou regra do sistema). |

> **Como o TMR é calculado, passo a passo.** O sistema marca a hora da mensagem do cliente e a hora da primeira resposta do agente seguinte; a diferença é um turno. O TMR é a **média simples desses turnos** no período. Exemplo: o cliente escreve às 10:00 e o agente responde às 10:03 (3 min); às 10:10 o cliente volta e é respondido às 10:11 (1 min) — TMR = (3 + 1) ÷ 2 = **2 min**. Consequências práticas:
>
> - Só há TMR onde houve **troca de turno** — um chat sem nenhuma resposta do agente não entra na média.
> - Quando o período não tem nenhuma troca de turno, a célula mostra **“—”** (traço), e não 00:00:00: não existe divisão por zero a exibir.
> - A célula do TMR também traz o detalhe **“N trocas de turno”**, que é a quantidade de turnos usada na média — útil para saber se a média tem base ou é apenas um turno isolado.
> - Uma única resposta muito demorada pesa menos em um dia com 50 turnos do que em um dia com 2 turnos.
>
> **Dois detalhes do termo “turno” que mudam a leitura.** Primeiro: aqui “turno” é **turno de conversa** — uma mensagem (ou uma sequência de mensagens) do cliente seguida da resposta do agente —, e não turno de trabalho ou escala. Segundo: se o cliente envia **várias mensagens seguidas** antes de ser respondido, isso conta como **uma única troca**, cronometrada a partir da **primeira** mensagem dele. É por isso que uma rajada de mensagens do cliente eleva o TMR mesmo quando o agente responde rápido na sequência.

> **TMR não é TMA nem TMPR.** O **TMPR** mede *uma única espera*: do início do atendimento até a primeira resposta. O **TMA** mede a *duração do atendimento inteiro*. O **TMR** mede o *ritmo de cada resposta* ao longo da conversa. Um atendimento pode ter TMPR baixo (respondeu rápido), TMR alto (depois demorou em cada retorno) e TMA alto (conversa longa) — são três perguntas diferentes.

> **Por que existem as versões “-A”.** Porque o TMA e o TMPR sem “-A” carregam o tempo de espera na fila, que não é atribuível ao agente. Um chat que esperou 40 minutos na fila e foi respondido em 30 segundos apresenta **TMPR = 40min30s** e **TMPR-A = 30s**. Regra prática: para avaliar *o agente*, use as colunas com “-A”; para avaliar *a operação/fila*, use as sem “-A”.

**Como ler células zeradas, com traço e “N/D”.** O relatório nunca “esconde” uma coluna por falta de dado: ele marca o motivo.

| Valor exibido | Significado |
|---|---|
| 0 | Nenhuma ocorrência no período (nenhum chat atribuído, encerrado ou respondido). |
| 00:00:00 | A média existe, mas com numerador zero — é um zero legítimo do período, não um erro de cálculo. |
| — (traço) | Não há valor possível para calcular. No TMR, significa zero trocas de turno no período. |
| N/D | “Não disponível”: a métrica depende de um dado que não existiu no período (chamadas de telefonia, avaliações de clientes, tempo de disponibilidade). |
| 0% | Percentual sem denominador: houve zero eventos na base do cálculo. |

> **Regra de ouro para explicar a um gestor:** as colunas **com “-A” avaliam o agente**; as **sem “-A” avaliam a jornada do cliente**, incluindo a fila. E os três contadores de chats (atribuídos, respondidos e encerrados) são bases diferentes de propósito — por isso não fecham soma entre si nem com o Dashboard. A conciliação é feita no Histórico de Chats, como mostra a seção 3.3.

Para o resumo das siglas em formato de consulta rápida, veja também o artigo “O que significam as siglas TMA, TMPR, TMPR-A, TPR e ESR usadas nos relatórios?” e o artigo “Quais colunas e métricas o relatório de Agentes mostra?”.

### 3.3 Exemplo prático de conciliação (cruzando os dados)

Exemplo real extraído de uma mesma instância, no período de um dia:

1. **Dashboard Inicial aponta 57 atendimentos abertos no dia.** Desse total, **27** estão na linha inicial “Sem Agente associado” (ficaram apenas na fila de espera ou foram encerrados automaticamente por robôs, regras de sistema ou timeout na URA) e **30** estão nas linhas dos agentes. Cálculo: 27 + 30 = **57**.
2. **Histórico de Chats filtrado por “Data de Abertura”** retorna os mesmos 57 atendimentos: **14** com status “Aberto” e **43** com status “Fechado” (sendo 30 encerrados por agentes e 13 encerrados de forma automática por outros meios).
3. **Histórico de Chats filtrado por “Data de Fechamento”** passa a mostrar **56** atendimentos fechados no dia — e, desse grupo, **43** foram finalizados efetivamente por agentes.
4. **Validando com o Relatório/Painel de Agentes:** ao somar a coluna “Total de Chats encerrados pelo agente” de toda a equipe, o resultado também é **43** — batendo exatamente com a Visão por “Data de Fechamento” do Histórico.

> **Conclusão:** a diferença entre 57 e 56 existe simplesmente porque alguns atendimentos fechados hoje haviam sido **abertos em dias anteriores**. Cada tela cumpre seu papel e os dados se complementam — para conciliar qualquer divergência, use o Histórico de Chats com o filtro de data correto (Abertura ou Fechamento) e compare com o Relatório de Agentes.

## 4. Monitoramento de produtividade

Desde a versão **12.0.1** o sistema conta com um módulo dedicado de monitoramento de produtividade, exclusivo para a **versão Desktop**. O objetivo é acompanhar e analisar a atuação da equipe com dados coletados em tempo real na máquina do colaborador.

### 4.1 Como o módulo se integra ao sistema

- **Painel e Indicadores:** dois novos relatórios analíticos — **Produtividade - Equipe** e **Produtividade - Agente**.
- **Configurações:** nova seção “Monitoramento de Produtividade” (parametrização geral) e nova aba “Monitoramento” no cadastro de usuários (Agentes e Supervisores), onde se define o perfil de scoring e as automações por status de atividade.
- **Fluxos de Automação:** novas variáveis e elementos específicos do monitoramento.
- **Painel de Agentes:** nova interface de acompanhamento de produtividade com dados em tempo real.

### 4.2 Como o sistema classifica o estado do usuário

A classificação avalia os sites e aplicativos abertos e a interação da pessoa com o computador, cruzando a aplicação *em foco* com as aplicações *em segundo plano*:

| Faixa de Score | Classificação | Leitura |
|---|---|---|
| 0 a 50 | 🔴 Improdutivo | Uso predominante de plataformas não relacionadas ao trabalho. |
| 51 a 70 | 🟡 Atenção | Uso de aplicações secundárias ou neutras. |
| 71 a 100 | 🟢 Produtivo | Foco em aplicações e tarefas de alta relevância. |

- **Estado Ocioso (Ausente):** após cerca de **2 minutos** sem interação (sem mover o mouse ou digitar), o sistema classifica automaticamente o usuário como “Ocioso”.
- **Estado de Mídia:** exceção à regra de ociosidade — se o usuário estiver reproduzindo áudio/vídeo na tela principal, o estado é classificado como “Mídia”, mesmo sem interação.
- **Penalidades não cumulativas:** havendo múltiplas infrações, elas *não* são somadas — o sistema aplica apenas a regra de maior impacto (a de maior penalidade).

### 4.3 Relatório Produtividade - Equipe (visão consolidada)

Panorama macro da equipe, com comparativos diretos entre colaboradores, distribuição global de tempo e softwares mais utilizados:

| Bloco | O que mostra |
|---|---|
| Indicadores-chave | Score Médio (0–100), Horas Produtivas, Tempo Logado, Agentes em Risco (score médio abaixo de 40 no período) e Total de Agentes. |
| Composição de Tempo | Divisão percentual do tempo em Produtivo, Atenção, Improdutivo, Ausente e Mídia. |
| Tendência Diária do Score | Gráfico de linha com a evolução da média diária do score da equipe (identifica quedas atípicas e picos de rendimento). |
| Distribuição de Scores | Barras agrupadas por faixa de pontuação (0–20, 20–40, 40–60, 60–80, 80–100). |
| Calendário de Produtividade | Mapa de calor mensal com a pontuação média do time por dia (verde = alto desempenho, amarelo = moderado). |
| Ranking de Agentes | Tabela com Agente, Score, % Produtivo/Atenção/Improdutivo/Ausente, Tempo Logado, Melhor Streak e Trocas de Contexto (Trocas Ctx.). |
| Aplicativos Mais Utilizados | Aplicativo/Processo (ex.: nwjs, Microsoft Edge, Teams, WhatsApp), Tempo Total, Divisão de Tempo e Score Médio da Aplicação. |
| Distribuição de Tempo por Agente | Barras horizontais 100% empilhadas comparando a proporção de cada estado por colaborador. |

### 4.4 Relatório Produtividade - Agente (visão individual)

Auditoria granular da rotina de um colaborador específico:

- **KPIs:** Score Médio, Distribuição Percentual de Tempo (Produtivo/Atenção/Improdutivo/Ausente/Mídia), Tempo Logado, Melhor Streak e Trocas de Contexto.
- **Tendência de Score e Distribuição Diária:** gráfico contínuo da pontuação diária e colunas empilhadas por data; o **Calendário de Produtividade** mensal identifica automaticamente o *Melhor Dia* e o *Pior Dia* do período.
- **Métricas detalhadas:** Streak Produtivo e Streak Improdutivo (recordes com data de ocorrência), Automações, Capturas, App Mais Produtivo e App Mais Improdutivo.
- **Aplicativos Mais Utilizados:** tempo total, horas produtivas/de atenção/improdutivas, média diária de uso e score por aplicativo.
- **Detalhamento Diário:** tabela dia a dia com Score do Dia, Produtivo/Atenção/Improd./Ausente, Total Logado, Streak Prod., Trocas Ctx., Mídia e Automações.

> **Filtros e atualização:** ambos os relatórios contam com filtros de **Período** (ex.: Este mês, Últimos 7 dias, personalizado) e o botão **Atualizar** para sincronizar os dados mais recentes coletados pelos agentes.

## 5. Integrações de dados: Google Sheets e BigQuery

Além da exportação nativa (Excel/PDF/CSV), os dados da operação podem ser enviados e consultados fora da plataforma. As duas integrações documentadas são a **consulta de planilhas do Google Sheets** (via API) e a **sincronização com o Google BigQuery** (para análise em escala).

### 5.1 Consulta de planilha do Google Sheets via API

Permite que fluxos de automação leiam dados de uma planilha publicada no Google Sheets. A configuração tem três partes:

1. **Google Console:** logue com a conta Google proprietária da planilha e acesse “API e Serviços”. Em “APIs e serviços ativados”, clique em *Ativar APIs e serviços*, pesquise por “Sheets” e ative a API.
2. **Credenciais:** ainda em “API e Serviços” → “Credenciais”, clique em *Criar credenciais*, escolha o tipo **Chave de API**, dê um nome identificador e copie a chave gerada.
3. **Permissão da planilha:** defina o compartilhamento como “qualquer pessoa com o link” (acesso de **leitura** ).

A URL de consulta segue esta estrutura — a chave vem do Google Console; o restante dos dados é obtido direto na planilha:

```
https://sheets.googleapis.com/v4/spreadsheets/ID_DA_PLANILHA/values/NOME_DA_PAGINA!RANGE_INICIO:RANGE_FIM?key=CHAVE_DE_ACESSO_DO_GOOGLE_CONSOLE
```

> **Exemplo:** para a planilha “ClientesCadastradosSAG”, a página `Clientes` e o intervalo de linhas 4 a 1381, a URL fica: `https://sheets.googleapis.com/v4/spreadsheets/1iPGdOiqjmuC538fx5gfzDO-BJLeqQxfnT1AJSXO6ZmU/values/Clientes!4:1381?key=CHAVE_DE_ACESSO_DO_GOOGLE_CONSOLE`

### 5.2 Sincronização com o Google BigQuery

O BigQuery é o serviço de análise de dados na nuvem do Google, *serverless*, que processa grandes volumes com SQL. A plataforma passa a enviar os atendimentos para um **Dataset** criado no seu projeto, com várias tabelas do sistema e seus respectivos dados.

1. **Google Cloud:** crie/logue na conta, crie ou selecione um projeto e **copie e salve o ID do projeto** (será usado no sistema).
2. **Conta de Serviço:** em “APIs e Serviços” → “Credenciais”, crie uma **Conta de Serviço** e, nas permissões, adicione o papel de **“Proprietário de Dados BigQuery”**.
3. **Chave JSON:** edite a conta de serviço, acesse a aba “Chaves”, use *Adicionar chave → Criar nova chave*, marque a opção **Json** e confirme. O arquivo será baixado.
4. **Faturamento:** habilite o faturamento do projeto com um método de pagamento válido — o envio usa *inserções de streaming*, recurso que gera custos e não é compatível com o nível gratuito.
5. **Na instância:** acesse **Configurações → Geral**, preencha o campo **ProjectID do BigQuery** com o ID do projeto, cole a chave JSON no campo **Auth Key** e clique em **Salvar**.
6. **Troca de projeto:** se já havia outro projeto sincronizado, após substituir os dados clique em **“Limpar sincronização”** e reinicie a instância para a nova sincronização funcionar.

> **Sobre a sincronização:** ela ocorre **de madrugada**. Como um atendimento pode estar aberto na sincronização de hoje e fechado na de amanhã, o comportamento depende da opção **“Excluir registros atualizados”**: se *marcada*, os registros antigos do atendimento são excluídos; se *desmarcada*, eles se acumulam (o registro de “aberto” é mantido junto com o de “fechado”).

### 5.3 Ecossistema de análise

Com os dados no BigQuery, é possível conectar ferramentas externas para relatórios avançados:

- **Business Intelligence:** Looker Studio ou Tableau para visualizações avançadas.
- **Agilidade:** Google Sheets para relatórios rápidos e colaborativos.
- **Automação e IA:** fluxos de ETL e inteligência artificial com Airbyte e Vertex AI; modelos nativos com **BQML**.

---

# Relatórios Personalizados (Custom Reports)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/relatorios-personalizados.html*

**Resumo.** Além dos relatórios prontos, a plataforma permite dashboards e relatórios customizados, acessíveis pelo menu "Service Interactions".

*Figura: Menu de relatórios personalizados/cadastrados na plataforma.*

## 1. Como acessar

No menu principal, clique em **Service Interactions** (ou no título da área) para abrir a lista de relatórios disponíveis. Essa lista reúne tanto relatórios do sistema quanto os criados pela equipe.

## 2. Relatórios que já vêm com a plataforma

A lista de relatórios mistura duas origens: os que acompanham o produto e os que a sua equipe cria. Os nomes dos criados pela equipe variam de instância para instância — o que é padrão é o conjunto por área:

| Área | O que o relatório responde |
|---|---|
| Atendimento | Interações de atendimento: volume, tempos, filas e desfechos. |
| Produtividade | Desempenho por equipe e por agente no período. |
| CRM | Oportunidades por funil, etapa e responsável. |
| Tarefas | Tarefas do usuário e gestão de tarefas da equipe. |
| Tickets | Chamados, prazos e reaberturas. |
| Pesquisas | Respostas e notas de satisfação. |
| Telefonia | Chamadas, tempos de espera e gravações (CDR). |
| Armazenamento | Uso de disco e auditoria de arquivos. |
| Personalizados | Os dashboards montados pela equipe, na mesma lista dos anteriores. O item de criação abre o assistente. |

> **Como distinguir:** relatórios do sistema têm nome fixo e não podem ser editados; os da equipe abrem no editor e podem ser exportados e reimportados em outra instância.

## 3. Boas práticas

- Use relatórios personalizados para indicadores específicos do seu time.
- Combine com os filtros de período das telas de relatório para recortes precisos.
- Exporte para Excel quando precisar de análise fora da plataforma.

## 4. Ativação do módulo

Antes de criar o primeiro relatório, é necessário **habilitar o recurso na instância**. O módulo é vendido como extra, com custo fixo mensal e um custo adicional por agente contratado.

1. Acesse o **Painel de Instâncias**.
2. Vá até as opções da instância do cliente e clique em **Alterar plano e extras**.
3. Marque a opção **Habilitar Relatórios Personalizados**.

> **Nota:** o painel exibe o custo fixo mensal e o custo adicional por agente contratado antes de você confirmar a alteração.

## 5. Criando um relatório personalizado

Com o recurso ativo, você já pode estruturar os dados:

1. Navegue até **Configurações > Relatórios Personalizados**.
2. Clique no botão **+ Adicionar** no canto superior direito.
3. Defina um **nome intuitivo** (ex.: “Performance de Suporte - Nível 1”) para facilitar a identificação futura.
4. Selecione os **Grupos de Acesso** que terão permissão para visualizar o relatório específico no painel principal.

> **Segurança da informação:** o vínculo ao Grupo de Acesso é essencial — o relatório só aparecerá para os usuários que pertencem aos grupos selecionados. Revise essa lista antes de salvar.

## 6. O editor de relatórios (montando o dashboard)

Ao clicar no ícone de edição do relatório recém-criado, você entra no **Editor de Relatório Personalizado**. O sistema funciona no formato **arrastar e soltar** (*drag and drop*):

- **Componentes disponíveis:** no menu esquerdo há categorias como Gráficos (Pizza, Linha, Funil), Tabelas e Métricas numéricas.
- **Organização:** arraste o componente para a tela central, redimensione os quadros e posicione-os lado a lado para montar o layout ideal.
- **Ações rápidas do componente:** na base do painel lateral, use **Duplicar** (clona o componente com todas as configurações de dados, filtros e visual já feitas) e **Excluir** (remove o elemento da tela).

### 6.1 Configurações do relatório (menu superior)

O botão **Configurações** abre um painel centralizado com **4 abas** que personalizam a estrutura de grade, a identidade visual, o comportamento dos filtros e a exportação. O botão **Visualizar** alterna para o Modo de Visualização, simulando a experiência do usuário final sem risco de alterar configurações.

| Aba | O que controla |
|---|---|
| Layout | Estrutura geométrica da tela e comportamento dos elementos na página. |
| Tema | Identidade visual e padrão de cores aplicado aos componentes de dados. |
| Filtros (Aparência) | Design e estética da seção superior onde ficam os Filtros Globais. |
| Avançado (Exportação) | Poder de extração de dados que o usuário final terá ao visualizar o painel pronto. |

### 6.2 Aba Layout — grade e comportamento

- **Número de Colunas:** define a largura do grid para o alinhamento dos componentes.
- **Altura das Linhas (px):** define a altura vertical de cada linha do grid.
- **Margem Entre Elementos (px):** controla o espaçamento interno (espaço em branco) entre os cards.
- **Layout Responsivo:** quando ativo, adapta os gráficos automaticamente a diferentes tamanhos de tela (computadores, tablets etc.).
- **Altura Automática:** ajusta a altura da grade dinamicamente com base no volume de conteúdo.
- **Flutuação de Elementos:** permite que os gráficos se reorganizem para preencher espaços vazios automaticamente.
- **Animações:** ativa transições visuais suaves ao mover ou redimensionar qualquer elemento.

### 6.3 Aba Tema — identidade visual e cores

Determina o padrão de cores aplicado aos componentes de dados, em dois caminhos:

- **Padrão do Sistema:** aplica as cores globais predefinidas da plataforma para a paleta primária, secundária e cores de estado (Sucesso, Erro, Aviso e Info).
- **Personalizado:** permite customizar individualmente os códigos hexadecimais de cada cor. Além das cores principais e de estado (em variações base, clara e escura), é possível configurar cores adicionais personalizadas (como Rosa, Amarelo e Roxo).

### 6.4 Aba Filtros (Aparência)

Foca exclusivamente no design da seção superior onde ficam os Filtros Globais:

| Campo | Descrição |
|---|---|
| Cor de Fundo | Define o estilo do bloco de filtros (ex.: estilo Surface). |
| Espaçamento Interno (px) | Define o padding interno da área de filtros, ajustável de 0 a 100 px. |
| Arredondamento das Bordas (px) | Ajusta o quão arredondados serão os cantos da caixa de filtros, de 0 a 50 px. |
| Sombra | Ativa ou desativa uma sombra sutil ao redor do bloco para dar profundidade ao layout. |

### 6.5 Aba Avançado — exportação

Controla o poder de extração de dados do usuário final ao visualizar o painel pronto:

- **Permitir Exportação:** chave geral que habilita ou desabilita a extração do relatório.
- **Formatos Disponíveis** (marque quais ficarão liberados para download nativo):
  - **PDF:** ideal para apresentações e relatórios executivos.
  - **Excel:** ideal para manipulação de dados em planilhas.
  - **Imagem (PNG):** ideal para compartilhamento rápido em apresentações ou chats.
  - **CSV:** formato leve para integração com outros sistemas.

### 6.6 Filtros Globais

Os Filtros Globais são seletores inteligentes posicionados no topo do relatório que afetam **todos os componentes da página de uma só vez** (ex.: mudar o período de análise de todos os gráficos com um clique).

1. **Identifique e customize:** dê um *Nome* ao filtro (rótulo exibido ao usuário, como “Período” ou “Setor”), adicione um texto de ajuda e um placeholder opcional.
2. **Escolha o tipo de filtro:** Intervalo de Datas ou Data Única; Lista Suspensa ou Intervalo Numérico; Seletor de Filas, Seletor de Usuários ou Seletor de Funil.
3. **Configurações dinâmicas:** cada tipo altera a seção inferior do formulário — no Seletor de Filas é possível habilitar *Permitir Seleção Múltipla*; no Intervalo de Datas define-se o formato de exibição (ex.: DD/MM/YYYY) e um valor padrão (ex.: *last 30 days*, *last 7 days* ou *today* ).

> **Vinculando o filtro aos gráficos:** para que o filtro global controle os gráficos, a vinculação é *manual* em cada elemento: selecione o Gráfico/Tabela → painel da direita (aba **Dados**) → **Dimensões Temporais** → altere o Tipo para **“Filtro Global”** → associe ao filtro criado.

## 7. Configuração de dados dos componentes

Ao clicar sobre um gráfico ou tabela inserido na tela, um painel de configuração se abre à direita. A aba **Dados** é o coração do relatório e reúne as opções disponíveis para aquele tipo de elemento:

> **Lista completa das medidas e dimensões:** o catálogo com o nome técnico, a agregação e o tipo de cada campo de todos os cubos está em Relatórios: Cubos e Medidas. Consulte ali quando a dúvida for “qual é o nome exato desta medida” ou “existe dimensão para quebrar por isso”.

| Seção | O que é (o “como”) | Exemplo |
|---|---|---|
| Medidas | Os dados numéricos e quantificáveis — definem o que será contado, somado ou extraído em média. Em gráficos, determinam a intensidade (Eixo Y); em tabelas, aparecem como colunas numéricas com os totais. | Histórico de Atendimentos Totais, Fechados ou Abertos. |
| Dimensões | Atributos categóricos e textuais que dão contexto às medidas — definem como os números serão divididos. Em gráficos, viram categorias do Eixo X e séries; em tabelas, colunas de agrupamento. | Por Atendente, Fila ou Status. |
| Dimensões Temporais | Campos de data/hora com inteligência de agrupamento de períodos — determinam a janela de tempo e como os dados serão fatiados (dia, mês, ano). O intervalo pode ser fixo ou dinâmico, atrelado aos filtros globais. | Janeiro de 2026; séries de evolução e tendência. |
| Filtros | Restringem a massa de dados exibindo apenas o que for relevante; usam um construtor lógico com condições simples, combinação por E (todas verdadeiras) ou OU (qualquer uma), e agrupamento de blocos. | Status igual a “Ativo”. |
| Ordenação | Define como os dados são organizados na tela: Crescente (↑) ou Decrescente (↓). Em gráficos, ordena as barras; em tabelas, define a linha que aparece primeiro. | Maiores faturamentos no topo. |
| Limite de Resultados | Restringe a quantidade máxima de registros que a consulta retorna. Em gráficos, ideal para Top N; em tabelas, controla a paginação e o volume de linhas. | Top 10 produtos mais vendidos. |

> **Mapa de Valores (humanização dos dados):** quando o banco retorna códigos (ex.: “ID 551” ou “F” e “W”), use *Dimensões → Configurar Mapa de Valores* e associe o “Valor Original” ao “Valor Exibido” — onde lê “551”, exiba “Joana”; onde lê “W”, exiba “WhatsApp”.

> **Múltiplos cubos:** o sistema permite selecionar medidas, dimensões e dimensões temporais de múltiplos cubos de dados, desde que haja correlação entre as bases — possibilitando visões combinadas e cruzamentos avançados no mesmo elemento. A quantidade permitida varia conforme o tipo de gráfico, e o próprio painel exibe um aviso sobre o limite.

## 8. Personalização visual e tipos de componente

Ao selecionar um componente e acessar a aba **Visual**, alguns blocos de customização aparecem. Os padrões de tipografia e aparência geral permanecem consistentes; o que muda é o conteúdo conforme o elemento.

### 8.1 Tipografia, aparência geral e estilo do widget

- **Título:** tamanho da fonte em pixels (ex.: 16px), peso (ex.: Semi-Negrito, Negrito) e paleta de cores.
- **Subtítulo:** descrições complementares — tamanho em pixels (ex.: 12px) e cor do texto (ex.: Text Secondary).
- **Estilo do Widget:** cor de fundo do card (ex.: Background), arredondamento das bordas (px) e espaçamento interno (px).
- **Cabeçalho:** marcar/desmarcar “Exibir Cabeçalho” e definir uma cor de fundo exclusiva para a linha do título.

### 8.2 Configurações de gráficos

Independentemente do modelo, os blocos de **Esquema de Cores** (Sistema ou Personalizada) e os **Elementos de Exibição** básicos — Mostrar Legenda (com posição: Rodapé, Topo etc.), Mostrar Valores nos Pontos e Animação — permanecem disponíveis. Especificidades:

| Gráfico | Recursos específicos |
|---|---|
| Pizza / Donut | Tipo de Gráfico: alterna entre Pizza (preenchimento circular completo) e Donut (anel com centro vazado, ideal para focar na proporção das partes em relação ao todo). |
| Funil | Orientação (sentido do afunilamento), Posição dos Labels e Ajustes de Gargalo (Largura e Altura do Gargalo, com valores decimais estritos entre 0 e 1). |
| Linha / Barra | Mostrar Grade (linhas horizontais/verticais ao fundo), Orientação (eixos na Vertical ou Horizontal) e Linha de Meta — traça uma linha horizontal de corte para acompanhar se o volume ou o tempo de resposta está dentro da meta. |

> **Gráficos combinados:** dentro do bloco *Configuração de Séries*, clicar sobre uma medida específica abre duas abas — **Visualização** (muda individualmente a forma de exibição de cada métrica, permitindo combinar uma linha cruzando por cima de barras) e **Formatação** (máscaras de valores: porcentagem, moeda ou duração).

### 8.3 Configurações de tabelas

- **Estilo de Visualização:** Listras Alternadas (Zebra), exibição de Bordas, modo Compacto (densidade menor) e Destacar Linha ao Passar o Mouse.
- **Navegação:** quantidade de Linhas por Página (ex.: 20) e Colunas Fixas (congeladas).
- **Configuração de Colunas:** clicar sobre o nome de uma coluna abre os ajustes individuais de totalizadores e máscaras de dados.

### 8.4 Configurações de métricas

**Número Único (KPI):**

- **KPIs e tendências:** Mostrar Ícone, Mostrar Comparação e Mini Gráfico de evolução dentro do card; Cores de Tendência semânticas (Positivo 🟢, Negativo 🔴, Neutro ⚪).
- **Formatação do valor:** tipo de formatação no menu suspenso e tipografia do valor (tamanho ajustável entre **12 e 200 px**, peso e cor).
- **Formatação Condicional (alertas visuais):** crie regras com o botão “+”, defina a condição (ex.: *Maior que* ) e o valor limite, escolha a nova cor/tamanho/peso, e marque “Piscar quando a regra for atingida” para chamar a atenção em métricas urgentes (filas transbordando, SLAs estourados).

**Velocímetro (Gauge):**

- **Escala:** Valor Mínimo e Máximo e Ângulo Inicial/Final em graus (ex.: de 180° a 0° renderiza um semicírculo inferior).
- **Exibição:** Mostrar Valor Central e Tipo de Formatação (porcentagem, moeda ou tempo).
- **Cores estéticas:** Cor da Agulha e Cor de Fundo da Escala.
- **Zonas de Cor:** com “+ Adicionar Zona”, fatie o arco em faixas coloridas para diagnóstico instantâneo (verde = OK, amarelo = Atenção, vermelho = Crítico).

### 8.5 Configuração Geral do componente

A aba **Geral** reúne as propriedades estruturais e de identificação:

- **Título:** nome identificador do componente (ex.: “Gráfico”).
- **Descrição:** campo livre para documentar a finalidade do indicador, regras de negócio ou instruções de leitura.
- **Posição e Tamanho (Dimensões no Grid):** *Largura* em colunas de grade (ex.: 12 colunas) e *Altura* em linhas de grade (ex.: 5 linhas).

## 9. Uso diário, portabilidade e boas práticas

- **Visualização da equipe:** uma vez salvo, o relatório aparece automaticamente no final da seção de *Painel e Indicadores* para todos os usuários que pertencem ao Grupo de Acesso configurado.
- **Portabilidade entre instâncias:** na listagem em *Configurações > Relatórios Personalizados*, use **Exportar** e, na nova instância, **Importar** — sem precisar reconstruir o dashboard.
- **Revisão de layout:** após salvar, utilize o botão **“Visualizar”** no topo do editor para conferir a disposição final dos painéis.
- Aproveite o módulo para **mapear gargalos**, medir volumes de demanda e garantir que a operação esteja fluindo com excelência.

## 10. Fonte SQLite (Datastore)

Um elemento de relatório pode ler do **Datastore** — o banco SQLite da instância — em vez de um cubo. É o caminho para cruzar dado do atendimento com uma tabela própria, sem exportar planilha. A configuração vai no `dataConfig` do elemento, com uma instrução de leitura e parâmetros nomeados ligados aos filtros globais do relatório.

> **Detalhes, exemplos e limites:** Datastore — relatórios com fonte SQLite. Antes de gravar o elemento, teste o SQL isoladamente: a ferramenta `reports_run_sql` devolve as colunas detectadas e as linhas, com os filtros simulados.

---

# Cubos, Medidas e Dimensões dos Relatórios

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/relatorios-cubos.html*

**Resumo.** O catálogo completo das fontes de dados que alimentam os relatórios personalizados: 73 cubos, 804 medidas e 1.911 dimensões, com o nome técnico de cada campo.

## 1. O que é um cubo

Todo componente de relatório personalizado lê de um **cubo**. O cubo não é uma tabela solta: é uma fonte já preparada para análise, que conhece os relacionamentos entre atendimento, fila, agente, contato, produto e oportunidade, e sabe calcular os indicadores no momento da consulta. É por isso que o mesmo cubo serve tanto para um cartão com um número único quanto para uma tabela com milhares de linhas agrupadas por atendente.

Ao configurar um gráfico ou tabela, a aba **Dados** do painel lateral lista o conteúdo desse cubo em quatro grupos: medidas, dimensões, dimensões temporais e filtros. Entender o papel de cada grupo é o que evita o erro mais comum — colocar uma medida onde deveria estar uma dimensão, e receber um total sem sentido.

### 1.1 As quatro peças

| Peça | Papel | Exemplo deste catálogo |
|---|---|---|
| Medida | Número que o sistema calcula: conta, soma, média, mínimo, máximo ou um valor já calculado (taxas e percentuais). É o que ganha destaque no gráfico. | `Chathistory.count` — total de atendimentos |
| Dimensão | Atributo que dá contexto ao número. Vira categoria, série ou coluna de agrupamento. | `Chathistory.queueName` — nome da fila |
| Dimensão temporal | Dimensão do tipo data/hora. Além de agrupar, recebe a inteligência de período (dia, semana, mês, ano) e pode ser ligada a um filtro global. | `Chathistory.startedAt` — início do atendimento |
| Segmento | Recorte pronto, definido pelo próprio cubo, aplicado sem montar condição na mão. | `Opportunities.onlyCarts` — apenas oportunidades com carrinho |

### 1.2 Como ler os nomes

O nome técnico é sempre `Cubo.campo`, e aparece assim na configuração salva do componente. Para contar atendimentos, use `Chathistory.count`; para somar o valor de oportunidades, `Opportunities.amount`; para agrupar chamadas por fila, `Callhistory.queueName`. Ao montar relatórios por script ou por integração, é esse par de nomes que identifica a medida e a dimensão — não o rótulo em português exibido na tela.

As agregações encontradas no catálogo:

| Agregação | Como se comporta |
|---|---|
| `count` | Conta registros. É a base de quase todos os indicadores de volume. |
| `countDistinct` | Conta valores diferentes, sem repetir. Serve para “quantos clientes distintos” ou “quantos agentes distintos”. |
| `sum` | Soma um valor numérico. Depende de uma dimensão coerente com a soma, senão o resultado soma coisas diferentes. |
| `avg` | Média do período, já ponderada pelos registros que entram no recorte. |
| `min` / `max` | Menor e maior valor observado — útil para extremos de tempo de espera e de atendimento. |
| `number` | Valor calculado pelo próprio cubo, como taxas de resposta rápida e nível de serviço em percentual. Não precisa de outra agregação. |

As dimensões aparecem em quatro tipos: número, texto, data/hora e sim/não. O tipo importa na hora de filtrar — faixa numérica para número, lista de valores para texto, intervalo para data/hora.

> **Dimensões ocultas:** algumas dimensões vêm marcadas como não visíveis no catálogo, em geral a chave primária do registro. Elas continuam existindo para o motor de consulta, mas não aparecem na lista do editor. Neste catálogo ficam identificadas com o selo oculta no editor.

### 1.3 Onde cada peça entra no componente

- **Medidas** — definem o número do gráfico (eixo de valor) e as colunas numéricas da tabela. Uma medida sozinha devolve o total do período.
- **Dimensões** — definem a quebra: categorias do eixo, séries, colunas de agrupamento. Uma mesma medida com dimensões diferentes gera visões diferentes do mesmo dado.
- **Dimensões temporais** — definem o período e o grão (dia, mês, ano) e são o ponto de ligação com os filtros globais do dashboard.
- **Filtros, ordenação e limite** — restringem, ordenam e cortam o resultado. O limite é o que transforma uma tabela completa em um Top N.

> **Regra prática:** antes de montar o gráfico, diga em voz alta a frase que ele deve responder — “quantos atendimentos *por fila* *no mês*”. O que vem depois de “quantos” é a medida; cada “por” é uma dimensão; o período é a dimensão temporal. Se a frase não fechar, o componente também não fecha.

## 2. Índice dos cubos

São 73 cubos: 60 de dados e 13 de relacionamento. Os cubos de relacionamento repetem as 21 medidas e as 71 dimensões de um cubo de origem e acrescentam um segundo participante — por exemplo, o agente que deu a primeira resposta ou o responsável pelo fechamento. Use o cubo de origem quando quiser o indicador geral; use o de relacionamento quando a pergunta for “por quem”. Os de relacionamento deste catálogo: `CallAnsweredByAgent`, `ChatClosedByAgent`, `ChatFirstRespondent`, `ChatInitiator`, `ContactPreferredAgent`, `FaqAuthor`, `OpportunityDeltaActor`, `OpportunityResponsible`, `RecordCloser`, `RecordCreator`, `TaskOwner`, `TaskResponsibles`, `Users`.

| Cubo | Título | Medidas | Dimensões | Segmentos |
|---|---|---|---|---|
| `AgentQueues` | Filas dos Agentes | 3 | 4 | 0 |
| `Agentstmastats` | Estatisticas de TMA por Agente | 12 | 11 | 0 |
| `Agentstmprstats` | Estatisticas de TMPR por Agente | 18 | 13 | 0 |
| `Agentstmraistats` | Estatisticas de TMR-IA (TMR com as mensagens de continuidade da IA) | 12 | 11 | 0 |
| `Agentstmrstats` | Estatisticas de TMR (tempo medio de resposta por turno) | 12 | 11 | 0 |
| `Assistantchathistory` | Historico de Atendimentos por Assistente IA | 25 | 24 | 0 |
| `Assistantnoanswer` | Perguntas Nao Respondidas | 4 | 10 | 0 |
| `Assistants` | Assistentes de IA | 4 | 22 | 0 |
| `Autosend` | Disparos de Mensagens | 24 | 28 | 0 |
| `CallAnsweredByAgent` | Histórico de Chamadas -> Agente que Atendeu | 21 | 71 | 0 |
| `Callhistory` | Historico de Chamadas | 10 | 15 | 0 |
| `Callopportunities` | Chamadas por Oportunidade | 3 | 3 | 0 |
| `Callqueues` | Chamadas por Fila | 15 | 10 | 0 |
| `Callusers` | Chamadas por Agente | 11 | 15 | 0 |
| `Campaigns` | Campanhas de Mensagens | 12 | 18 | 0 |
| `ChatClosedByAgent` | Histórico de Atendimentos -> Agente que Encerrou | 21 | 71 | 0 |
| `ChatFirstRespondent` | Histórico de Atendimentos -> Agente da Primeira Resposta | 21 | 71 | 0 |
| `Chathistory` | Historico de Atendimentos | 15 | 66 | 0 |
| `ChatInitiator` | Histórico de Atendimentos -> Iniciador | 21 | 71 | 0 |
| `Chatsopportunities` | Atendimentos por Oportunidade | 3 | 3 | 0 |
| `Chattags` | Etiquetas de Atendimento | 5 | 9 | 0 |
| `Companys` | Empresas | 9 | 22 | 0 |
| `ContactPreferredAgent` | Contatos -> Agente Preferencial | 21 | 71 | 0 |
| `Contacts` | Contatos | 16 | 54 | 2 |
| `Contactsgroups` | Grupos de Contatos | 1 | 3 | 0 |
| `Contactstags` | Etiquetas por Contato | 3 | 3 | 0 |
| `FaqAuthor` | Base de Conhecimento -> Autor | 21 | 71 | 0 |
| `Faqs` | Base de Conhecimento | 8 | 13 | 0 |
| `Faqsqueues` | FAQs por Fila | 3 | 3 | 0 |
| `Faqstags` | Etiquetas por FAQ | 3 | 3 | 0 |
| `Files` | Arquivos | 10 | 10 | 0 |
| `History` | Historico de Eventos | 12 | 9 | 0 |
| `Opportunities` | Opportunities | 37 | 127 | 7 |
| `Opportunitiescontacts` | Contatos por Oportunidade | 5 | 3 | 0 |
| `Opportunitiesdeltas` | Variacao de Valor por Etapa | 14 | 25 | 0 |
| `Opportunitiesfiles` | Arquivos por Oportunidade | 7 | 7 | 0 |
| `Opportunitieshistory` | Histórico de Oportunidades | 10 | 7 | 2 |
| `Opportunitiesproducts` | Produtos por Oportunidade | 7 | 20 | 0 |
| `Opportunitiestags` | Etiquetas por Oportunidade | 3 | 3 | 0 |
| `Opportunitiestimes` | Tempo por Estagio da Oportunidade | 7 | 8 | 0 |
| `OpportunityDeltaActor` | Delta de Valor -> Responsavel pela Saida | 21 | 71 | 0 |
| `OpportunityDeltaFromStage` | Variacao de Valor -> Etapa de Origem | 7 | 16 | 0 |
| `OpportunityDeltaToStage` | Variacao de Valor -> Etapa de Destino | 7 | 16 | 0 |
| `OpportunityFileProduct` | Anexos da Oportunidade -> Produto | 22 | 58 | 0 |
| `OpportunityResponsible` | Oportunidades -> Responsável | 21 | 71 | 0 |
| `OpportunityStageOrigin` | Oportunidades -> Etapa de Origem | 7 | 16 | 0 |
| `OpportunityTimePipeline` | Pipeline do Tempo Registrado | 7 | 22 | 0 |
| `OpportunityTimeStage` | Estagio do Tempo Registrado | 7 | 16 | 0 |
| `Origins` | Origens | 1 | 5 | 0 |
| `Persistentstore` | Armazenamento Persistente | 6 | 11 | 0 |
| `Pipelines` | Pipelines | 7 | 22 | 0 |
| `Pipestages` | Estagios do Pipeline | 7 | 16 | 0 |
| `Products` | Produtos e Servicos | 22 | 58 | 0 |
| `Productsqueues` | Produtos por Fila | 3 | 3 | 0 |
| `Queues` | Filas de Atendimento | 20 | 32 | 0 |
| `Reasons` | Motivos de Pausa | 5 | 11 | 0 |
| `Reasonsqueues` | Motivos por Fila | 1 | 3 | 0 |
| `RecordCloser` | Geral -> Responsável pelo Fechamento | 21 | 71 | 0 |
| `RecordCreator` | Geral -> Criador do Registro | 21 | 71 | 0 |
| `Remotesupportsessions` | Sessoes de Suporte Remoto | 12 | 16 | 0 |
| `SupervisorQueues` | Filas dos Supervisores | 3 | 3 | 0 |
| `Surveys` | Pesquisas de Satisfacao | 9 | 13 | 0 |
| `Tags` | Etiquetas | 6 | 11 | 0 |
| `TaskOwner` | Tarefas -> Proprietário | 21 | 71 | 0 |
| `TaskResponsibles` | Tarefas -> Responsáveis | 21 | 71 | 0 |
| `Tasks` | Tasks | 13 | 18 | 0 |
| `Taskscontacts` | Contatos por Tarefa | 3 | 5 | 0 |
| `Tasksfiles` | Arquivos por Tarefa | 1 | 4 | 0 |
| `Taskstags` | Etiquetas por Tarefa | 3 | 3 | 0 |
| `Taskstimes` | Apontamentos de Tempo | 5 | 9 | 0 |
| `Tasksusers` | Responsaveis por Tarefa | 3 | 3 | 0 |
| `Users` | Usuarios | 21 | 71 | 0 |
| `Visualgroup` | Grupos Visuais | 1 | 5 | 0 |

## 3. Catálogo detalhado

Cada bloco traz a descrição do cubo, a lista de medidas com a agregação de cada uma e a lista de dimensões com o tipo. O sinal “—” aparece onde o catálogo não traz descrição para o campo; nesse caso, o nome técnico e o tipo são a referência.

### AgentQueues

**Filas dos Agentes** — 3 medidas e 4 dimensões.

Relacionamento entre agentes e filas de atendimento. Define quais filas cada agente tem acesso para receber e realizar atendimentos.

| Medida | Agregação | O que representa |
|---|---|---|
| `AgentQueues.count` | contagem de registros | Total de relacionamentos agente-fila |
| `AgentQueues.distinctUsers` | contagem de valores distintos | Total de agentes distintos |
| `AgentQueues.distinctQueues` | contagem de valores distintos | Total de filas distintas |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `AgentQueues.id` oculta no editor | número | — |
| `AgentQueues.fk_user` | número | ID do usuário (agente) |
| `AgentQueues.fk_queue` | número | ID da fila |
| `AgentQueues.status` | número | Status (1 - Ativo, 0 - Inativo) |

### Agentstmastats

**Estatisticas de TMA por Agente** — 12 medidas e 11 dimensões.

Estatisticas de Tempo Medio de Atendimento (TMA) por agente. Registra quando um atendimento entra e sai da lista de atendimentos de um usuario, permitindo calcular o tempo que cada agente leva para finalizar seus atendimentos.

| Medida | Agregação | O que representa |
|---|---|---|
| `Agentstmastats.count` | contagem de registros | Total de registros de tempo médio de atendimento |
| `Agentstmastats.avgHandlingTime` | média | Tempo médio de atendimento (TMA) em segundos |
| `Agentstmastats.avgHandlingTimeMinutes` | média | Tempo médio de atendimento (TMA) em minutos |
| `Agentstmastats.totalHandlingTime` | soma | Tempo total de atendimento em segundos |
| `Agentstmastats.totalHandlingTimeMinutes` | soma | Tempo total de atendimento em minutos |
| `Agentstmastats.minHandlingTime` | mínimo | Tempo mínimo de atendimento em segundos |
| `Agentstmastats.maxHandlingTime` | máximo | Tempo máximo de atendimento em segundos |
| `Agentstmastats.countInProgress` | contagem de registros | Total de atendimentos em andamento |
| `Agentstmastats.countCompleted` | contagem de registros | Total de atendimentos concluídos |
| `Agentstmastats.countQuick` | contagem de registros | Atendimentos rápidos (menos de 5 minutos) |
| `Agentstmastats.countMedium` | contagem de registros | Atendimentos médios (5-15 minutos) |
| `Agentstmastats.countLong` | contagem de registros | Atendimentos longos (mais de 15 minutos) |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Agentstmastats.id` oculta no editor | número | — |
| `Agentstmastats.fkUser` | número | ID do usuário/agente |
| `Agentstmastats.fkChat` | número | ID do atendimento |
| `Agentstmastats.clientid` | texto | Identificador do cliente |
| `Agentstmastats.handlingTimeSeconds` | número | Tempo de atendimento em segundos |
| `Agentstmastats.handlingTimeMinutes` | número | Tempo de atendimento em minutos |
| `Agentstmastats.handlingTimeRange` | texto | Faixa de tempo de atendimento |
| `Agentstmastats.status` | texto | Status do atendimento |
| `Agentstmastats.start` | data/hora | Data/hora de início (entrada na lista do agente) |
| `Agentstmastats.end` | data/hora | Data/hora de fim (saída da lista do agente) |
| `Agentstmastats.lastbisync` | data/hora | Última sincronização BI |

### Agentstmprstats

**Estatisticas de TMPR por Agente** — 18 medidas e 13 dimensões.

Estatisticas de Tempo Medio de Primeira Resposta (TMPR) por agente. Registra dois tipos de tempo: desde o inicio do atendimento ate a primeira resposta, e desde a atribuicao ao agente ate a primeira resposta.

| Medida | Agregação | O que representa |
|---|---|---|
| `Agentstmprstats.count` | contagem de registros | Total de registros de tempo de primeira resposta |
| `Agentstmprstats.avgFirstResponseTime` | média | Tempo médio de primeira resposta desde início do atendimento (segundos) |
| `Agentstmprstats.avgFirstResponseTimeMinutes` | média | Tempo médio de primeira resposta desde início (minutos) |
| `Agentstmprstats.avgFirstResponseTimeAfterAssignment` | média | Tempo médio de primeira resposta desde atribuição ao agente (segundos) |
| `Agentstmprstats.avgFirstResponseTimeAfterAssignmentMinutes` | média | Tempo médio de primeira resposta desde atribuição (minutos) |
| `Agentstmprstats.totalFirstResponseTime` | soma | Tempo total de primeira resposta desde início (segundos) |
| `Agentstmprstats.totalFirstResponseTimeAfterAssignment` | soma | Tempo total de primeira resposta desde atribuição (segundos) |
| `Agentstmprstats.minFirstResponseTime` | mínimo | Tempo mínimo de primeira resposta desde início (segundos) |
| `Agentstmprstats.maxFirstResponseTime` | máximo | Tempo máximo de primeira resposta desde início (segundos) |
| `Agentstmprstats.minFirstResponseTimeAfterAssignment` | mínimo | Tempo mínimo de primeira resposta desde atribuição (segundos) |
| `Agentstmprstats.maxFirstResponseTimeAfterAssignment` | máximo | Tempo máximo de primeira resposta desde atribuição (segundos) |
| `Agentstmprstats.countQuickResponse` | contagem de registros | Respostas rápidas (menos de 1 minuto desde início) |
| `Agentstmprstats.countQuickResponseAfterAssignment` | contagem de registros | Respostas rápidas (menos de 1 minuto desde atribuição) |
| `Agentstmprstats.countMediumResponse` | contagem de registros | Respostas médias (1-5 minutos desde início) |
| `Agentstmprstats.countSlowResponse` | contagem de registros | Respostas lentas (mais de 5 minutos desde início) |
| `Agentstmprstats.quickResponseRate` | valor calculado | Taxa de resposta rápida após atribuição (%) |
| `Agentstmprstats.serviceLevel60s` | valor calculado | Nível de serviço 60s após atribuição (%) |
| `Agentstmprstats.serviceLevel120s` | valor calculado | Nível de serviço 120s após atribuição (%) |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Agentstmprstats.id` oculta no editor | número | — |
| `Agentstmprstats.fkUser` | número | ID do usuário/agente |
| `Agentstmprstats.fkChat` | número | ID do atendimento |
| `Agentstmprstats.clientid` | texto | Identificador do cliente |
| `Agentstmprstats.time` | número | Tempo de primeira resposta desde início do atendimento (segundos) |
| `Agentstmprstats.timea` | número | Tempo de primeira resposta desde atribuição ao agente (segundos) |
| `Agentstmprstats.timeMinutes` | número | Tempo de primeira resposta desde início (minutos) |
| `Agentstmprstats.timeaMinutes` | número | Tempo de primeira resposta desde atribuição (minutos) |
| `Agentstmprstats.responseTimeRange` | texto | Faixa de tempo de resposta desde início |
| `Agentstmprstats.responseTimeRangeAfterAssignment` | texto | Faixa de tempo de resposta desde atribuição |
| `Agentstmprstats.responseSpeed` | texto | Classificação de velocidade de resposta |
| `Agentstmprstats.date` | data/hora | Data da estatística |
| `Agentstmprstats.lastbisync` | data/hora | Última sincronização BI |

### Agentstmraistats

**Estatisticas de TMR-IA (TMR com as mensagens de continuidade da IA)** — 12 medidas e 11 dimensões.

TMR-IA por troca de turno: como o TMR (cubo Agentstmrstats), mas a mensagem de continuidade enviada pela IA em nome do atendente (aviso de espera ou lembrete) tambem fecha o turno. Cada linha e uma troca de turno, com o tempo entre a primeira mensagem do cliente e a primeira resposta do agente ou da IA em nome dele. Use avgResponseTime para o TMR-IA e count para o numero de trocas de turno, agrupando por agente, fila, atendimento ou data.

| Medida | Agregação | O que representa |
|---|---|---|
| `Agentstmraistats.count` | contagem de registros | Total de trocas de turno fechadas por resposta do agente ou mensagem de continuidade da IA |
| `Agentstmraistats.avgResponseTime` | média | TMR-IA - tempo medio de resposta por troca de turno, contando as mensagens de continuidade da IA (segundos) |
| `Agentstmraistats.avgResponseTimeMinutes` | média | TMR-IA - tempo medio de resposta por troca de turno, contando as mensagens de continuidade da IA (minutos) |
| `Agentstmraistats.totalResponseTime` | soma | Soma dos tempos de resposta das trocas de turno (segundos) |
| `Agentstmraistats.minResponseTime` | mínimo | Menor tempo de resposta de uma troca de turno (segundos) |
| `Agentstmraistats.maxResponseTime` | máximo | Maior tempo de resposta de uma troca de turno (segundos) |
| `Agentstmraistats.countChats` | contagem de valores distintos | Atendimentos com ao menos uma troca de turno respondida |
| `Agentstmraistats.countQuickResponse` | contagem de registros | Trocas de turno respondidas em menos de 1 minuto |
| `Agentstmraistats.countMediumResponse` | contagem de registros | Trocas de turno respondidas entre 1 e 5 minutos |
| `Agentstmraistats.countSlowResponse` | contagem de registros | Trocas de turno respondidas em 5 minutos ou mais |
| `Agentstmraistats.serviceLevel60s` | valor calculado | Percentual de trocas de turno respondidas em ate 60 segundos |
| `Agentstmraistats.serviceLevel120s` | valor calculado | Percentual de trocas de turno respondidas em ate 120 segundos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Agentstmraistats.id` oculta no editor | número | — |
| `Agentstmraistats.fkUser` | número | ID do agente que respondeu (ou em nome de quem a IA enviou a mensagem de continuidade) |
| `Agentstmraistats.fkQueue` | número | ID da fila do atendimento |
| `Agentstmraistats.fkChat` | número | ID do atendimento |
| `Agentstmraistats.clientid` | texto | Identificador do cliente |
| `Agentstmraistats.time` | número | Tempo de resposta da troca de turno (segundos) |
| `Agentstmraistats.timeMinutes` | número | Tempo de resposta da troca de turno (minutos) |
| `Agentstmraistats.responseTimeRange` | texto | Faixa do tempo de resposta da troca de turno |
| `Agentstmraistats.responseSpeed` | texto | Classificacao da velocidade de resposta |
| `Agentstmraistats.date` | data/hora | Data/hora da resposta (ou da mensagem de continuidade da IA) que fechou o turno |
| `Agentstmraistats.lastbisync` | data/hora | Ultima sincronizacao BI |

### Agentstmrstats

**Estatisticas de TMR (tempo medio de resposta por turno)** — 12 medidas e 11 dimensões.

Tempo Medio de Resposta (TMR) por troca de turno: cada linha e uma vez em que o cliente falou e um agente respondeu, com o tempo entre a primeira mensagem do cliente e a primeira resposta do agente. Use avgResponseTime para o TMR e count para o numero de trocas de turno, agrupando por agente, fila, atendimento ou data.

| Medida | Agregação | O que representa |
|---|---|---|
| `Agentstmrstats.count` | contagem de registros | Total de trocas de turno respondidas |
| `Agentstmrstats.avgResponseTime` | média | TMR - tempo medio de resposta por troca de turno (segundos) |
| `Agentstmrstats.avgResponseTimeMinutes` | média | TMR - tempo medio de resposta por troca de turno (minutos) |
| `Agentstmrstats.totalResponseTime` | soma | Soma dos tempos de resposta das trocas de turno (segundos) |
| `Agentstmrstats.minResponseTime` | mínimo | Menor tempo de resposta de uma troca de turno (segundos) |
| `Agentstmrstats.maxResponseTime` | máximo | Maior tempo de resposta de uma troca de turno (segundos) |
| `Agentstmrstats.countChats` | contagem de valores distintos | Atendimentos com ao menos uma troca de turno respondida |
| `Agentstmrstats.countQuickResponse` | contagem de registros | Trocas de turno respondidas em menos de 1 minuto |
| `Agentstmrstats.countMediumResponse` | contagem de registros | Trocas de turno respondidas entre 1 e 5 minutos |
| `Agentstmrstats.countSlowResponse` | contagem de registros | Trocas de turno respondidas em 5 minutos ou mais |
| `Agentstmrstats.serviceLevel60s` | valor calculado | Percentual de trocas de turno respondidas em ate 60 segundos |
| `Agentstmrstats.serviceLevel120s` | valor calculado | Percentual de trocas de turno respondidas em ate 120 segundos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Agentstmrstats.id` oculta no editor | número | — |
| `Agentstmrstats.fkUser` | número | ID do agente que respondeu |
| `Agentstmrstats.fkQueue` | número | ID da fila do atendimento |
| `Agentstmrstats.fkChat` | número | ID do atendimento |
| `Agentstmrstats.clientid` | texto | Identificador do cliente |
| `Agentstmrstats.time` | número | Tempo de resposta da troca de turno (segundos) |
| `Agentstmrstats.timeMinutes` | número | Tempo de resposta da troca de turno (minutos) |
| `Agentstmrstats.responseTimeRange` | texto | Faixa do tempo de resposta da troca de turno |
| `Agentstmrstats.responseSpeed` | texto | Classificacao da velocidade de resposta |
| `Agentstmrstats.date` | data/hora | Data/hora da resposta que fechou o turno |
| `Agentstmrstats.lastbisync` | data/hora | Ultima sincronizacao BI |

### Assistantchathistory

**Historico de Atendimentos por Assistente IA** — 25 medidas e 24 dimensões.

Historico de atendimentos realizados por assistentes de IA. Contem metricas de taxa de sucesso, tempo de atendimento, consultas a base de conhecimento, execucao de funcoes e analise de mensagens.

| Medida | Agregação | O que representa |
|---|---|---|
| `Assistantchathistory.count` | contagem de registros | Total de atendimentos por assistente |
| `Assistantchathistory.countSuccess` | contagem de registros | Atendimentos com sucesso |
| `Assistantchathistory.countFailure` | contagem de registros | Atendimentos com falha |
| `Assistantchathistory.countNeutral` | contagem de registros | Atendimentos neutros |
| `Assistantchathistory.countInProgress` | contagem de registros | Atendimentos em andamento |
| `Assistantchathistory.countCompleted` | contagem de registros | Atendimentos finalizados |
| `Assistantchathistory.successRate` | valor calculado | Taxa de sucesso (%) |
| `Assistantchathistory.avgDurationSeconds` | média | Duracao media do atendimento (segundos) |
| `Assistantchathistory.avgTimeToResultSeconds` | média | Tempo medio ate definicao do resultado (segundos) |
| `Assistantchathistory.totalKbQueries` | soma | Total de consultas a base de conhecimento |
| `Assistantchathistory.avgKbQueries` | média | Media de consultas KB por atendimento |
| `Assistantchathistory.totalFuncExecutions` | soma | Total de funcoes executadas |
| `Assistantchathistory.avgFuncExecutions` | média | Media de funcoes executadas por atendimento |
| `Assistantchathistory.totalVoiceSeconds` | soma | Total de segundos de voz faturados pelo provedor |
| `Assistantchathistory.avgVoiceSeconds` | média | Media de segundos de voz por atendimento |
| `Assistantchathistory.totalMsgsSent` | soma | Total de mensagens enviadas pelo assistente |
| `Assistantchathistory.avgMsgsSent` | média | Media de mensagens enviadas por atendimento |
| `Assistantchathistory.totalMsgsReceived` | soma | Total de mensagens recebidas do cliente |
| `Assistantchathistory.avgMsgsReceived` | média | Media de mensagens recebidas por atendimento |
| `Assistantchathistory.totalMessages` | soma | Total de mensagens (enviadas + recebidas) |
| `Assistantchathistory.avgTotalMessages` | média | Media de mensagens por atendimento |
| `Assistantchathistory.countExternalTransfer` | contagem de registros | Transferencias externas (para humano/fila) |
| `Assistantchathistory.countAssistantTransfer` | contagem de registros | Transferencias para outro assistente |
| `Assistantchathistory.countExternalClose` | contagem de registros | Encerramentos externos (pelo sistema/humano) |
| `Assistantchathistory.countAssistantClose` | contagem de registros | Encerramentos pelo assistente |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Assistantchathistory.id` oculta no editor | número | — |
| `Assistantchathistory.fk_chat` | número | ID do chat associado |
| `Assistantchathistory.fk_assistant` | número | ID do assistente |
| `Assistantchathistory.fk_queue` | número | ID da fila |
| `Assistantchathistory.result` | número | Resultado (0-Neutro, 1-Sucesso, 2-Falha) |
| `Assistantchathistory.resultLabel` | texto | Resultado (texto) |
| `Assistantchathistory.exitreason` | número | Motivo de saida (0-Transf. externa, 1-Transf. assistente, 2-Encerr. externo, 3-Encerr. assistente) |
| `Assistantchathistory.exitreasonLabel` | texto | Motivo de saida (texto) |
| `Assistantchathistory.obs` | texto | Observacoes |
| `Assistantchathistory.msgssent` | número | Mensagens enviadas |
| `Assistantchathistory.msgsreceived` | número | Mensagens recebidas |
| `Assistantchathistory.kbquerys` | número | Consultas a base de conhecimento |
| `Assistantchathistory.funcexecutions` | número | Funcoes executadas |
| `Assistantchathistory.voiceseconds` | número | Segundos de voz faturados pelo provedor |
| `Assistantchathistory.begintime` | data/hora | Data/hora de inicio do atendimento |
| `Assistantchathistory.resulttime` | data/hora | Data/hora da definicao do resultado |
| `Assistantchathistory.endtime` | data/hora | Data/hora de encerramento |
| `Assistantchathistory.createdAt` | data/hora | Data de criacao do registro |
| `Assistantchathistory.updatedAt` | data/hora | Data de atualizacao do registro |
| `Assistantchathistory.begintimeHour` | número | Hora de inicio (0-23) |
| `Assistantchathistory.begintimeDayOfWeek` | número | Dia da semana (1-Domingo a 7-Sabado) |
| `Assistantchathistory.begintimeDayOfWeekLabel` | texto | Dia da semana (texto) |
| `Assistantchathistory.assistant_name` | texto | Nome do assistente de IA |
| `Assistantchathistory.queue_name` | texto | Nome da fila |

### Assistantnoanswer

**Perguntas Nao Respondidas** — 4 medidas e 10 dimensões.

Registro de perguntas que os assistentes de IA nao conseguiram responder. Util para identificar gaps na base de conhecimento e melhorar o treinamento dos assistentes.

| Medida | Agregação | O que representa |
|---|---|---|
| `Assistantnoanswer.count` | contagem de registros | Total de perguntas nao respondidas |
| `Assistantnoanswer.countDistinctAssistants` | contagem de valores distintos | Quantidade de assistentes distintos |
| `Assistantnoanswer.totalOccurrences` | soma | Total de ocorrencias |
| `Assistantnoanswer.avgOccurrences` | média | Media de ocorrencias por pergunta |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Assistantnoanswer.id` oculta no editor | número | — |
| `Assistantnoanswer.fk_assistant` | número | ID do assistente |
| `Assistantnoanswer.query` | texto | Pergunta que nao foi respondida |
| `Assistantnoanswer.occurrences` | número | Quantidade de vezes que a pergunta foi feita |
| `Assistantnoanswer.queryLength` | número | Tamanho da pergunta (caracteres) |
| `Assistantnoanswer.createdAt` | data/hora | Data de criacao do registro |
| `Assistantnoanswer.updatedAt` | data/hora | Data de atualizacao do registro |
| `Assistantnoanswer.createdAtHour` | número | Hora de criacao (0-23) |
| `Assistantnoanswer.createdAtDayOfWeek` | número | Dia da semana (1-Domingo a 7-Sabado) |
| `Assistantnoanswer.createdAtDayOfWeekLabel` | texto | Dia da semana (texto) |

### Assistants

**Assistentes de IA** — 4 medidas e 22 dimensões.

Cadastro de assistentes de IA. Contem configuracoes, parametros de modelo, integracao com base de conhecimento e funcoes.

| Medida | Agregação | O que representa |
|---|---|---|
| `Assistants.count` | contagem de registros | Total de assistentes |
| `Assistants.countActive` | contagem de registros | Assistentes ativos (nao bloqueados) |
| `Assistants.countLocked` | contagem de registros | Assistentes bloqueados |
| `Assistants.avgTemperature` | média | Temperatura media configurada |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Assistants.id` oculta no editor | número | — |
| `Assistants.name` | texto | Nome do assistente |
| `Assistants.signaturename` | texto | Nome de assinatura do assistente |
| `Assistants.internaldescription` | texto | Descricao interna |
| `Assistants.type` | número | Tipo do assistente |
| `Assistants.locked` | número | Bloqueado (0-Nao, 1-Sim) |
| `Assistants.selfstart` | número | Inicio automatico |
| `Assistants.kbtopk` | número | Top-K para busca na base de conhecimento |
| `Assistants.msgslimit` | número | Limite de mensagens |
| `Assistants.temperature` | número | Temperatura do modelo |
| `Assistants.topp` | número | Top-P do modelo |
| `Assistants.lookinproducts` | número | Busca em produtos (0-Nao, 1-Sim) |
| `Assistants.productsignoreunavailable` | número | Ignorar produtos indisponiveis na busca (0-Nao, 1-Sim) |
| `Assistants.usebuttons` | número | Usar botoes (0-Nao, 1-Sim) |
| `Assistants.allowdirectmessage` | número | Permitir mensagem direta (0-Nao, 1-Sim) |
| `Assistants.enablelog` | número | Log habilitado (0-Nao, 1-Sim) |
| `Assistants.enablelangfuse` | número | Langfuse habilitado (0-Nao, 1-Sim) |
| `Assistants.transferresult` | número | Resultado ao transferir (0, 1, 2) |
| `Assistants.terminateresult` | número | Resultado ao encerrar (0, 1, 2) |
| `Assistants.superdebug` | número | Debug detalhado das interacoes com o LLM (0-Nao, 1-Sim) |
| `Assistants.createdAt` | data/hora | Data de criacao |
| `Assistants.updatedAt` | data/hora | Data de atualizacao |

### Autosend

**Disparos de Mensagens** — 24 medidas e 28 dimensões.

Registro de disparos de mensagens de campanhas ou via API. Contem informacoes sobre envio de mensagens individuais para contatos, incluindo status de entrega, leitura e resposta.

| Medida | Agregação | O que representa |
|---|---|---|
| `Autosend.count` | contagem de registros | Total de disparos |
| `Autosend.countPending` | contagem de registros | Na fila aguardando processamento |
| `Autosend.countAccepted` | contagem de registros | Aceitos pela Meta / Enviados com sucesso |
| `Autosend.countSent` | contagem de registros | Enviados ao cliente |
| `Autosend.countDelivered` | contagem de registros | Recebidos pelo cliente |
| `Autosend.countRead` | contagem de registros | Lidos pelo cliente |
| `Autosend.countFailed` | contagem de registros | Falhas (todos os tipos de erro) |
| `Autosend.countRetrying` | contagem de registros | Tentativas de reenvio |
| `Autosend.countWaitingClosure` | contagem de registros | Aguardando encerramento do atendimento |
| `Autosend.countWaitingAuthorization` | contagem de registros | Aguardando autorização de envio |
| `Autosend.countAnswered` | contagem de registros | Disparos com resposta do cliente |
| `Autosend.deliveryRate` | valor calculado | Taxa de entrega (%) |
| `Autosend.readRate` | valor calculado | Taxa de leitura (%) |
| `Autosend.responseRate` | valor calculado | Taxa de resposta (%) |
| `Autosend.failureRate` | valor calculado | Taxa de falha (%) |
| `Autosend.countFromCampaigns` | contagem de registros | Disparos de campanhas |
| `Autosend.countFromAPI` | contagem de registros | Disparos via API |
| `Autosend.countMarketingCampaign` | contagem de registros | Disparos de campanha de marketing |
| `Autosend.countUtilityCampaign` | contagem de registros | Disparos de campanha utilitária |
| `Autosend.countDefaultDest` | contagem de registros | Destino padrão da fila |
| `Autosend.countIVRDest` | contagem de registros | Destino para IVR |
| `Autosend.countDirectTransfer` | contagem de registros | Transferência direta |
| `Autosend.avgRetryCount` | média | Média de tentativas de reenvio |
| `Autosend.totalRetries` | soma | Total de tentativas de reenvio |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Autosend.id` oculta no editor | número | — |
| `Autosend.queueId` | número | ID da fila |
| `Autosend.campaignid` | número | ID da campanha |
| `Autosend.campaigntype` | número | Tipo de campanha (0-Não especificado, 1-Marketing, 2-Utilidades) |
| `Autosend.campaignname` | texto | Nome da campanha |
| `Autosend.number` | texto | Número do destinatário |
| `Autosend.country` | texto | País do destinatário |
| `Autosend.status` | número | Status do disparo |
| `Autosend.statusCategory` | texto | Categoria do status (PENDING, SUCCESS, TRYING, FAILED, UNKNOWN) |
| `Autosend.answered` | número | Cliente respondeu (0-Não, 1-Sim) |
| `Autosend.desttype` | número | Tipo de destino (0-Padrão, 1-IVR, 2-Transferência direta) |
| `Autosend.destivr` | número | ID do IVR de destino |
| `Autosend.templateid` | número | ID do template |
| `Autosend.fkChat` | número | ID do atendimento aberto pela resposta do cliente |
| `Autosend.messageid` | texto | ID da mensagem |
| `Autosend.serviceid` | texto | Service ID |
| `Autosend.retryCount` | número | Número de tentativas |
| `Autosend.actionwhenopen` | número | Ação quando atendimento aberto (0-Enviar, 1-Falha, 2-Fila) |
| `Autosend.hidden` | número | Oculto (0-Não, 1-Sim) |
| `Autosend.replytime` | número | Tempo considerado como resposta (segundos) |
| `Autosend.text` | texto | Texto da mensagem |
| `Autosend.extdata` | texto | Dados externos |
| `Autosend.extflag` | número | Flag externo |
| `Autosend.error` | texto | Erro (JSON) |
| `Autosend.source` | texto | Origem do disparo |
| `Autosend.createdAt` | data/hora | Data de criação |
| `Autosend.updatedAt` | data/hora | Data de atualização |
| `Autosend.lasttry` | data/hora | Data da última tentativa |

### CallAnsweredByAgent

**Histórico de Chamadas -> Agente que Atendeu** — 21 medidas e 71 dimensões.

Agente que atendeu a chamada telefonica. Permite analisar a distribuicao de chamadas entre agentes.

| Medida | Agregação | O que representa |
|---|---|---|
| `CallAnsweredByAgent.count` | contagem de registros | Total de usuários ativos |
| `CallAnsweredByAgent.countActive` | contagem de registros | Usuários ativos |
| `CallAnsweredByAgent.countInactive` | contagem de registros | Usuários inativos |
| `CallAnsweredByAgent.countAdmins` | contagem de registros | Administradores |
| `CallAnsweredByAgent.countSupervisors` | contagem de registros | Supervisores, incluindo agentes com permissão |
| `CallAnsweredByAgent.countAgents` | contagem de registros | Agentes |
| `CallAnsweredByAgent.countLocked` | contagem de registros | Usuários bloqueados |
| `CallAnsweredByAgent.avgChatsToday` | média | Média de chats por usuário hoje |
| `CallAnsweredByAgent.totalChatsToday` | soma | Total de chats hoje |
| `CallAnsweredByAgent.avgCallsToday` | média | Média de chamadas por usuário hoje |
| `CallAnsweredByAgent.totalCallsToday` | soma | Total de chamadas hoje |
| `CallAnsweredByAgent.avgMaxChats` | média | Média de limite de chats simultâneos |
| `CallAnsweredByAgent.countWithWeakPassword` | contagem de registros | Usuários com senha fraca |
| `CallAnsweredByAgent.countWith2FA` | contagem de registros | Usuários com autenticação de 2 fatores |
| `CallAnsweredByAgent.avgChatTMA` | média | Tempo médio de atendimento de chat (total) em segundos |
| `CallAnsweredByAgent.avgChatTMAA` | média | Tempo médio de atendimento de chat (atribuído) em segundos |
| `CallAnsweredByAgent.avgChatTMPR` | média | Tempo médio de primeira resposta de chat (total) em segundos |
| `CallAnsweredByAgent.avgChatTMPRA` | média | Tempo médio de primeira resposta de chat (atribuído) em segundos |
| `CallAnsweredByAgent.avgCallTMA` | média | Tempo médio de atendimento de chamadas em segundos |
| `CallAnsweredByAgent.countWithAutoLogin` | contagem de registros | Usuários com auto-login habilitado |
| `CallAnsweredByAgent.countWithAllContactsGroups` | contagem de registros | Usuários com acesso a todos os grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `CallAnsweredByAgent.id` oculta no editor | número | — |
| `CallAnsweredByAgent.username` | texto | Nome de usuário |
| `CallAnsweredByAgent.fullname` | texto | Nome completo |
| `CallAnsweredByAgent.type` | número | Tipo (0-Admin, 1-Supervisor, 2-Agente) |
| `CallAnsweredByAgent.locked` | número | Bloqueado (0-Não, 1-Sim) |
| `CallAnsweredByAgent.sipuser` | texto | Usuário SIP |
| `CallAnsweredByAgent.maxchats` | número | Máximo de chats simultâneos |
| `CallAnsweredByAgent.chatenabled` | número | Chat habilitado |
| `CallAnsweredByAgent.tasksenabled` | número | Tarefas habilitadas |
| `CallAnsweredByAgent.tasksmonitor` | número | Monitor de tarefas habilitado |
| `CallAnsweredByAgent.enablesoftphone` | número | Softphone habilitado |
| `CallAnsweredByAgent.enabletwofa` | número | 2FA habilitado |
| `CallAnsweredByAgent.autologin` | número | Auto-login habilitado (0-Não, 1-Sim) |
| `CallAnsweredByAgent.allcontactsgroups` | número | Acesso a todos os grupos de contatos (0-Não, 1-Sim) |
| `CallAnsweredByAgent.contactsgroups` | texto | Array JSON de IDs de grupos de contatos |
| `CallAnsweredByAgent.tags` | texto | Array JSON de strings com filtros/tags |
| `CallAnsweredByAgent.hasTag` | sim/não | Verifica se o item possui a etiqueta cujo ID foi especificado |
| `CallAnsweredByAgent.hasContactGroups` | sim/não | Verifica se o item possui o grupo de contatos cujo ID foi especificado |
| `CallAnsweredByAgent.hasAnyContactGroups` | número | Verifica se usuário tem algum grupo de contato |
| `CallAnsweredByAgent.hasAnyTags` | número | Verifica se usuário tem alguma tag |
| `CallAnsweredByAgent.contactGroupsCount` | número | Quantidade de grupos de contatos do usuário |
| `CallAnsweredByAgent.tagsCount` | número | Quantidade de tags do usuário |
| `CallAnsweredByAgent.chattma` | número | TMA de chat - tempo total (segundos) |
| `CallAnsweredByAgent.chattmaa` | número | TMA de chat - tempo atribuído (segundos) |
| `CallAnsweredByAgent.chattmpr` | número | TMPR de chat - tempo total (segundos) |
| `CallAnsweredByAgent.chattmpra` | número | TMPR de chat - tempo atribuído (segundos) |
| `CallAnsweredByAgent.calltma` | número | TMA de chamadas (segundos) |
| `CallAnsweredByAgent.canaccessabandoned` | número | Pode acessar abandonados |
| `CallAnsweredByAgent.cancreatecampaigns` | número | Pode criar campanhas |
| `CallAnsweredByAgent.candropqueuecall` | número | Pode derrubar chamada da fila |
| `CallAnsweredByAgent.canrequestaisummary` | número | Pode solicitar resumo IA |
| `CallAnsweredByAgent.canseechatssummary` | número | Pode ver resumo de chats |
| `CallAnsweredByAgent.canchangeexten` | número | Pode trocar ramal |
| `CallAnsweredByAgent.canreopenchat` | número | Pode reabrir chat próprio |
| `CallAnsweredByAgent.canreopenotherschat` | número | Pode reabrir chat de outros |
| `CallAnsweredByAgent.canuseinternalchat` | número | Pode usar chat interno |
| `CallAnsweredByAgent.canopennewchat` | número | Pode abrir novo chat |
| `CallAnsweredByAgent.candownloadchat` | número | Pode baixar histórico de chat |
| `CallAnsweredByAgent.canexportchat` | número | Pode exportar chat |
| `CallAnsweredByAgent.canaccesschatgroups` | número | Pode acessar grupos de chat |
| `CallAnsweredByAgent.canreadhistorymessages` | número | Pode ler mensagens históricas |
| `CallAnsweredByAgent.limitpulledchats` | número | Limitar chats puxados |
| `CallAnsweredByAgent.ignorelimitsforblockedchats` | número | Ignorar limites para chats bloqueados |
| `CallAnsweredByAgent.keeponline` | número | Manter online |
| `CallAnsweredByAgent.cancreatetasksforeveryone` | número | Pode criar tarefas para qualquer um |
| `CallAnsweredByAgent.canchangepreferredagents` | número | Pode alterar agentes preferenciais |
| `CallAnsweredByAgent.forcesurvey` | número | Forçar pesquisa |
| `CallAnsweredByAgent.caneditgallery` | número | Pode editar galeria |
| `CallAnsweredByAgent.caneditfaq` | número | Pode editar FAQ |
| `CallAnsweredByAgent.caneditnews` | número | Pode editar notícias |
| `CallAnsweredByAgent.caneditcatalog` | número | Pode editar catálogo |
| `CallAnsweredByAgent.caneditextensions` | número | Pode editar extensões |
| `CallAnsweredByAgent.showscoreondashboard` | número | Mostrar score no dashboard |
| `CallAnsweredByAgent.locklogout` | número | Bloquear logout |
| `CallAnsweredByAgent.pullincludesonwaitinglist` | número | Puxar incluindo lista de espera |
| `CallAnsweredByAgent.canchoosechattopull` | número | Pode escolher chat para puxar |
| `CallAnsweredByAgent.canusecopilot` | número | Pode usar copiloto IA |
| `CallAnsweredByAgent.allowcopilotscheduler` | número | Permitir agendamento de copiloto |
| `CallAnsweredByAgent.enablesupfunctions` | número | Funções de supervisor habilitadas |
| `CallAnsweredByAgent.passworddate` | data/hora | Data da última alteração de senha |
| `CallAnsweredByAgent.createdAt` | data/hora | Data de criação |
| `CallAnsweredByAgent.updatedAt` | data/hora | Data de atualização |
| `CallAnsweredByAgent.wanumber` | texto | Número WhatsApp |
| `CallAnsweredByAgent.waid` | texto | WhatsApp ID |
| `CallAnsweredByAgent.fk_visualgroup` | número | ID do grupo visual |
| `CallAnsweredByAgent.preferredqueue` | número | ID da fila preferencial |
| `CallAnsweredByAgent.chatsrespondedtoday` | número | Chats respondidos hoje |
| `CallAnsweredByAgent.aisummarycounts` | número | Contagem de resumos IA |
| `CallAnsweredByAgent.aisuggestionscount` | número | Contagem de sugestões IA |
| `CallAnsweredByAgent.copilotqueue` | número | Fila do copiloto |
| `CallAnsweredByAgent.lastcounterreset` | número | Último reset dos contadores (timestamp) |

### Callhistory

**Historico de Chamadas** — 10 medidas e 15 dimensões.

Historico de chamadas telefonicas realizadas e recebidas. Contem dados de ligacoes incluindo duracao, status de atendimento, transcricoes e analises de IA.

| Medida | Agregação | O que representa |
|---|---|---|
| `Callhistory.count` | contagem de registros | Total de chamadas |
| `Callhistory.countAnswered` | contagem de registros | Total de chamadas atendidas |
| `Callhistory.countNotAnswered` | contagem de registros | Total de chamadas não atendidas |
| `Callhistory.avgDuration` | média | Duração média da chamada (segundos) |
| `Callhistory.avgAnswerTime` | média | Tempo médio de atendimento (segundos) |
| `Callhistory.totalDuration` | soma | Duração total de chamadas (segundos) |
| `Callhistory.countWithAiTranscription` | contagem de registros | Chamadas com transcrição IA |
| `Callhistory.countWithAiSummary` | contagem de registros | Chamadas com resumo IA |
| `Callhistory.avgAiScore` | média | Score médio da IA |
| `Callhistory.countNegativeMood` | contagem de registros | Chamadas com humor negativo detectado |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Callhistory.id` oculta no editor | número | — |
| `Callhistory.linkedid` | texto | ID vinculado da chamada |
| `Callhistory.protocol` | texto | Protocolo da chamada |
| `Callhistory.answered` | número | Chamada atendida (0-Não, 1-Sim) |
| `Callhistory.aiscore` | número | Score da IA |
| `Callhistory.aidetectedmood` | número | Humor detectado pela IA (0-Normal, 1-Insatisfeito, 2-Muito insatisfeito) |
| `Callhistory.begintime` | data/hora | Data/hora de início da chamada |
| `Callhistory.endtime` | data/hora | Data/hora de término da chamada |
| `Callhistory.answertime` | data/hora | Data/hora de atendimento da chamada |
| `Callhistory.srcFkContact` | número | ID do contato de origem |
| `Callhistory.dstFkContact` | número | ID do contato de destino |
| `Callhistory.srcFkCompany` | número | ID da empresa de origem |
| `Callhistory.dstFkCompany` | número | ID da empresa de destino |
| `Callhistory.createdAt` | data/hora | Data de criação do registro |
| `Callhistory.updatedAt` | data/hora | Data de atualização do registro |

### Callopportunities

**Chamadas por Oportunidade** — 3 medidas e 3 dimensões.

Relacionamento entre chamadas telefonicas e oportunidades do CRM. Permite vincular e analisar chamadas associadas a cada oportunidade de venda.

| Medida | Agregação | O que representa |
|---|---|---|
| `Callopportunities.count` | contagem de registros | Total de relacionamentos chamada-oportunidade |
| `Callopportunities.distinctCalls` | contagem de valores distintos | Total de chamadas distintas vinculadas |
| `Callopportunities.distinctOpportunities` | contagem de valores distintos | Total de oportunidades distintas vinculadas |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Callopportunities.id` oculta no editor | número | — |
| `Callopportunities.fkCall` | número | ID da chamada |
| `Callopportunities.fkOpportunity` | número | ID da oportunidade |

### Callqueues

**Chamadas por Fila** — 15 medidas e 10 dimensões.

Registro da passagem de chamadas pelas filas de atendimento. Contem metricas de tempo de espera, taxa de abandono e nivel de servico por fila.

| Medida | Agregação | O que representa |
|---|---|---|
| `Callqueues.count` | contagem de registros | Total de chamadas nas filas |
| `Callqueues.countAnswered` | contagem de registros | Total de chamadas atendidas nas filas |
| `Callqueues.countAbandoned` | contagem de registros | Total de chamadas abandonadas |
| `Callqueues.countNotAnswered` | contagem de registros | Total de chamadas não atendidas (exceto abandonadas) |
| `Callqueues.avgHoldTime` | média | Tempo médio de espera (segundos) |
| `Callqueues.avgHoldTimeAnswered` | média | Tempo médio de espera para chamadas atendidas (segundos) |
| `Callqueues.avgHoldTimeAbandoned` | média | Tempo médio de espera antes de abandonar (segundos) |
| `Callqueues.totalHoldTime` | soma | Tempo total de espera (segundos) |
| `Callqueues.avgDuration` | média | Duração média na fila (segundos) |
| `Callqueues.totalDuration` | soma | Duração total na fila (segundos) |
| `Callqueues.avgAbandonPosition` | média | Posição média de abandono na fila |
| `Callqueues.abandonmentRate` | valor calculado | Taxa de abandono (%) |
| `Callqueues.answerRate` | valor calculado | Taxa de atendimento (%) |
| `Callqueues.serviceLevel30s` | valor calculado | Nível de serviço 30s (%) |
| `Callqueues.serviceLevel60s` | valor calculado | Nível de serviço 60s (%) |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Callqueues.id` oculta no editor | número | — |
| `Callqueues.fkCall` | número | ID da chamada |
| `Callqueues.fkQueue` | número | ID da fila |
| `Callqueues.answered` | número | Chamada atendida (0-Não, 1-Sim) |
| `Callqueues.answeredby` | número | ID do usuário que atendeu |
| `Callqueues.abandoned` | número | Chamada abandonada (0-Não, 1-Sim) |
| `Callqueues.abandonposition` | número | Posição na fila quando abandonada |
| `Callqueues.holdtime` | número | Tempo de espera (segundos) |
| `Callqueues.begintime` | data/hora | Data/hora de entrada na fila |
| `Callqueues.endtime` | data/hora | Data/hora de saída da fila |

### Callusers

**Chamadas por Agente** — 11 medidas e 15 dimensões.

Registro de interacoes de agentes com chamadas telefonicas. Permite analisar a participacao e performance de cada agente em chamadas.

| Medida | Agregação | O que representa |
|---|---|---|
| `Callusers.count` | contagem de registros | Total de interações usuário-chamada |
| `Callusers.countAnswered` | contagem de registros | Total de chamadas atendidas pelos usuários |
| `Callusers.countNotAnswered` | contagem de registros | Total de chamadas não atendidas pelos usuários |
| `Callusers.countFailed` | contagem de registros | Total de chamadas com falha |
| `Callusers.countInbound` | contagem de registros | Total de chamadas recebidas |
| `Callusers.countOutbound` | contagem de registros | Total de chamadas realizadas |
| `Callusers.countTransfers` | contagem de registros | Total de transferências (blind + attended) |
| `Callusers.avgDuration` | média | Duração média da interação (segundos) |
| `Callusers.avgAnswerTime` | média | Tempo médio até atendimento (segundos) |
| `Callusers.avgRingTime` | média | Tempo médio de toque (segundos) |
| `Callusers.totalDuration` | soma | Duração total das interações (segundos) |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Callusers.id` oculta no editor | número | — |
| `Callusers.fkCall` | número | ID da chamada |
| `Callusers.fkUser` | número | ID do usuário |
| `Callusers.fkQueue` | número | ID da fila |
| `Callusers.channel` | texto | Canal da chamada no Asterisk |
| `Callusers.answered` | número | Chamada atendida (0-Não, 1-Sim) |
| `Callusers.direction` | número | Direção da chamada (0-Inbound, 1-Outbound, 2-Blind Transfer, 3-Attended Transfer, 4-Spy, 5-Whisper) |
| `Callusers.failed` | número | Chamada com falha (0-Não, 1-Sim) |
| `Callusers.failurereason` | texto | Razão da falha |
| `Callusers.hangupreason` | número | Código da razão de desligamento |
| `Callusers.ringtime` | número | Tempo de toque (segundos) |
| `Callusers.connectedto` | texto | Conectado a |
| `Callusers.begintime` | data/hora | Data/hora de início da interação |
| `Callusers.endtime` | data/hora | Data/hora de término da interação |
| `Callusers.answertime` | data/hora | Data/hora de atendimento |

### Campaigns

**Campanhas de Mensagens** — 12 medidas e 18 dimensões.

Campanhas de disparo de mensagens em massa. Contem informacoes sobre campanhas de marketing e comunicacoes, incluindo metricas de envio, entrega e resposta.

| Medida | Agregação | O que representa |
|---|---|---|
| `Campaigns.count` | contagem de registros | Total de campanhas |
| `Campaigns.countNotSent` | contagem de registros | Campanhas não enviadas |
| `Campaigns.countTestSent` | contagem de registros | Campanhas com teste enviado |
| `Campaigns.countSent` | contagem de registros | Campanhas enviadas |
| `Campaigns.countScheduled` | contagem de registros | Campanhas agendadas |
| `Campaigns.countMarketing` | contagem de registros | Campanhas de marketing |
| `Campaigns.countUtilities` | contagem de registros | Campanhas utilitárias |
| `Campaigns.totalMessages` | soma | Total de mensagens |
| `Campaigns.avgMessages` | média | Média de mensagens por campanha |
| `Campaigns.totalTestSize` | soma | Total de testes enviados |
| `Campaigns.avgTestSize` | média | Média de tamanho de teste |
| `Campaigns.avgReplyTime` | média | Tempo médio de resposta configurado |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Campaigns.id` oculta no editor | número | — |
| `Campaigns.name` | texto | Nome da campanha |
| `Campaigns.description` | texto | Descrição |
| `Campaigns.type` | número | Tipo (0-Não especificado, 1-Marketing, 2-Utilidades) |
| `Campaigns.status` | número | Status (0-Não enviada, 1-Teste enviado, 2-Enviado, 3-Agendado) |
| `Campaigns.messages` | número | Total de mensagens |
| `Campaigns.testsize` | número | Tamanho do teste |
| `Campaigns.replytime` | número | Tempo de resposta |
| `Campaigns.actionwhenopen` | número | Ação quando aberto (0-Enviar mesmo assim, 1-Marcar como falha, 2-Manter na fila) |
| `Campaigns.notbefore` | data/hora | Data/hora de agendamento |
| `Campaigns.createdAt` | data/hora | Data de criação |
| `Campaigns.updatedAt` | data/hora | Data de atualização |
| `Campaigns.createdby` | número | ID do usuário criador |
| `Campaigns.queueid` | número | ID da fila |
| `Campaigns.templateid` | número | ID do template |
| `Campaigns.fk_visualgroup` | número | ID do grupo visual |
| `Campaigns.destivr` | número | ID do IVR de destino |
| `Campaigns.desttype` | número | Tipo de destino |

### ChatClosedByAgent

**Histórico de Atendimentos -> Agente que Encerrou** — 21 medidas e 71 dimensões.

Usuario/agente responsavel por encerrar o atendimento de chat. Util para analisar quem finalizou cada atendimento.

| Medida | Agregação | O que representa |
|---|---|---|
| `ChatClosedByAgent.count` | contagem de registros | Total de usuários ativos |
| `ChatClosedByAgent.countActive` | contagem de registros | Usuários ativos |
| `ChatClosedByAgent.countInactive` | contagem de registros | Usuários inativos |
| `ChatClosedByAgent.countAdmins` | contagem de registros | Administradores |
| `ChatClosedByAgent.countSupervisors` | contagem de registros | Supervisores, incluindo agentes com permissão |
| `ChatClosedByAgent.countAgents` | contagem de registros | Agentes |
| `ChatClosedByAgent.countLocked` | contagem de registros | Usuários bloqueados |
| `ChatClosedByAgent.avgChatsToday` | média | Média de chats por usuário hoje |
| `ChatClosedByAgent.totalChatsToday` | soma | Total de chats hoje |
| `ChatClosedByAgent.avgCallsToday` | média | Média de chamadas por usuário hoje |
| `ChatClosedByAgent.totalCallsToday` | soma | Total de chamadas hoje |
| `ChatClosedByAgent.avgMaxChats` | média | Média de limite de chats simultâneos |
| `ChatClosedByAgent.countWithWeakPassword` | contagem de registros | Usuários com senha fraca |
| `ChatClosedByAgent.countWith2FA` | contagem de registros | Usuários com autenticação de 2 fatores |
| `ChatClosedByAgent.avgChatTMA` | média | Tempo médio de atendimento de chat (total) em segundos |
| `ChatClosedByAgent.avgChatTMAA` | média | Tempo médio de atendimento de chat (atribuído) em segundos |
| `ChatClosedByAgent.avgChatTMPR` | média | Tempo médio de primeira resposta de chat (total) em segundos |
| `ChatClosedByAgent.avgChatTMPRA` | média | Tempo médio de primeira resposta de chat (atribuído) em segundos |
| `ChatClosedByAgent.avgCallTMA` | média | Tempo médio de atendimento de chamadas em segundos |
| `ChatClosedByAgent.countWithAutoLogin` | contagem de registros | Usuários com auto-login habilitado |
| `ChatClosedByAgent.countWithAllContactsGroups` | contagem de registros | Usuários com acesso a todos os grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `ChatClosedByAgent.id` oculta no editor | número | — |
| `ChatClosedByAgent.username` | texto | Nome de usuário |
| `ChatClosedByAgent.fullname` | texto | Nome completo |
| `ChatClosedByAgent.type` | número | Tipo (0-Admin, 1-Supervisor, 2-Agente) |
| `ChatClosedByAgent.locked` | número | Bloqueado (0-Não, 1-Sim) |
| `ChatClosedByAgent.sipuser` | texto | Usuário SIP |
| `ChatClosedByAgent.maxchats` | número | Máximo de chats simultâneos |
| `ChatClosedByAgent.chatenabled` | número | Chat habilitado |
| `ChatClosedByAgent.tasksenabled` | número | Tarefas habilitadas |
| `ChatClosedByAgent.tasksmonitor` | número | Monitor de tarefas habilitado |
| `ChatClosedByAgent.enablesoftphone` | número | Softphone habilitado |
| `ChatClosedByAgent.enabletwofa` | número | 2FA habilitado |
| `ChatClosedByAgent.autologin` | número | Auto-login habilitado (0-Não, 1-Sim) |
| `ChatClosedByAgent.allcontactsgroups` | número | Acesso a todos os grupos de contatos (0-Não, 1-Sim) |
| `ChatClosedByAgent.contactsgroups` | texto | Array JSON de IDs de grupos de contatos |
| `ChatClosedByAgent.tags` | texto | Array JSON de strings com filtros/tags |
| `ChatClosedByAgent.hasTag` | sim/não | Verifica se o item possui a etiqueta cujo ID foi especificado |
| `ChatClosedByAgent.hasContactGroups` | sim/não | Verifica se o item possui o grupo de contatos cujo ID foi especificado |
| `ChatClosedByAgent.hasAnyContactGroups` | número | Verifica se usuário tem algum grupo de contato |
| `ChatClosedByAgent.hasAnyTags` | número | Verifica se usuário tem alguma tag |
| `ChatClosedByAgent.contactGroupsCount` | número | Quantidade de grupos de contatos do usuário |
| `ChatClosedByAgent.tagsCount` | número | Quantidade de tags do usuário |
| `ChatClosedByAgent.chattma` | número | TMA de chat - tempo total (segundos) |
| `ChatClosedByAgent.chattmaa` | número | TMA de chat - tempo atribuído (segundos) |
| `ChatClosedByAgent.chattmpr` | número | TMPR de chat - tempo total (segundos) |
| `ChatClosedByAgent.chattmpra` | número | TMPR de chat - tempo atribuído (segundos) |
| `ChatClosedByAgent.calltma` | número | TMA de chamadas (segundos) |
| `ChatClosedByAgent.canaccessabandoned` | número | Pode acessar abandonados |
| `ChatClosedByAgent.cancreatecampaigns` | número | Pode criar campanhas |
| `ChatClosedByAgent.candropqueuecall` | número | Pode derrubar chamada da fila |
| `ChatClosedByAgent.canrequestaisummary` | número | Pode solicitar resumo IA |
| `ChatClosedByAgent.canseechatssummary` | número | Pode ver resumo de chats |
| `ChatClosedByAgent.canchangeexten` | número | Pode trocar ramal |
| `ChatClosedByAgent.canreopenchat` | número | Pode reabrir chat próprio |
| `ChatClosedByAgent.canreopenotherschat` | número | Pode reabrir chat de outros |
| `ChatClosedByAgent.canuseinternalchat` | número | Pode usar chat interno |
| `ChatClosedByAgent.canopennewchat` | número | Pode abrir novo chat |
| `ChatClosedByAgent.candownloadchat` | número | Pode baixar histórico de chat |
| `ChatClosedByAgent.canexportchat` | número | Pode exportar chat |
| `ChatClosedByAgent.canaccesschatgroups` | número | Pode acessar grupos de chat |
| `ChatClosedByAgent.canreadhistorymessages` | número | Pode ler mensagens históricas |
| `ChatClosedByAgent.limitpulledchats` | número | Limitar chats puxados |
| `ChatClosedByAgent.ignorelimitsforblockedchats` | número | Ignorar limites para chats bloqueados |
| `ChatClosedByAgent.keeponline` | número | Manter online |
| `ChatClosedByAgent.cancreatetasksforeveryone` | número | Pode criar tarefas para qualquer um |
| `ChatClosedByAgent.canchangepreferredagents` | número | Pode alterar agentes preferenciais |
| `ChatClosedByAgent.forcesurvey` | número | Forçar pesquisa |
| `ChatClosedByAgent.caneditgallery` | número | Pode editar galeria |
| `ChatClosedByAgent.caneditfaq` | número | Pode editar FAQ |
| `ChatClosedByAgent.caneditnews` | número | Pode editar notícias |
| `ChatClosedByAgent.caneditcatalog` | número | Pode editar catálogo |
| `ChatClosedByAgent.caneditextensions` | número | Pode editar extensões |
| `ChatClosedByAgent.showscoreondashboard` | número | Mostrar score no dashboard |
| `ChatClosedByAgent.locklogout` | número | Bloquear logout |
| `ChatClosedByAgent.pullincludesonwaitinglist` | número | Puxar incluindo lista de espera |
| `ChatClosedByAgent.canchoosechattopull` | número | Pode escolher chat para puxar |
| `ChatClosedByAgent.canusecopilot` | número | Pode usar copiloto IA |
| `ChatClosedByAgent.allowcopilotscheduler` | número | Permitir agendamento de copiloto |
| `ChatClosedByAgent.enablesupfunctions` | número | Funções de supervisor habilitadas |
| `ChatClosedByAgent.passworddate` | data/hora | Data da última alteração de senha |
| `ChatClosedByAgent.createdAt` | data/hora | Data de criação |
| `ChatClosedByAgent.updatedAt` | data/hora | Data de atualização |
| `ChatClosedByAgent.wanumber` | texto | Número WhatsApp |
| `ChatClosedByAgent.waid` | texto | WhatsApp ID |
| `ChatClosedByAgent.fk_visualgroup` | número | ID do grupo visual |
| `ChatClosedByAgent.preferredqueue` | número | ID da fila preferencial |
| `ChatClosedByAgent.chatsrespondedtoday` | número | Chats respondidos hoje |
| `ChatClosedByAgent.aisummarycounts` | número | Contagem de resumos IA |
| `ChatClosedByAgent.aisuggestionscount` | número | Contagem de sugestões IA |
| `ChatClosedByAgent.copilotqueue` | número | Fila do copiloto |
| `ChatClosedByAgent.lastcounterreset` | número | Último reset dos contadores (timestamp) |

### ChatFirstRespondent

**Histórico de Atendimentos -> Agente da Primeira Resposta** — 21 medidas e 71 dimensões.

Usuario/agente que enviou a primeira resposta em um atendimento de chat. Permite analisar quem iniciou o atendimento efetivo ao cliente.

| Medida | Agregação | O que representa |
|---|---|---|
| `ChatFirstRespondent.count` | contagem de registros | Total de usuários ativos |
| `ChatFirstRespondent.countActive` | contagem de registros | Usuários ativos |
| `ChatFirstRespondent.countInactive` | contagem de registros | Usuários inativos |
| `ChatFirstRespondent.countAdmins` | contagem de registros | Administradores |
| `ChatFirstRespondent.countSupervisors` | contagem de registros | Supervisores, incluindo agentes com permissão |
| `ChatFirstRespondent.countAgents` | contagem de registros | Agentes |
| `ChatFirstRespondent.countLocked` | contagem de registros | Usuários bloqueados |
| `ChatFirstRespondent.avgChatsToday` | média | Média de chats por usuário hoje |
| `ChatFirstRespondent.totalChatsToday` | soma | Total de chats hoje |
| `ChatFirstRespondent.avgCallsToday` | média | Média de chamadas por usuário hoje |
| `ChatFirstRespondent.totalCallsToday` | soma | Total de chamadas hoje |
| `ChatFirstRespondent.avgMaxChats` | média | Média de limite de chats simultâneos |
| `ChatFirstRespondent.countWithWeakPassword` | contagem de registros | Usuários com senha fraca |
| `ChatFirstRespondent.countWith2FA` | contagem de registros | Usuários com autenticação de 2 fatores |
| `ChatFirstRespondent.avgChatTMA` | média | Tempo médio de atendimento de chat (total) em segundos |
| `ChatFirstRespondent.avgChatTMAA` | média | Tempo médio de atendimento de chat (atribuído) em segundos |
| `ChatFirstRespondent.avgChatTMPR` | média | Tempo médio de primeira resposta de chat (total) em segundos |
| `ChatFirstRespondent.avgChatTMPRA` | média | Tempo médio de primeira resposta de chat (atribuído) em segundos |
| `ChatFirstRespondent.avgCallTMA` | média | Tempo médio de atendimento de chamadas em segundos |
| `ChatFirstRespondent.countWithAutoLogin` | contagem de registros | Usuários com auto-login habilitado |
| `ChatFirstRespondent.countWithAllContactsGroups` | contagem de registros | Usuários com acesso a todos os grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `ChatFirstRespondent.id` oculta no editor | número | — |
| `ChatFirstRespondent.username` | texto | Nome de usuário |
| `ChatFirstRespondent.fullname` | texto | Nome completo |
| `ChatFirstRespondent.type` | número | Tipo (0-Admin, 1-Supervisor, 2-Agente) |
| `ChatFirstRespondent.locked` | número | Bloqueado (0-Não, 1-Sim) |
| `ChatFirstRespondent.sipuser` | texto | Usuário SIP |
| `ChatFirstRespondent.maxchats` | número | Máximo de chats simultâneos |
| `ChatFirstRespondent.chatenabled` | número | Chat habilitado |
| `ChatFirstRespondent.tasksenabled` | número | Tarefas habilitadas |
| `ChatFirstRespondent.tasksmonitor` | número | Monitor de tarefas habilitado |
| `ChatFirstRespondent.enablesoftphone` | número | Softphone habilitado |
| `ChatFirstRespondent.enabletwofa` | número | 2FA habilitado |
| `ChatFirstRespondent.autologin` | número | Auto-login habilitado (0-Não, 1-Sim) |
| `ChatFirstRespondent.allcontactsgroups` | número | Acesso a todos os grupos de contatos (0-Não, 1-Sim) |
| `ChatFirstRespondent.contactsgroups` | texto | Array JSON de IDs de grupos de contatos |
| `ChatFirstRespondent.tags` | texto | Array JSON de strings com filtros/tags |
| `ChatFirstRespondent.hasTag` | sim/não | Verifica se o item possui a etiqueta cujo ID foi especificado |
| `ChatFirstRespondent.hasContactGroups` | sim/não | Verifica se o item possui o grupo de contatos cujo ID foi especificado |
| `ChatFirstRespondent.hasAnyContactGroups` | número | Verifica se usuário tem algum grupo de contato |
| `ChatFirstRespondent.hasAnyTags` | número | Verifica se usuário tem alguma tag |
| `ChatFirstRespondent.contactGroupsCount` | número | Quantidade de grupos de contatos do usuário |
| `ChatFirstRespondent.tagsCount` | número | Quantidade de tags do usuário |
| `ChatFirstRespondent.chattma` | número | TMA de chat - tempo total (segundos) |
| `ChatFirstRespondent.chattmaa` | número | TMA de chat - tempo atribuído (segundos) |
| `ChatFirstRespondent.chattmpr` | número | TMPR de chat - tempo total (segundos) |
| `ChatFirstRespondent.chattmpra` | número | TMPR de chat - tempo atribuído (segundos) |
| `ChatFirstRespondent.calltma` | número | TMA de chamadas (segundos) |
| `ChatFirstRespondent.canaccessabandoned` | número | Pode acessar abandonados |
| `ChatFirstRespondent.cancreatecampaigns` | número | Pode criar campanhas |
| `ChatFirstRespondent.candropqueuecall` | número | Pode derrubar chamada da fila |
| `ChatFirstRespondent.canrequestaisummary` | número | Pode solicitar resumo IA |
| `ChatFirstRespondent.canseechatssummary` | número | Pode ver resumo de chats |
| `ChatFirstRespondent.canchangeexten` | número | Pode trocar ramal |
| `ChatFirstRespondent.canreopenchat` | número | Pode reabrir chat próprio |
| `ChatFirstRespondent.canreopenotherschat` | número | Pode reabrir chat de outros |
| `ChatFirstRespondent.canuseinternalchat` | número | Pode usar chat interno |
| `ChatFirstRespondent.canopennewchat` | número | Pode abrir novo chat |
| `ChatFirstRespondent.candownloadchat` | número | Pode baixar histórico de chat |
| `ChatFirstRespondent.canexportchat` | número | Pode exportar chat |
| `ChatFirstRespondent.canaccesschatgroups` | número | Pode acessar grupos de chat |
| `ChatFirstRespondent.canreadhistorymessages` | número | Pode ler mensagens históricas |
| `ChatFirstRespondent.limitpulledchats` | número | Limitar chats puxados |
| `ChatFirstRespondent.ignorelimitsforblockedchats` | número | Ignorar limites para chats bloqueados |
| `ChatFirstRespondent.keeponline` | número | Manter online |
| `ChatFirstRespondent.cancreatetasksforeveryone` | número | Pode criar tarefas para qualquer um |
| `ChatFirstRespondent.canchangepreferredagents` | número | Pode alterar agentes preferenciais |
| `ChatFirstRespondent.forcesurvey` | número | Forçar pesquisa |
| `ChatFirstRespondent.caneditgallery` | número | Pode editar galeria |
| `ChatFirstRespondent.caneditfaq` | número | Pode editar FAQ |
| `ChatFirstRespondent.caneditnews` | número | Pode editar notícias |
| `ChatFirstRespondent.caneditcatalog` | número | Pode editar catálogo |
| `ChatFirstRespondent.caneditextensions` | número | Pode editar extensões |
| `ChatFirstRespondent.showscoreondashboard` | número | Mostrar score no dashboard |
| `ChatFirstRespondent.locklogout` | número | Bloquear logout |
| `ChatFirstRespondent.pullincludesonwaitinglist` | número | Puxar incluindo lista de espera |
| `ChatFirstRespondent.canchoosechattopull` | número | Pode escolher chat para puxar |
| `ChatFirstRespondent.canusecopilot` | número | Pode usar copiloto IA |
| `ChatFirstRespondent.allowcopilotscheduler` | número | Permitir agendamento de copiloto |
| `ChatFirstRespondent.enablesupfunctions` | número | Funções de supervisor habilitadas |
| `ChatFirstRespondent.passworddate` | data/hora | Data da última alteração de senha |
| `ChatFirstRespondent.createdAt` | data/hora | Data de criação |
| `ChatFirstRespondent.updatedAt` | data/hora | Data de atualização |
| `ChatFirstRespondent.wanumber` | texto | Número WhatsApp |
| `ChatFirstRespondent.waid` | texto | WhatsApp ID |
| `ChatFirstRespondent.fk_visualgroup` | número | ID do grupo visual |
| `ChatFirstRespondent.preferredqueue` | número | ID da fila preferencial |
| `ChatFirstRespondent.chatsrespondedtoday` | número | Chats respondidos hoje |
| `ChatFirstRespondent.aisummarycounts` | número | Contagem de resumos IA |
| `ChatFirstRespondent.aisuggestionscount` | número | Contagem de sugestões IA |
| `ChatFirstRespondent.copilotqueue` | número | Fila do copiloto |
| `ChatFirstRespondent.lastcounterreset` | número | Último reset dos contadores (timestamp) |

### Chathistory

**Historico de Atendimentos** — 15 medidas e 66 dimensões.

Historico de atendimentos via chat multicanal (WhatsApp, Facebook, Telegram, Instagram, Email, WebChat). Contem metricas de tempo de resposta, duracao, analises de IA e dados do cliente.

| Medida | Agregação | O que representa |
|---|---|---|
| `Chathistory.count` | contagem de registros | Total de atendimentos |
| `Chathistory.countOpen` | contagem de registros | Total de atendimentos em aberto |
| `Chathistory.countClosed` | contagem de registros | Total de atendimentos encerrados |
| `Chathistory.avgFirstResponseTime` | média | Tempo médio de primeira resposta (segundos) |
| `Chathistory.totalTurns` | soma | Total de trocas de turno respondidas (cliente falou, agente respondeu) |
| `Chathistory.totalTurnResponseTime` | soma | Soma dos tempos de resposta das trocas de turno (segundos) |
| `Chathistory.avgTurnResponseTime` | valor calculado | TMR - tempo medio de resposta por troca de turno (segundos) |
| `Chathistory.totalTurnsAi` | soma | Total de trocas de turno do TMR-IA (cliente falou; agente respondeu ou a IA enviou mensagem de continuidade em nome dele) |
| `Chathistory.totalTurnResponseTimeAi` | soma | Soma dos tempos de resposta das trocas de turno do TMR-IA (segundos) |
| `Chathistory.avgTurnResponseTimeAi` | valor calculado | TMR-IA - tempo medio de resposta por troca de turno, contando as mensagens de continuidade da IA em nome do atendente (segundos) |
| `Chathistory.avgDuration` | média | Duração média do atendimento (segundos) |
| `Chathistory.countWithAiSummary` | contagem de registros | Atendimentos com resumo IA |
| `Chathistory.avgAiScore` | média | Score médio da IA |
| `Chathistory.countNegativeMood` | contagem de registros | Atendimentos com humor negativo detectado |
| `Chathistory.countReopened` | contagem de registros | Atendimentos reabertos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Chathistory.id` oculta no editor | número | — |
| `Chathistory.last_fk_user` | número | ID do último usuário/atendente |
| `Chathistory.firstresponse_fk_user` | número | ID do usuário/atendente que deu a primeira resposta |
| `Chathistory.tmrcount` | número | Trocas de turno respondidas neste atendimento |
| `Chathistory.tmrsum` | número | Soma dos tempos de resposta das trocas de turno deste atendimento (segundos) |
| `Chathistory.tmr` | número | TMR do atendimento - tempo medio de resposta por troca de turno (segundos) |
| `Chathistory.tmraicount` | número | Trocas de turno do TMR-IA neste atendimento (resposta do agente ou mensagem de continuidade da IA) |
| `Chathistory.tmraisum` | número | Soma dos tempos de resposta das trocas de turno do TMR-IA deste atendimento (segundos) |
| `Chathistory.tmrai` | número | TMR-IA do atendimento - TMR contando tambem as mensagens de continuidade da IA em nome do atendente (segundos) |
| `Chathistory.close_fk_user` | número | ID do usuário/atendente que encerrou o atendimento |
| `Chathistory.initiatedby` | número | ID do usuário que iniciou o atendimento |
| `Chathistory.fk_opportunity` | número | ID da oportunidade (quando presente no registro) |
| `Chathistory.fk_queue` | texto | ID da fila |
| `Chathistory.fk_contact` | número | ID do contato |
| `Chathistory.fk_company` | número | ID da empresa |
| `Chathistory.clientname` | texto | Nome do cliente |
| `Chathistory.clientnumber` | texto | Número do cliente |
| `Chathistory.clientmail` | texto | Email do cliente |
| `Chathistory.lid` | texto | Local ID do cliente |
| `Chathistory.clientid` | texto | ID do cliente |
| `Chathistory.clientusername` | texto | Username do cliente |
| `Chathistory.clientdata` | texto | Dados do cliente |
| `Chathistory.origin` | número | Canal de origem = tipo da fila ao abrir o atendimento (1-WhatsApp, 2-Facebook, 3-Telegram, 4-Instagram, 27-Telegram (conta + bot), 28-TikTok Business Messaging, 29-OLX, 30-Mercado Livre, 31-TikTok Shop, etc.; atendimentos de OLX e Mercado Livre anteriores à mudança de tipo ficaram com 6 e 7) |
| `Chathistory.status` | número | Status (0-Fechado, 1-Aberto) |
| `Chathistory.protocol` | texto | Número do protocolo |
| `Chathistory.endreason` | texto | Motivo de encerramento |
| `Chathistory.aiscore` | número | Score da IA |
| `Chathistory.aidetectedmood` | número | Humor detectado pela IA (0-Normal, 1-Insatisfeito, 2-Muito insatisfeito) |
| `Chathistory.aidetectedlanguage` | texto | Idioma detectado pela IA |
| `Chathistory.lastrcvdmsgtime` | número | Timestamp da última mensagem recebida |
| `Chathistory.lastsntmsgtime` | número | Timestamp da última mensagem enviada |
| `Chathistory.desigbegintime` | número | Timestamp de início designado |
| `Chathistory.renovationtime` | número | Timestamp de renovação |
| `Chathistory.begintime` | data/hora | Data/hora de início do atendimento |
| `Chathistory.endtime` | data/hora | Data/hora de encerramento |
| `Chathistory.firstresponsetime` | data/hora | Data/hora da primeira resposta |
| `Chathistory.reopenat` | data/hora | Data/hora de reabertura |
| `Chathistory.createdAt` | data/hora | Data de criação do registro |
| `Chathistory.updatedAt` | data/hora | Data de atualização do registro |
| `Chathistory.sessionlocked` | número | Sessão travada (0-Não, 1-Sim) |
| `Chathistory.blockmanualend` | número | Bloquear encerramento manual (0-Não, 1-Sim) |
| `Chathistory.distributionfilter` | texto | Filtro de distribuição |
| `Chathistory.reopened` | número | Quantidade de vezes reaberto |
| `Chathistory.reopenautomation` | número | Reabertura automática |
| `Chathistory.reopenid` | número | ID do atendimento aberto pelo mecanismo de reabertura |
| `Chathistory.reopentemplate` | número | Template de reabertura |
| `Chathistory.lockuserid` | número | ID do usuário que bloqueou |
| `Chathistory.locktime` | número | Timestamp de bloqueio |
| `Chathistory.lockduration` | número | Duração do bloqueio (segundos) |
| `Chathistory.markerid` | texto | ID da etiqueta aplicada ao atendimento |
| `Chathistory.priority` | número | Prioridade do atendimento |
| `Chathistory.pageid` | texto | ID da página (Facebook/Instagram) |
| `Chathistory.pagename` | texto | Nome da página (origem Facebook/Instagram) |
| `Chathistory.dontsendendmsg` | número | Não enviar mensagem de encerramento |
| `Chathistory.entrypointapp` | texto | Aplicação de entrada |
| `Chathistory.entrypointsource` | texto | Fonte de entrada |
| `Chathistory.extradata` | texto | Dados extras (JSON) |
| `Chathistory.adctwaclid` | texto | Click ID do anúncio (Click to WhatsApp) |
| `Chathistory.adurl` | texto | URL do anúncio |
| `Chathistory.adid` | texto | ID do anúncio |
| `Chathistory.adtitle` | texto | Título do anúncio |
| `Chathistory.adbody` | texto | Corpo do anúncio |
| `Chathistory.admediatype` | texto | Tipo de mídia do anúncio |
| `Chathistory.adimageurl` | texto | URL da imagem do anúncio |
| `Chathistory.advideourl` | texto | URL do vídeo do anúncio |
| `Chathistory.fk_campaign` | número | ID da campanha de disparo que originou o atendimento (quando aplicável) |

### ChatInitiator

**Histórico de Atendimentos -> Iniciador** — 21 medidas e 71 dimensões.

Usuario que iniciou o atendimento de chat (quando iniciado internamente). Pode ser um agente que abriu um chat ativo com o cliente.

| Medida | Agregação | O que representa |
|---|---|---|
| `ChatInitiator.count` | contagem de registros | Total de usuários ativos |
| `ChatInitiator.countActive` | contagem de registros | Usuários ativos |
| `ChatInitiator.countInactive` | contagem de registros | Usuários inativos |
| `ChatInitiator.countAdmins` | contagem de registros | Administradores |
| `ChatInitiator.countSupervisors` | contagem de registros | Supervisores, incluindo agentes com permissão |
| `ChatInitiator.countAgents` | contagem de registros | Agentes |
| `ChatInitiator.countLocked` | contagem de registros | Usuários bloqueados |
| `ChatInitiator.avgChatsToday` | média | Média de chats por usuário hoje |
| `ChatInitiator.totalChatsToday` | soma | Total de chats hoje |
| `ChatInitiator.avgCallsToday` | média | Média de chamadas por usuário hoje |
| `ChatInitiator.totalCallsToday` | soma | Total de chamadas hoje |
| `ChatInitiator.avgMaxChats` | média | Média de limite de chats simultâneos |
| `ChatInitiator.countWithWeakPassword` | contagem de registros | Usuários com senha fraca |
| `ChatInitiator.countWith2FA` | contagem de registros | Usuários com autenticação de 2 fatores |
| `ChatInitiator.avgChatTMA` | média | Tempo médio de atendimento de chat (total) em segundos |
| `ChatInitiator.avgChatTMAA` | média | Tempo médio de atendimento de chat (atribuído) em segundos |
| `ChatInitiator.avgChatTMPR` | média | Tempo médio de primeira resposta de chat (total) em segundos |
| `ChatInitiator.avgChatTMPRA` | média | Tempo médio de primeira resposta de chat (atribuído) em segundos |
| `ChatInitiator.avgCallTMA` | média | Tempo médio de atendimento de chamadas em segundos |
| `ChatInitiator.countWithAutoLogin` | contagem de registros | Usuários com auto-login habilitado |
| `ChatInitiator.countWithAllContactsGroups` | contagem de registros | Usuários com acesso a todos os grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `ChatInitiator.id` oculta no editor | número | — |
| `ChatInitiator.username` | texto | Nome de usuário |
| `ChatInitiator.fullname` | texto | Nome completo |
| `ChatInitiator.type` | número | Tipo (0-Admin, 1-Supervisor, 2-Agente) |
| `ChatInitiator.locked` | número | Bloqueado (0-Não, 1-Sim) |
| `ChatInitiator.sipuser` | texto | Usuário SIP |
| `ChatInitiator.maxchats` | número | Máximo de chats simultâneos |
| `ChatInitiator.chatenabled` | número | Chat habilitado |
| `ChatInitiator.tasksenabled` | número | Tarefas habilitadas |
| `ChatInitiator.tasksmonitor` | número | Monitor de tarefas habilitado |
| `ChatInitiator.enablesoftphone` | número | Softphone habilitado |
| `ChatInitiator.enabletwofa` | número | 2FA habilitado |
| `ChatInitiator.autologin` | número | Auto-login habilitado (0-Não, 1-Sim) |
| `ChatInitiator.allcontactsgroups` | número | Acesso a todos os grupos de contatos (0-Não, 1-Sim) |
| `ChatInitiator.contactsgroups` | texto | Array JSON de IDs de grupos de contatos |
| `ChatInitiator.tags` | texto | Array JSON de strings com filtros/tags |
| `ChatInitiator.hasTag` | sim/não | Verifica se o item possui a etiqueta cujo ID foi especificado |
| `ChatInitiator.hasContactGroups` | sim/não | Verifica se o item possui o grupo de contatos cujo ID foi especificado |
| `ChatInitiator.hasAnyContactGroups` | número | Verifica se usuário tem algum grupo de contato |
| `ChatInitiator.hasAnyTags` | número | Verifica se usuário tem alguma tag |
| `ChatInitiator.contactGroupsCount` | número | Quantidade de grupos de contatos do usuário |
| `ChatInitiator.tagsCount` | número | Quantidade de tags do usuário |
| `ChatInitiator.chattma` | número | TMA de chat - tempo total (segundos) |
| `ChatInitiator.chattmaa` | número | TMA de chat - tempo atribuído (segundos) |
| `ChatInitiator.chattmpr` | número | TMPR de chat - tempo total (segundos) |
| `ChatInitiator.chattmpra` | número | TMPR de chat - tempo atribuído (segundos) |
| `ChatInitiator.calltma` | número | TMA de chamadas (segundos) |
| `ChatInitiator.canaccessabandoned` | número | Pode acessar abandonados |
| `ChatInitiator.cancreatecampaigns` | número | Pode criar campanhas |
| `ChatInitiator.candropqueuecall` | número | Pode derrubar chamada da fila |
| `ChatInitiator.canrequestaisummary` | número | Pode solicitar resumo IA |
| `ChatInitiator.canseechatssummary` | número | Pode ver resumo de chats |
| `ChatInitiator.canchangeexten` | número | Pode trocar ramal |
| `ChatInitiator.canreopenchat` | número | Pode reabrir chat próprio |
| `ChatInitiator.canreopenotherschat` | número | Pode reabrir chat de outros |
| `ChatInitiator.canuseinternalchat` | número | Pode usar chat interno |
| `ChatInitiator.canopennewchat` | número | Pode abrir novo chat |
| `ChatInitiator.candownloadchat` | número | Pode baixar histórico de chat |
| `ChatInitiator.canexportchat` | número | Pode exportar chat |
| `ChatInitiator.canaccesschatgroups` | número | Pode acessar grupos de chat |
| `ChatInitiator.canreadhistorymessages` | número | Pode ler mensagens históricas |
| `ChatInitiator.limitpulledchats` | número | Limitar chats puxados |
| `ChatInitiator.ignorelimitsforblockedchats` | número | Ignorar limites para chats bloqueados |
| `ChatInitiator.keeponline` | número | Manter online |
| `ChatInitiator.cancreatetasksforeveryone` | número | Pode criar tarefas para qualquer um |
| `ChatInitiator.canchangepreferredagents` | número | Pode alterar agentes preferenciais |
| `ChatInitiator.forcesurvey` | número | Forçar pesquisa |
| `ChatInitiator.caneditgallery` | número | Pode editar galeria |
| `ChatInitiator.caneditfaq` | número | Pode editar FAQ |
| `ChatInitiator.caneditnews` | número | Pode editar notícias |
| `ChatInitiator.caneditcatalog` | número | Pode editar catálogo |
| `ChatInitiator.caneditextensions` | número | Pode editar extensões |
| `ChatInitiator.showscoreondashboard` | número | Mostrar score no dashboard |
| `ChatInitiator.locklogout` | número | Bloquear logout |
| `ChatInitiator.pullincludesonwaitinglist` | número | Puxar incluindo lista de espera |
| `ChatInitiator.canchoosechattopull` | número | Pode escolher chat para puxar |
| `ChatInitiator.canusecopilot` | número | Pode usar copiloto IA |
| `ChatInitiator.allowcopilotscheduler` | número | Permitir agendamento de copiloto |
| `ChatInitiator.enablesupfunctions` | número | Funções de supervisor habilitadas |
| `ChatInitiator.passworddate` | data/hora | Data da última alteração de senha |
| `ChatInitiator.createdAt` | data/hora | Data de criação |
| `ChatInitiator.updatedAt` | data/hora | Data de atualização |
| `ChatInitiator.wanumber` | texto | Número WhatsApp |
| `ChatInitiator.waid` | texto | WhatsApp ID |
| `ChatInitiator.fk_visualgroup` | número | ID do grupo visual |
| `ChatInitiator.preferredqueue` | número | ID da fila preferencial |
| `ChatInitiator.chatsrespondedtoday` | número | Chats respondidos hoje |
| `ChatInitiator.aisummarycounts` | número | Contagem de resumos IA |
| `ChatInitiator.aisuggestionscount` | número | Contagem de sugestões IA |
| `ChatInitiator.copilotqueue` | número | Fila do copiloto |
| `ChatInitiator.lastcounterreset` | número | Último reset dos contadores (timestamp) |

### Chatsopportunities

**Atendimentos por Oportunidade** — 3 medidas e 3 dimensões.

Relacionamento entre atendimentos de chat e oportunidades do CRM. Permite vincular e analisar atendimentos associados a cada oportunidade de venda.

| Medida | Agregação | O que representa |
|---|---|---|
| `Chatsopportunities.count` | contagem de registros | Total de relacionamentos chat-oportunidade |
| `Chatsopportunities.distinctChats` | contagem de valores distintos | Total de atendimentos distintos |
| `Chatsopportunities.distinctOpportunities` | contagem de valores distintos | Total de oportunidades distintas |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Chatsopportunities.id` oculta no editor | número | — |
| `Chatsopportunities.fk_chat` | número | ID do atendimento |
| `Chatsopportunities.fk_opportunity` | número | ID da oportunidade |

### Chattags

**Etiquetas de Atendimento** — 5 medidas e 9 dimensões.

Etiquetas (marcadores) para categorizar atendimentos de chat. Permite organizar e filtrar atendimentos por tipo, status ou qualquer outra classificacao definida.

| Medida | Agregação | O que representa |
|---|---|---|
| `Chattags.count` | contagem de registros | Total de etiquetas de atendimento |
| `Chattags.countLocked` | contagem de registros | Etiquetas bloqueadas |
| `Chattags.countHiddenFromAgents` | contagem de registros | Etiquetas ocultas de agentes |
| `Chattags.countWithAutomation` | contagem de registros | Etiquetas com automacao vinculada |
| `Chattags.countWithAlertOnPanel` | contagem de registros | Etiquetas com alerta no painel |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Chattags.id` oculta no editor | número | — |
| `Chattags.marker` | texto | Codigo do marcador (2 caracteres) |
| `Chattags.name` | texto | Nome da etiqueta |
| `Chattags.description` | texto | Descricao da etiqueta |
| `Chattags.priority` | número | Prioridade de exibicao |
| `Chattags.locktag` | número | Etiqueta bloqueada (0-Nao, 1-Sim) |
| `Chattags.hidefromagents` | número | Ocultar de agentes (0-Nao, 1-Sim) |
| `Chattags.alertonpanel` | número | Tipo de alerta no painel (0-Nao, 1-Sucesso, 2-Info, 3-Baixo, 4-Medio, 5-Alto) |
| `Chattags.alertonpanelName` | texto | Nome do tipo de alerta no painel |

### Companys

**Empresas** — 9 medidas e 22 dimensões.

Cadastro de empresas e organizacoes (B2B). Contem dados de clientes pessoa juridica incluindo informacoes de contato, endereco e dados comerciais.

| Medida | Agregação | O que representa |
|---|---|---|
| `Companys.count` | contagem de registros | Total de empresas |
| `Companys.countWithEmail` | contagem de registros | Empresas com email |
| `Companys.countWithPhone` | contagem de registros | Empresas com telefone |
| `Companys.countWithWebsite` | contagem de registros | Empresas com website |
| `Companys.totalEmployees` | soma | Total de funcionários |
| `Companys.avgEmployees` | média | Média de funcionários |
| `Companys.totalRevenue` | soma | Receita anual total |
| `Companys.avgRevenue` | média | Receita anual média |
| `Companys.avgYearStarted` | média | Ano médio de fundação |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Companys.id` oculta no editor | número | — |
| `Companys.name` | texto | Nome da empresa |
| `Companys.document` | texto | Documento (CNPJ) |
| `Companys.phone` | texto | Telefone |
| `Companys.email` | texto | Email |
| `Companys.website` | texto | Website |
| `Companys.address` | texto | Endereço |
| `Companys.city` | texto | Cidade |
| `Companys.state` | texto | Estado |
| `Companys.country` | texto | País |
| `Companys.zipcode` | texto | CEP |
| `Companys.industry` | texto | Indústria/Setor |
| `Companys.employees` | número | Número de funcionários |
| `Companys.annualrevenue` | número | Receita anual |
| `Companys.yearstarted` | número | Ano de fundação |
| `Companys.ceo` | texto | CEO |
| `Companys.instagram` | texto | Instagram |
| `Companys.facebook` | texto | Facebook |
| `Companys.linkedin` | texto | LinkedIn |
| `Companys.createdAt` | data/hora | Data de criação |
| `Companys.updatedAt` | data/hora | Data de atualização |
| `Companys.neighborhood` | texto | Bairro |

### ContactPreferredAgent

**Contatos -> Agente Preferencial** — 21 medidas e 71 dimensões.

Agente definido como preferencial para atender este contato. Quando configurado, o sistema prioriza direcionar atendimentos deste contato para este agente.

| Medida | Agregação | O que representa |
|---|---|---|
| `ContactPreferredAgent.count` | contagem de registros | Total de usuários ativos |
| `ContactPreferredAgent.countActive` | contagem de registros | Usuários ativos |
| `ContactPreferredAgent.countInactive` | contagem de registros | Usuários inativos |
| `ContactPreferredAgent.countAdmins` | contagem de registros | Administradores |
| `ContactPreferredAgent.countSupervisors` | contagem de registros | Supervisores, incluindo agentes com permissão |
| `ContactPreferredAgent.countAgents` | contagem de registros | Agentes |
| `ContactPreferredAgent.countLocked` | contagem de registros | Usuários bloqueados |
| `ContactPreferredAgent.avgChatsToday` | média | Média de chats por usuário hoje |
| `ContactPreferredAgent.totalChatsToday` | soma | Total de chats hoje |
| `ContactPreferredAgent.avgCallsToday` | média | Média de chamadas por usuário hoje |
| `ContactPreferredAgent.totalCallsToday` | soma | Total de chamadas hoje |
| `ContactPreferredAgent.avgMaxChats` | média | Média de limite de chats simultâneos |
| `ContactPreferredAgent.countWithWeakPassword` | contagem de registros | Usuários com senha fraca |
| `ContactPreferredAgent.countWith2FA` | contagem de registros | Usuários com autenticação de 2 fatores |
| `ContactPreferredAgent.avgChatTMA` | média | Tempo médio de atendimento de chat (total) em segundos |
| `ContactPreferredAgent.avgChatTMAA` | média | Tempo médio de atendimento de chat (atribuído) em segundos |
| `ContactPreferredAgent.avgChatTMPR` | média | Tempo médio de primeira resposta de chat (total) em segundos |
| `ContactPreferredAgent.avgChatTMPRA` | média | Tempo médio de primeira resposta de chat (atribuído) em segundos |
| `ContactPreferredAgent.avgCallTMA` | média | Tempo médio de atendimento de chamadas em segundos |
| `ContactPreferredAgent.countWithAutoLogin` | contagem de registros | Usuários com auto-login habilitado |
| `ContactPreferredAgent.countWithAllContactsGroups` | contagem de registros | Usuários com acesso a todos os grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `ContactPreferredAgent.id` oculta no editor | número | — |
| `ContactPreferredAgent.username` | texto | Nome de usuário |
| `ContactPreferredAgent.fullname` | texto | Nome completo |
| `ContactPreferredAgent.type` | número | Tipo (0-Admin, 1-Supervisor, 2-Agente) |
| `ContactPreferredAgent.locked` | número | Bloqueado (0-Não, 1-Sim) |
| `ContactPreferredAgent.sipuser` | texto | Usuário SIP |
| `ContactPreferredAgent.maxchats` | número | Máximo de chats simultâneos |
| `ContactPreferredAgent.chatenabled` | número | Chat habilitado |
| `ContactPreferredAgent.tasksenabled` | número | Tarefas habilitadas |
| `ContactPreferredAgent.tasksmonitor` | número | Monitor de tarefas habilitado |
| `ContactPreferredAgent.enablesoftphone` | número | Softphone habilitado |
| `ContactPreferredAgent.enabletwofa` | número | 2FA habilitado |
| `ContactPreferredAgent.autologin` | número | Auto-login habilitado (0-Não, 1-Sim) |
| `ContactPreferredAgent.allcontactsgroups` | número | Acesso a todos os grupos de contatos (0-Não, 1-Sim) |
| `ContactPreferredAgent.contactsgroups` | texto | Array JSON de IDs de grupos de contatos |
| `ContactPreferredAgent.tags` | texto | Array JSON de strings com filtros/tags |
| `ContactPreferredAgent.hasTag` | sim/não | Verifica se o item possui a etiqueta cujo ID foi especificado |
| `ContactPreferredAgent.hasContactGroups` | sim/não | Verifica se o item possui o grupo de contatos cujo ID foi especificado |
| `ContactPreferredAgent.hasAnyContactGroups` | número | Verifica se usuário tem algum grupo de contato |
| `ContactPreferredAgent.hasAnyTags` | número | Verifica se usuário tem alguma tag |
| `ContactPreferredAgent.contactGroupsCount` | número | Quantidade de grupos de contatos do usuário |
| `ContactPreferredAgent.tagsCount` | número | Quantidade de tags do usuário |
| `ContactPreferredAgent.chattma` | número | TMA de chat - tempo total (segundos) |
| `ContactPreferredAgent.chattmaa` | número | TMA de chat - tempo atribuído (segundos) |
| `ContactPreferredAgent.chattmpr` | número | TMPR de chat - tempo total (segundos) |
| `ContactPreferredAgent.chattmpra` | número | TMPR de chat - tempo atribuído (segundos) |
| `ContactPreferredAgent.calltma` | número | TMA de chamadas (segundos) |
| `ContactPreferredAgent.canaccessabandoned` | número | Pode acessar abandonados |
| `ContactPreferredAgent.cancreatecampaigns` | número | Pode criar campanhas |
| `ContactPreferredAgent.candropqueuecall` | número | Pode derrubar chamada da fila |
| `ContactPreferredAgent.canrequestaisummary` | número | Pode solicitar resumo IA |
| `ContactPreferredAgent.canseechatssummary` | número | Pode ver resumo de chats |
| `ContactPreferredAgent.canchangeexten` | número | Pode trocar ramal |
| `ContactPreferredAgent.canreopenchat` | número | Pode reabrir chat próprio |
| `ContactPreferredAgent.canreopenotherschat` | número | Pode reabrir chat de outros |
| `ContactPreferredAgent.canuseinternalchat` | número | Pode usar chat interno |
| `ContactPreferredAgent.canopennewchat` | número | Pode abrir novo chat |
| `ContactPreferredAgent.candownloadchat` | número | Pode baixar histórico de chat |
| `ContactPreferredAgent.canexportchat` | número | Pode exportar chat |
| `ContactPreferredAgent.canaccesschatgroups` | número | Pode acessar grupos de chat |
| `ContactPreferredAgent.canreadhistorymessages` | número | Pode ler mensagens históricas |
| `ContactPreferredAgent.limitpulledchats` | número | Limitar chats puxados |
| `ContactPreferredAgent.ignorelimitsforblockedchats` | número | Ignorar limites para chats bloqueados |
| `ContactPreferredAgent.keeponline` | número | Manter online |
| `ContactPreferredAgent.cancreatetasksforeveryone` | número | Pode criar tarefas para qualquer um |
| `ContactPreferredAgent.canchangepreferredagents` | número | Pode alterar agentes preferenciais |
| `ContactPreferredAgent.forcesurvey` | número | Forçar pesquisa |
| `ContactPreferredAgent.caneditgallery` | número | Pode editar galeria |
| `ContactPreferredAgent.caneditfaq` | número | Pode editar FAQ |
| `ContactPreferredAgent.caneditnews` | número | Pode editar notícias |
| `ContactPreferredAgent.caneditcatalog` | número | Pode editar catálogo |
| `ContactPreferredAgent.caneditextensions` | número | Pode editar extensões |
| `ContactPreferredAgent.showscoreondashboard` | número | Mostrar score no dashboard |
| `ContactPreferredAgent.locklogout` | número | Bloquear logout |
| `ContactPreferredAgent.pullincludesonwaitinglist` | número | Puxar incluindo lista de espera |
| `ContactPreferredAgent.canchoosechattopull` | número | Pode escolher chat para puxar |
| `ContactPreferredAgent.canusecopilot` | número | Pode usar copiloto IA |
| `ContactPreferredAgent.allowcopilotscheduler` | número | Permitir agendamento de copiloto |
| `ContactPreferredAgent.enablesupfunctions` | número | Funções de supervisor habilitadas |
| `ContactPreferredAgent.passworddate` | data/hora | Data da última alteração de senha |
| `ContactPreferredAgent.createdAt` | data/hora | Data de criação |
| `ContactPreferredAgent.updatedAt` | data/hora | Data de atualização |
| `ContactPreferredAgent.wanumber` | texto | Número WhatsApp |
| `ContactPreferredAgent.waid` | texto | WhatsApp ID |
| `ContactPreferredAgent.fk_visualgroup` | número | ID do grupo visual |
| `ContactPreferredAgent.preferredqueue` | número | ID da fila preferencial |
| `ContactPreferredAgent.chatsrespondedtoday` | número | Chats respondidos hoje |
| `ContactPreferredAgent.aisummarycounts` | número | Contagem de resumos IA |
| `ContactPreferredAgent.aisuggestionscount` | número | Contagem de sugestões IA |
| `ContactPreferredAgent.copilotqueue` | número | Fila do copiloto |
| `ContactPreferredAgent.lastcounterreset` | número | Último reset dos contadores (timestamp) |

### Contacts

**Contatos** — 16 medidas e 54 dimensões.

Cadastro de contatos e clientes. Contem dados de pessoas fisicas incluindo informacoes de contato multicanal (telefone, email, WhatsApp, redes sociais), endereco e campos personalizados.

| Medida | Agregação | O que representa |
|---|---|---|
| `Contacts.count` | contagem de registros | Total de contatos |
| `Contacts.countActive` | contagem de registros | Contatos ativos |
| `Contacts.countInactive` | contagem de registros | Contatos inativos |
| `Contacts.countWithEmail` | contagem de registros | Contatos com email |
| `Contacts.countWithPhone` | contagem de registros | Contatos com telefone |
| `Contacts.countWithWhatsApp` | contagem de registros | Contatos com WhatsApp |
| `Contacts.countWithFacebook` | contagem de registros | Contatos com Facebook |
| `Contacts.countWithInstagram` | contagem de registros | Contatos com Instagram |
| `Contacts.countDoNotDisturb` | contagem de registros | Contatos em não perturbe |
| `Contacts.countBlockMarketing` | contagem de registros | Contatos que bloquearam campanhas de marketing |
| `Contacts.countBlockUtilities` | contagem de registros | Contatos que bloquearam campanhas utilitárias |
| `Contacts.countWithCompany` | contagem de registros | Contatos vinculados a empresas |
| `Contacts.countWithPreferredAgent` | contagem de registros | Contatos com agente preferencial |
| `Contacts.countWithGroups` | contagem de registros | Contatos com grupos |
| `Contacts.countWithoutGroups` | contagem de registros | Contatos sem grupos |
| `Contacts.countWithExtraData` | contagem de registros | Contatos com dados extras |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Contacts.id` oculta no editor | número | — |
| `Contacts.name` | texto | Nome do contato |
| `Contacts.number` | texto | Número de telefone |
| `Contacts.email` | texto | Email |
| `Contacts.facebook` | texto | Facebook ID |
| `Contacts.instagram` | texto | Instagram ID |
| `Contacts.document` | texto | Documento (CPF/CNPJ) |
| `Contacts.status` | número | Status (0-Inativo, 1-Ativo) |
| `Contacts.address` | texto | Endereço |
| `Contacts.city` | texto | Cidade |
| `Contacts.state` | texto | Estado |
| `Contacts.country` | texto | País |
| `Contacts.postalcode` | texto | CEP |
| `Contacts.donotdisturb` | número | Não perturbe |
| `Contacts.blockmarketingcampaigns` | número | Bloquear campanhas de marketing |
| `Contacts.blockutilitiescampaigns` | número | Bloquear campanhas utilitárias |
| `Contacts.birthdate` | data/hora | Data de nascimento |
| `Contacts.createdAt` | data/hora | Data de criação |
| `Contacts.updatedAt` | data/hora | Data de atualização |
| `Contacts.preferredagents` | texto | Array JSON de IDs de agentes preferenciais |
| `Contacts.groups` | texto | Array JSON de IDs de grupos |
| `Contacts.extradata` | texto | Dados extras em JSON |
| `Contacts.hasPreferredAgent` | sim/não | Verifica se o contato possui o agente preferencial cujo ID foi especificado |
| `Contacts.hasGroup` | sim/não | Verifica se o contato possui o grupo cujo ID foi especificado |
| `Contacts.hasAnyGroups` | número | Verifica se o contato tem algum grupo |
| `Contacts.groupsCount` | número | Quantidade de grupos do contato |
| `Contacts.hasMultipleGroups` | número | Verifica se o contato tem mais de um grupo |
| `Contacts.hasAnyPreferredAgents` | número | Verifica se o contato tem algum agente preferencial (JSON) |
| `Contacts.preferredAgentsCount` | número | Quantidade de agentes preferenciais |
| `Contacts.hasMultiplePreferredAgents` | número | Verifica se o contato tem mais de um agente preferencial |
| `Contacts.neighborhood` | texto | Bairro |
| `Contacts.housenumber` | texto | Número da casa |
| `Contacts.addresscomp` | texto | Complemento do endereço |
| `Contacts.external` | texto | ID externo |
| `Contacts.free1` | texto | Campo livre 1 |
| `Contacts.free2` | texto | Campo livre 2 |
| `Contacts.hasExtraData` | número | Verifica se o contato tem dados extras |
| `Contacts.extradataKeysCount` | número | Quantidade de chaves em extradata |
| `Contacts.extradataValue` | texto | Extrai o valor de uma chave específica do extradata. Use filtro extradataKey para especificar a chave. |
| `Contacts.extradataHasKey` | sim/não | Verifica se uma chave específica existe no extradata. Use filtro extradataKeyCheck. |
| `Contacts.gbid` | texto | Google Business ID |
| `Contacts.preferredagent` | número | ID do agente preferencial |
| `Contacts.createdby` | número | ID do usuário criador |
| `Contacts.waid` | texto | WhatsApp ID |
| `Contacts.extra_field_2` | texto | Devendo |
| `Contacts.extra_field_3` | número | Meses |
| `Contacts.extra_field_4` | texto | link |
| `Contacts.extra_field_5` | texto | link2 |
| `Contacts.extra_field_6` | número | contador |
| `Contacts.extra_field_7` | data/hora | data |
| `Contacts.extra_field_10` | texto | Filho 1 |
| `Contacts.extra_field_11` | texto | Filho 2 |
| `Contacts.extra_field_12` | texto | teste_R |
| `Contacts.extra_field_13` | data/hora | data_vencimento |

Recortes prontos deste cubo, aplicáveis com um clique na configuração do componente:

| Segmento | O que filtra |
|---|---|
| `Contacts.extradataField4IsVIP` | Contatos onde o campo 4 do extradata é VIP |
| `Contacts.extradataMatchesKeyValue` | Filtra contatos onde uma chave específica do extradata tem um valor específico. Use filterExtradataKey e filterExtradataValue. |

### Contactsgroups

**Grupos de Contatos** — 1 medidas e 3 dimensões.

Grupos para organizacao e segmentacao de contatos. Permite categorizar contatos por caracteristicas, campanhas ou qualquer outra classificacao.

| Medida | Agregação | O que representa |
|---|---|---|
| `Contactsgroups.count` | contagem de registros | Total de grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Contactsgroups.id` oculta no editor | número | — |
| `Contactsgroups.name` | texto | Nome do grupo |
| `Contactsgroups.description` | texto | Descricao do grupo |

### Contactstags

**Etiquetas por Contato** — 3 medidas e 3 dimensões.

Relacionamento many-to-many entre contatos e etiquetas. Permite categorizar e organizar contatos usando tags para facilitar filtragem e segmentacao.

| Medida | Agregação | O que representa |
|---|---|---|
| `Contactstags.count` | contagem de registros | Total de relacionamentos contato-tag |
| `Contactstags.distinctContacts` | contagem de valores distintos | Total de contatos distintos com tags |
| `Contactstags.distinctTags` | contagem de valores distintos | Total de tags distintas em contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Contactstags.id` oculta no editor | número | — |
| `Contactstags.fkContact` | número | ID do contato |
| `Contactstags.fkTag` | número | ID da tag |

### FaqAuthor

**Base de Conhecimento -> Autor** — 21 medidas e 71 dimensões.

Usuario que escreveu a FAQ. Permite identificar o autor de cada artigo da base de conhecimento.

| Medida | Agregação | O que representa |
|---|---|---|
| `FaqAuthor.count` | contagem de registros | Total de usuários ativos |
| `FaqAuthor.countActive` | contagem de registros | Usuários ativos |
| `FaqAuthor.countInactive` | contagem de registros | Usuários inativos |
| `FaqAuthor.countAdmins` | contagem de registros | Administradores |
| `FaqAuthor.countSupervisors` | contagem de registros | Supervisores, incluindo agentes com permissão |
| `FaqAuthor.countAgents` | contagem de registros | Agentes |
| `FaqAuthor.countLocked` | contagem de registros | Usuários bloqueados |
| `FaqAuthor.avgChatsToday` | média | Média de chats por usuário hoje |
| `FaqAuthor.totalChatsToday` | soma | Total de chats hoje |
| `FaqAuthor.avgCallsToday` | média | Média de chamadas por usuário hoje |
| `FaqAuthor.totalCallsToday` | soma | Total de chamadas hoje |
| `FaqAuthor.avgMaxChats` | média | Média de limite de chats simultâneos |
| `FaqAuthor.countWithWeakPassword` | contagem de registros | Usuários com senha fraca |
| `FaqAuthor.countWith2FA` | contagem de registros | Usuários com autenticação de 2 fatores |
| `FaqAuthor.avgChatTMA` | média | Tempo médio de atendimento de chat (total) em segundos |
| `FaqAuthor.avgChatTMAA` | média | Tempo médio de atendimento de chat (atribuído) em segundos |
| `FaqAuthor.avgChatTMPR` | média | Tempo médio de primeira resposta de chat (total) em segundos |
| `FaqAuthor.avgChatTMPRA` | média | Tempo médio de primeira resposta de chat (atribuído) em segundos |
| `FaqAuthor.avgCallTMA` | média | Tempo médio de atendimento de chamadas em segundos |
| `FaqAuthor.countWithAutoLogin` | contagem de registros | Usuários com auto-login habilitado |
| `FaqAuthor.countWithAllContactsGroups` | contagem de registros | Usuários com acesso a todos os grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `FaqAuthor.id` oculta no editor | número | — |
| `FaqAuthor.username` | texto | Nome de usuário |
| `FaqAuthor.fullname` | texto | Nome completo |
| `FaqAuthor.type` | número | Tipo (0-Admin, 1-Supervisor, 2-Agente) |
| `FaqAuthor.locked` | número | Bloqueado (0-Não, 1-Sim) |
| `FaqAuthor.sipuser` | texto | Usuário SIP |
| `FaqAuthor.maxchats` | número | Máximo de chats simultâneos |
| `FaqAuthor.chatenabled` | número | Chat habilitado |
| `FaqAuthor.tasksenabled` | número | Tarefas habilitadas |
| `FaqAuthor.tasksmonitor` | número | Monitor de tarefas habilitado |
| `FaqAuthor.enablesoftphone` | número | Softphone habilitado |
| `FaqAuthor.enabletwofa` | número | 2FA habilitado |
| `FaqAuthor.autologin` | número | Auto-login habilitado (0-Não, 1-Sim) |
| `FaqAuthor.allcontactsgroups` | número | Acesso a todos os grupos de contatos (0-Não, 1-Sim) |
| `FaqAuthor.contactsgroups` | texto | Array JSON de IDs de grupos de contatos |
| `FaqAuthor.tags` | texto | Array JSON de strings com filtros/tags |
| `FaqAuthor.hasTag` | sim/não | Verifica se o item possui a etiqueta cujo ID foi especificado |
| `FaqAuthor.hasContactGroups` | sim/não | Verifica se o item possui o grupo de contatos cujo ID foi especificado |
| `FaqAuthor.hasAnyContactGroups` | número | Verifica se usuário tem algum grupo de contato |
| `FaqAuthor.hasAnyTags` | número | Verifica se usuário tem alguma tag |
| `FaqAuthor.contactGroupsCount` | número | Quantidade de grupos de contatos do usuário |
| `FaqAuthor.tagsCount` | número | Quantidade de tags do usuário |
| `FaqAuthor.chattma` | número | TMA de chat - tempo total (segundos) |
| `FaqAuthor.chattmaa` | número | TMA de chat - tempo atribuído (segundos) |
| `FaqAuthor.chattmpr` | número | TMPR de chat - tempo total (segundos) |
| `FaqAuthor.chattmpra` | número | TMPR de chat - tempo atribuído (segundos) |
| `FaqAuthor.calltma` | número | TMA de chamadas (segundos) |
| `FaqAuthor.canaccessabandoned` | número | Pode acessar abandonados |
| `FaqAuthor.cancreatecampaigns` | número | Pode criar campanhas |
| `FaqAuthor.candropqueuecall` | número | Pode derrubar chamada da fila |
| `FaqAuthor.canrequestaisummary` | número | Pode solicitar resumo IA |
| `FaqAuthor.canseechatssummary` | número | Pode ver resumo de chats |
| `FaqAuthor.canchangeexten` | número | Pode trocar ramal |
| `FaqAuthor.canreopenchat` | número | Pode reabrir chat próprio |
| `FaqAuthor.canreopenotherschat` | número | Pode reabrir chat de outros |
| `FaqAuthor.canuseinternalchat` | número | Pode usar chat interno |
| `FaqAuthor.canopennewchat` | número | Pode abrir novo chat |
| `FaqAuthor.candownloadchat` | número | Pode baixar histórico de chat |
| `FaqAuthor.canexportchat` | número | Pode exportar chat |
| `FaqAuthor.canaccesschatgroups` | número | Pode acessar grupos de chat |
| `FaqAuthor.canreadhistorymessages` | número | Pode ler mensagens históricas |
| `FaqAuthor.limitpulledchats` | número | Limitar chats puxados |
| `FaqAuthor.ignorelimitsforblockedchats` | número | Ignorar limites para chats bloqueados |
| `FaqAuthor.keeponline` | número | Manter online |
| `FaqAuthor.cancreatetasksforeveryone` | número | Pode criar tarefas para qualquer um |
| `FaqAuthor.canchangepreferredagents` | número | Pode alterar agentes preferenciais |
| `FaqAuthor.forcesurvey` | número | Forçar pesquisa |
| `FaqAuthor.caneditgallery` | número | Pode editar galeria |
| `FaqAuthor.caneditfaq` | número | Pode editar FAQ |
| `FaqAuthor.caneditnews` | número | Pode editar notícias |
| `FaqAuthor.caneditcatalog` | número | Pode editar catálogo |
| `FaqAuthor.caneditextensions` | número | Pode editar extensões |
| `FaqAuthor.showscoreondashboard` | número | Mostrar score no dashboard |
| `FaqAuthor.locklogout` | número | Bloquear logout |
| `FaqAuthor.pullincludesonwaitinglist` | número | Puxar incluindo lista de espera |
| `FaqAuthor.canchoosechattopull` | número | Pode escolher chat para puxar |
| `FaqAuthor.canusecopilot` | número | Pode usar copiloto IA |
| `FaqAuthor.allowcopilotscheduler` | número | Permitir agendamento de copiloto |
| `FaqAuthor.enablesupfunctions` | número | Funções de supervisor habilitadas |
| `FaqAuthor.passworddate` | data/hora | Data da última alteração de senha |
| `FaqAuthor.createdAt` | data/hora | Data de criação |
| `FaqAuthor.updatedAt` | data/hora | Data de atualização |
| `FaqAuthor.wanumber` | texto | Número WhatsApp |
| `FaqAuthor.waid` | texto | WhatsApp ID |
| `FaqAuthor.fk_visualgroup` | número | ID do grupo visual |
| `FaqAuthor.preferredqueue` | número | ID da fila preferencial |
| `FaqAuthor.chatsrespondedtoday` | número | Chats respondidos hoje |
| `FaqAuthor.aisummarycounts` | número | Contagem de resumos IA |
| `FaqAuthor.aisuggestionscount` | número | Contagem de sugestões IA |
| `FaqAuthor.copilotqueue` | número | Fila do copiloto |
| `FaqAuthor.lastcounterreset` | número | Último reset dos contadores (timestamp) |

### Faqs

**Base de Conhecimento** — 8 medidas e 13 dimensões.

Perguntas frequentes (FAQ) e base de conhecimento. Contem respostas padronizadas para duvidas comuns, podendo ser usadas por agentes ou IA.

| Medida | Agregação | O que representa |
|---|---|---|
| `Faqs.count` | contagem de registros | Total de FAQs |
| `Faqs.countInternal` | contagem de registros | FAQs internas (visiveis para agentes) |
| `Faqs.countPublic` | contagem de registros | FAQs publicas (visiveis para clientes) |
| `Faqs.countAiIndexed` | contagem de registros | FAQs indexadas para IA |
| `Faqs.countWithFile` | contagem de registros | FAQs com arquivo anexo |
| `Faqs.avgRating` | média | Avaliacao media das FAQs |
| `Faqs.totalVotes` | soma | Total de votos em FAQs |
| `Faqs.avgVotes` | média | Media de votos por FAQ |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Faqs.id` oculta no editor | número | — |
| `Faqs.question` | texto | Pergunta |
| `Faqs.type` | número | Tipo da FAQ |
| `Faqs.rating` | número | Avaliacao |
| `Faqs.votes` | número | Numero de votos |
| `Faqs.internal` | número | Visivel internamente (0-Nao, 1-Sim) |
| `Faqs.public` | número | Visivel publicamente (0-Nao, 1-Sim) |
| `Faqs.langcode` | texto | Codigo do idioma |
| `Faqs.parentfaq` | número | ID da FAQ pai |
| `Faqs.writtenby` | número | ID do autor |
| `Faqs.visibility` | texto | Visibilidade da FAQ |
| `Faqs.createdAt` | data/hora | Data de criacao |
| `Faqs.updatedAt` | data/hora | Data de atualizacao |

### Faqsqueues

**FAQs por Fila** — 3 medidas e 3 dimensões.

Relacionamento many-to-many entre FAQs e filas de atendimento. Permite definir quais FAQs estao disponiveis em cada fila.

| Medida | Agregação | O que representa |
|---|---|---|
| `Faqsqueues.count` | contagem de registros | Total de relacionamentos FAQ-fila |
| `Faqsqueues.distinctFaqs` | contagem de valores distintos | Total de FAQs distintas em filas |
| `Faqsqueues.distinctQueues` | contagem de valores distintos | Total de filas distintas com FAQs |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Faqsqueues.id` oculta no editor | número | — |
| `Faqsqueues.fkFaq` | número | ID da FAQ |
| `Faqsqueues.fkQueue` | número | ID da fila |

### Faqstags

**Etiquetas por FAQ** — 3 medidas e 3 dimensões.

Relacionamento many-to-many entre FAQs e etiquetas. Permite categorizar FAQs usando tags para facilitar busca e organizacao.

| Medida | Agregação | O que representa |
|---|---|---|
| `Faqstags.count` | contagem de registros | Total de relacionamentos FAQ-tag |
| `Faqstags.distinctFaqs` | contagem de valores distintos | Total de FAQs distintas com tags |
| `Faqstags.distinctTags` | contagem de valores distintos | Total de tags distintas em FAQs |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Faqstags.id` oculta no editor | número | — |
| `Faqstags.fkFaq` | número | ID da FAQ |
| `Faqstags.fkTag` | número | ID da tag |

### Files

**Arquivos** — 10 medidas e 10 dimensões.

Arquivos armazenados no sistema incluindo imagens, documentos, audios e videos. Pode estar vinculado a oportunidades, tarefas e outros registros.

| Medida | Agregação | O que representa |
|---|---|---|
| `Files.count` | contagem de registros | Total de arquivos |
| `Files.countImages` | contagem de registros | Total de imagens |
| `Files.countAudios` | contagem de registros | Total de áudios |
| `Files.countVideos` | contagem de registros | Total de vídeos |
| `Files.countDocuments` | contagem de registros | Total de documentos |
| `Files.totalSize` | soma | Tamanho total em bytes |
| `Files.avgSize` | média | Tamanho médio em bytes |
| `Files.totalDuration` | soma | Duração total (para áudios/vídeos) em segundos |
| `Files.countWithTranscription` | contagem de registros | Total de arquivos com transcrição |
| `Files.countAiIndexed` | contagem de registros | Total de arquivos indexados por IA |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Files.id` oculta no editor | número | — |
| `Files.mimetype` | texto | Tipo MIME do arquivo |
| `Files.filename` | texto | Nome do arquivo |
| `Files.width` | número | Largura (para imagens/vídeos) |
| `Files.height` | número | Altura (para imagens/vídeos) |
| `Files.duration` | número | Duração em segundos (para áudios/vídeos) |
| `Files.length` | número | Tamanho do arquivo em bytes |
| `Files.fileType` | texto | Tipo de arquivo categorizado |
| `Files.createdAt` | data/hora | Data de criação |
| `Files.updatedAt` | data/hora | Data de atualização |

### History

**Historico de Eventos** — 12 medidas e 9 dimensões.

Historico de eventos dos usuarios do sistema (logins, pausas, mudancas de status). Permite analise de produtividade, disponibilidade e comportamento de agentes.

| Medida | Agregação | O que representa |
|---|---|---|
| `History.count` | contagem de registros | Total de eventos |
| `History.countAppLogin` | contagem de registros | Logins no aplicativo |
| `History.countQueueLogin` | contagem de registros | Logins em filas |
| `History.countPause` | contagem de registros | Pausas |
| `History.countLocked` | contagem de registros | Bloqueios |
| `History.avgDuration` | média | Duração média do evento (segundos) |
| `History.totalDuration` | soma | Duração total (segundos) |
| `History.avgPauseDuration` | média | Duração média de pausas (segundos) |
| `History.totalPauseDuration` | soma | Duração total de pausas (segundos) |
| `History.avgLoginDuration` | média | Duração média de login (segundos) |
| `History.totalLoginDuration` | soma | Duração total de login (segundos) |
| `History.countActiveNow` | contagem de registros | Eventos ativos no momento |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `History.id` oculta no editor | número | — |
| `History.type` | número | Tipo de evento (1-App Login, 2-Queue Login, 3-Pause, 4-Locked) |
| `History.starttime` | data/hora | Data/hora de início |
| `History.stoptime` | data/hora | Data/hora de término |
| `History.lastping` | data/hora | Último ping |
| `History.isActive` | texto | Status do evento |
| `History.duration` | número | Duração do evento em segundos |
| `History.createdAt` | data/hora | Data de criação |
| `History.updatedAt` | data/hora | Data de atualização |

### Opportunities

**Opportunities** — 37 medidas e 127 dimensões.

| Medida | Agregação | O que representa |
|---|---|---|
| `Opportunities.count` | contagem de registros | Total de oportunidades |
| `Opportunities.countOpen` | contagem de registros | Oportunidades em aberto |
| `Opportunities.countWon` | contagem de registros | Oportunidades ganhas |
| `Opportunities.countLost` | contagem de registros | Oportunidades perdidas |
| `Opportunities.countCanceled` | contagem de registros | Oportunidades canceladas |
| `Opportunities.countFrozen` | contagem de registros | Oportunidades congeladas |
| `Opportunities.countStagnated` | contagem de registros | Oportunidades estagnadas |
| `Opportunities.countWithFollowers` | contagem de registros | Oportunidades com seguidores |
| `Opportunities.countWithoutFollowers` | contagem de registros | Oportunidades sem seguidores |
| `Opportunities.totalValue` | soma | LEGADO — valor total em CENTAVOS (a coluna é gravada como inteiro x100). Use totalValueDecimal para exibir na unidade monetária. |
| `Opportunities.totalValueDecimal` | soma | Valor total das oportunidades, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunities.totalRecurrentValue` | soma | LEGADO — valor recorrente total em CENTAVOS (a coluna é gravada como inteiro x100). Use totalRecurrentValueDecimal para exibir na unidade monetária. |
| `Opportunities.totalRecurrentValueDecimal` | soma | Valor recorrente total, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunities.totalFreight` | soma | LEGADO — frete total em CENTAVOS (a coluna é gravada como inteiro x100). Use totalFreightDecimal para exibir na unidade monetária. |
| `Opportunities.totalFreightDecimal` | soma | Frete total, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunities.totalCurrentStageDelta` | soma | LEGADO — variação de valor acumulada na etapa atual, em CENTAVOS. Use totalCurrentStageDeltaDecimal para exibir na unidade monetária. |
| `Opportunities.totalCurrentStageDeltaDecimal` | soma | Quanto de faturamento as oportunidades que ainda estão na etapa ganharam ou perderam desde que entraram nela. Negativo = perda. Complementa o cubo "Variacao de Valor por Etapa", que só registra a variação no momento da saída. Oportunidades nascidas na própria etapa não entram na conta. |
| `Opportunities.totalCurrentStageLossDecimal` | soma | Soma, em valor POSITIVO, apenas do que foi perdido pelas oportunidades ainda paradas na etapa. Isola a perda para que ela não seja mascarada pelos ganhos de outras oportunidades na mesma etapa. |
| `Opportunities.countWithStageBaseline` | contagem de registros | Oportunidades que já mudaram de etapa ao menos uma vez com o monitoramento de variação ligado e, portanto, têm variação mensurável na etapa atual. É o denominador correto das medidas de variação em aberto. |
| `Opportunities.avgValue` | média | LEGADO — valor médio em CENTAVOS (a coluna é gravada como inteiro x100). Use avgValueDecimal para exibir na unidade monetária. |
| `Opportunities.avgValueDecimal` | média | Valor médio por oportunidade, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunities.avgProbability` | média | Probabilidade média de fechamento (%) |
| `Opportunities.totalCloseValue` | soma | LEGADO — valor total fechado em CENTAVOS (a coluna é gravada como inteiro x100). Use totalCloseValueDecimal para exibir na unidade monetária. |
| `Opportunities.totalCloseValueDecimal` | soma | Valor total fechado (apenas oportunidades ganhas), já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunities.totalCloseRecurrentValue` | soma | LEGADO — valor recorrente fechado em CENTAVOS (a coluna é gravada como inteiro x100). Use totalCloseRecurrentValueDecimal para exibir na unidade monetária. |
| `Opportunities.totalCloseRecurrentValueDecimal` | soma | Valor recorrente fechado (apenas oportunidades ganhas), já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunities.avgTimeInStage` | média | Tempo médio no estágio atual (segundos) |
| `Opportunities.avgSalesCycle` | média | Ciclo médio de vendas (segundos) |
| `Opportunities.conversionRate` | valor calculado | Taxa de conversão (%) |
| `Opportunities.weightedValue` | soma | LEGADO — valor ponderado pela probabilidade, em CENTAVOS (value é gravado como inteiro x100). Use weightedValueDecimal para exibir na unidade monetária. |
| `Opportunities.weightedValueDecimal` | soma | Valor das oportunidades em aberto ponderado pela probabilidade de fechamento, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunities.countWithFiles` | contagem de registros | Oportunidades com arquivos anexados |
| `Opportunities.countWithoutFiles` | contagem de registros | Oportunidades sem arquivos anexados |
| `Opportunities.avgFilesPerOpportunity` | média | Média de arquivos por oportunidade |
| `Opportunities.countWithContacts` | contagem de registros | Oportunidades com contatos vinculados |
| `Opportunities.countWithoutContacts` | contagem de registros | Oportunidades sem contatos vinculados |
| `Opportunities.avgContactsPerOpportunity` | média | Média de contatos por oportunidade |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Opportunities.id` oculta no editor | número | — |
| `Opportunities.title` | texto | Título da oportunidade |
| `Opportunities.description` | texto | Descrição |
| `Opportunities.clientid` | texto | ID do cliente |
| `Opportunities.value` | número | LEGADO — valor da oportunidade em CENTAVOS (inteiro x100). Use valueDecimal para exibir na unidade monetária. |
| `Opportunities.valueDecimal` | número | Valor da oportunidade, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunities.recurrentvalue` | número | LEGADO — valor recorrente em CENTAVOS (inteiro x100). Use recurrentvalueDecimal para exibir na unidade monetária. |
| `Opportunities.recurrentvalueDecimal` | número | Valor recorrente da oportunidade, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunities.freight` | número | LEGADO — frete em CENTAVOS (inteiro x100). Use freightDecimal para exibir na unidade monetária. |
| `Opportunities.freightDecimal` | número | Frete da oportunidade, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunities.probability` | número | Probabilidade de fechamento (%) |
| `Opportunities.status` | número | Status (0-Aberto, 1-Ganhou, 2-Perdeu, 3-Cancelado, 4-Congelado, 5-Funil excluído) |
| `Opportunities.visibility` | número | Visibilidade da oportunidade |
| `Opportunities.stagnated` | número | Oportunidade estagnada (0-Não, 1-Sim) |
| `Opportunities.closereason` | texto | Motivo de fechamento |
| `Opportunities.closevalue` | número | LEGADO — valor de fechamento em CENTAVOS (inteiro x100). Use closevalueDecimal para exibir na unidade monetária. |
| `Opportunities.closevalueDecimal` | número | Valor de fechamento da oportunidade, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunities.mainphone` | texto | Telefone principal |
| `Opportunities.mainmail` | texto | Email principal |
| `Opportunities.city` | texto | Cidade |
| `Opportunities.state` | texto | Estado |
| `Opportunities.country` | texto | País |
| `Opportunities.origin` | número | Origem da oportunidade |
| `Opportunities.expectedclosedate` | data/hora | Data esperada de fechamento |
| `Opportunities.closedat` | data/hora | Data de fechamento |
| `Opportunities.frozenuntil` | data/hora | Congelado até |
| `Opportunities.createdAt` | data/hora | Data de criação |
| `Opportunities.updatedAt` | data/hora | Data de atualização |
| `Opportunities.stagebegintime` | data/hora | Data/hora de início no estágio atual |
| `Opportunities.stagebeginvalue` | número | LEGADO — valor da oportunidade, em CENTAVOS, no momento em que ela entrou na etapa atual. Vazio quando a oportunidade nasceu nesta etapa ou quando o funil não monitora variação. Use stagebeginvalueDecimal para exibir na unidade monetária. |
| `Opportunities.stagebeginvalueDecimal` | número | Valor que a oportunidade tinha ao entrar na etapa em que está agora, já na unidade monetária. Vazio quando ela nasceu nesta etapa ou quando o funil não monitora variação de valor. |
| `Opportunities.stagebeginrecurrentvalue` | número | LEGADO — valor recorrente, em CENTAVOS, na entrada da etapa atual. Use stagebeginrecurrentvalueDecimal para exibir na unidade monetária. |
| `Opportunities.stagebeginrecurrentvalueDecimal` | número | Valor recorrente que a oportunidade tinha ao entrar na etapa em que está agora, já na unidade monetária. |
| `Opportunities.currentStageDelta` | número | LEGADO — variação de valor da oportunidade dentro da etapa atual, em CENTAVOS, com sinal. Use currentStageDeltaDecimal para exibir na unidade monetária. |
| `Opportunities.currentStageDeltaDecimal` | número | Quanto a oportunidade já ganhou (positivo) ou perdeu (negativo) de faturamento desde que entrou na etapa em que está. Vazio quando ela nasceu nesta etapa ou quando o funil não monitora variação. |
| `Opportunities.stagebeginfrom` | número | ID da etapa de onde a oportunidade veio ao entrar na etapa atual. Vazio quando ela nasceu na etapa atual. |
| `Opportunities.bornInCurrentStage` | número | 1 quando a oportunidade nunca saiu da etapa em que foi criada, 0 quando chegou nela vinda de outra. Oportunidades com 1 não têm variação de valor de etapa a medir. |
| `Opportunities.fk_pipeline` | número | ID do pipeline |
| `Opportunities.fk_stage` | número | ID do estágio |
| `Opportunities.fk_company` | número | ID da empresa |
| `Opportunities.responsableid` | número | ID do responsável |
| `Opportunities.createdby` | número | ID do criador |
| `Opportunities.closedby` | número | ID de quem fechou |
| `Opportunities.fk_campaign` | número | ID da campanha de disparo que originou a oportunidade (herdado do atendimento, quando aplicável) |
| `Opportunities.closerecurrentvalue` | número | LEGADO — valor recorrente de fechamento em CENTAVOS (inteiro x100). Use closerecurrentvalueDecimal para exibir na unidade monetária. |
| `Opportunities.closerecurrentvalueDecimal` | número | Valor recorrente de fechamento da oportunidade, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunities.followers` | texto | Array JSON de IDs de usuários seguidores |
| `Opportunities.hasFollower` | sim/não | Verifica se a oportunidade possui o seguidor cujo ID foi especificado |
| `Opportunities.hasAnyFollowers` | número | Verifica se a oportunidade tem algum seguidor |
| `Opportunities.followersCount` | número | Quantidade de seguidores da oportunidade |
| `Opportunities.hasMultipleFollowers` | número | Verifica se a oportunidade tem mais de um seguidor |
| `Opportunities.address1` | texto | Endereço linha 1 |
| `Opportunities.address2` | texto | Endereço linha 2 |
| `Opportunities.formattedlocation` | texto | Localização formatada |
| `Opportunities.postalcode` | texto | Código postal |
| `Opportunities.lat` | número | Latitude |
| `Opportunities.lon` | número | Longitude |
| `Opportunities.countrycode` | texto | Código do país |
| `Opportunities.locationtype` | texto | Tipo de localização |
| `Opportunities.stagautomationrun` | número | Automação de estágio executada (0-Não, 1-Sim) |
| `Opportunities.duedateautomationrun` | número | Automação de vencimento executada (0-Não, 1-Sim) |
| `Opportunities.closeobs` | texto | Observações de fechamento |
| `Opportunities.order` | número | Ordem |
| `Opportunities.frozenat` | número | Timestamp de congelamento |
| `Opportunities.parentopportunity` | texto | Oportunidade pai (JSON) |
| `Opportunities.formsdata` | texto | Dados de formulários (JSON) |
| `Opportunities.hasFile` | sim/não | Verifica se a oportunidade tem arquivos anexados |
| `Opportunities.fileCount` | número | Quantidade de arquivos anexados |
| `Opportunities.hasContacts` | sim/não | Verifica se a oportunidade tem contatos vinculados |
| `Opportunities.contactCount` | número | Quantidade de contatos vinculados |
| `Opportunities.hasFormsData` | número | Verifica se a oportunidade tem dados de formulário |
| `Opportunities.formsdataKeysCount` | número | Quantidade de chaves em formsdata |
| `Opportunities.formsdataValue` | texto | Extrai o valor de uma chave específica do formsdata. Use filtro formsdataKey. |
| `Opportunities.formsdataHasKey` | sim/não | Verifica se uma chave específica existe no formsdata. Use filtro formsdataKeyCheck. |
| `Opportunities.isCart` | número | Oportunidade criada como carrinho de um atendimento de webchat (1) ou oportunidade comum (0). Carrinhos inflam a contagem do funil: exclua-os com o segmento withoutCarts antes de medir conversão. |
| `Opportunities.cartDirty` | número | Só para carrinhos: 1 quando algum produto chegou a entrar no carrinho alguma vez (ainda que removido depois), 0 quando o carrinho nunca recebeu item. É a distinção que decide o destino do carrinho no encerramento do atendimento. |
| `Opportunities.cartLocked` | número | Carrinho bloqueado para edição (1). Enquanto bloqueado, os preços dos itens ficam congelados no valor que tinham no bloqueio. |
| `Opportunities.pipeline_name` | texto | Nome do pipeline |
| `Opportunities.stage_name` | texto | Nome do estágio |
| `Opportunities.company_name` | texto | Nome da empresa |
| `Opportunities.responsible_name` | texto | Nome completo do responsável |
| `Opportunities.created_by_name` | texto | Nome completo do criador |
| `Opportunities.closed_by_name` | texto | Nome completo de quem fechou |
| `Opportunities.origin_name` | texto | Nome da origem |
| `Opportunities.stage_origin_name` | texto | Nome da etapa de onde a oportunidade veio ao entrar na etapa atual. Vazio quando ela nasceu na etapa atual. |
| `Opportunities.form_field_192067f0` | texto | [cadCliente] Nome |
| `Opportunities.form_field_22d3ed30` | texto | [cadCliente] Telefone |
| `Opportunities.form_field_30db6340` | texto | [cadCliente] E-mail |
| `Opportunities.form_field_3a4e3600` | data/hora | [cadCliente] Data |
| `Opportunities.form_field_55eef700` | texto | [ApresentacaoProduto] Enviou Folder |
| `Opportunities.form_field_787ce470` | texto | [ApresentacaoProduto] Desconto |
| `Opportunities.form_field_99395120` | texto | [Formulário teste ] Profissional |
| `Opportunities.form_field_9ba56f20` | data/hora | [Formulário teste ] Data e Hora |
| `Opportunities.form_field_9e9e63d0` | número | [Formulário teste ] Novo campo Especialidade / Procedimento |
| `Opportunities.form_field_c2518700` | data/hora | [testedata] Novo campo |
| `Opportunities.form_field_1c417800` | texto | [avaliacao_cloudapi_ev] Nome |
| `Opportunities.form_field_44eab5a0` | texto | [avaliacao_cloudapi_ev] Documento |
| `Opportunities.form_field_4b4ced00` | texto | [avaliacao_cloudapi_ev] Email |
| `Opportunities.form_field_4c4a86e0` | texto | [avaliacao_cloudapi_ev] Telefone |
| `Opportunities.form_field_42295360` | número | [Protocolo] Protocolo |
| `Opportunities.form_field_9b389510` | número | [delivery_ev] qtd_agua |
| `Opportunities.form_field_9d11c1e0` | número | [delivery_ev] qtd_gas |
| `Opportunities.form_field_d12570f0` | texto | [delivery_ev] produto |
| `Opportunities.form_field_f1b3b0490` | texto | [Form_Robson] Nome |
| `Opportunities.form_field_f8f948690` | texto | [Form_Robson] Quebra de linha |
| `Opportunities.form_field_fc4938b40` | texto | [Form_Robson] Telefone |
| `Opportunities.form_field_fb9a71830` | texto | [Form_Robson] Quebra de linha |
| `Opportunities.form_field_fd13026b0` | texto | [Form_Robson] E-mail |
| `Opportunities.form_field_f1b0a94c0` | texto | [Formulário Juliana] Novo campo |
| `Opportunities.form_field_f1db4cd30` | texto | [Formulário Juliana] Novo campo |
| `Opportunities.form_field_f254f3670` | data/hora | [Formulário Juliana] Novo campo |
| `Opportunities.form_field_f1eb61090` | texto | [Form_Lucas] Email |
| `Opportunities.form_field_f1f8b61f0` | texto | [Form_Lucas] Endereço |
| `Opportunities.form_field_f204933b0` | texto | [Form_Lucas] Forma de Pagamento |
| `Opportunities.form_field_f3c24a2b0` | texto | [Form_Lucas] cpf |
| `Opportunities.form_field_flushalink` | texto | [Form_Lucas] LinkedIn |
| `Opportunities.form_field_flushaemp` | texto | [Form_Lucas] Empresa |
| `Opportunities.form_field_flushacargo` | texto | [Form_Lucas] Cargo |
| `Opportunities.form_field_flushatel` | texto | [Form_Lucas] Telefone (Lusha) |
| `Opportunities.form_field_flushastat` | texto | [Form_Lucas] Lusha - Status |
| `Opportunities.form_field_fe6457560` | data/hora | [Selecione os dados do agendamento] Novo campo |
| `Opportunities.form_field_f19516390` | data/hora | [REUNIÃO] Novo campo |
| `Opportunities.form_field_f97ce2990` | texto | [Produtos Relacionado] Grupos de Produto |
| `Opportunities.form_field_f1678c050` | texto | [Grupos] Lista |
| `Opportunities.form_field_endereco` | texto | [Dados de entrega (Ivann)] Endereço de entrega |
| `Opportunities.form_field_pagamento` | texto | [Dados de entrega (Ivann)] Forma de pagamento |
| `Opportunities.form_field_observacoes` | texto | [Dados de entrega (Ivann)] Observações |

Recortes prontos deste cubo, aplicáveis com um clique na configuração do componente:

| Segmento | O que filtra |
|---|---|
| `Opportunities.withFiles` | Oportunidades com arquivos anexados |
| `Opportunities.withoutFiles` | Oportunidades sem arquivos anexados |
| `Opportunities.withContacts` | Oportunidades com contatos vinculados |
| `Opportunities.withoutContacts` | Oportunidades sem contatos vinculados |
| `Opportunities.withoutCarts` | Exclui as oportunidades criadas como carrinho de atendimento de webchat, deixando apenas as oportunidades de negócio. |
| `Opportunities.onlyCarts` | Apenas as oportunidades criadas como carrinho de atendimento de webchat. |
| `Opportunities.formsdataMatchesKeyValue` | Filtra oportunidades onde uma chave específica do formsdata tem um valor específico. Use filterFormsdataKey e filterFormsdataValue. |

### Opportunitiescontacts

**Contatos por Oportunidade** — 5 medidas e 3 dimensões.

Relacionamento entre oportunidades e contatos. Permite vincular multiplos contatos a uma oportunidade de venda, identificando o papel de cada contato no negocio.

| Medida | Agregação | O que representa |
|---|---|---|
| `Opportunitiescontacts.count` | contagem de registros | Total de relacionamentos oportunidade-contato |
| `Opportunitiescontacts.distinctOpportunities` | contagem de valores distintos | Total de oportunidades distintas |
| `Opportunitiescontacts.distinctContacts` | contagem de valores distintos | Total de contatos distintos |
| `Opportunitiescontacts.avgContactsPerOpportunity` | valor calculado | Média de contatos por oportunidade |
| `Opportunitiescontacts.avgOpportunitiesPerContact` | valor calculado | Média de oportunidades por contato |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Opportunitiescontacts.id` oculta no editor | número | — |
| `Opportunitiescontacts.fkOpportunity` | número | ID da oportunidade |
| `Opportunitiescontacts.fkContact` | número | ID do contato |

### Opportunitiesdeltas

**Variacao de Valor por Etapa** — 14 medidas e 25 dimensões.

Variacao de valor (delta) que cada oportunidade sofreu enquanto esteve em cada etapa do funil. Uma linha por saida de etapa com variacao. Delta NEGATIVO significa PERDA de faturamento na etapa e delta POSITIVO significa ganho. Use para descobrir em que etapa o faturamento esta sendo perdido. Valores crus estao em CENTAVOS: prefira as medidas e dimensoes terminadas em Decimal para exibir na unidade monetaria.

| Medida | Agregação | O que representa |
|---|---|---|
| `Opportunitiesdeltas.count` | contagem de registros | Total de variacoes de valor registradas (uma por saida de etapa com variacao) |
| `Opportunitiesdeltas.distinctOpportunities` | contagem de valores distintos | Total de oportunidades distintas que tiveram variacao de valor no periodo |
| `Opportunitiesdeltas.totalDelta` | soma | LEGADO — soma com sinal das variacoes de valor, em CENTAVOS (a coluna e gravada como inteiro x100). Resultado negativo = perda liquida de faturamento. Use totalDeltaDecimal para exibir na unidade monetaria. |
| `Opportunitiesdeltas.totalDeltaDecimal` | soma | Soma COM SINAL das variações de valor, já na unidade monetária (convertida dos centavos gravados no banco). Valor NEGATIVO significa perda líquida de faturamento nas etapas do recorte; positivo, ganho líquido. |
| `Opportunitiesdeltas.totalRecurrentDelta` | soma | LEGADO — soma com sinal das variacoes de valor RECORRENTE, em CENTAVOS (inteiro x100). Negativo = perda de receita recorrente. Use totalRecurrentDeltaDecimal para exibir na unidade monetaria. |
| `Opportunitiesdeltas.totalRecurrentDeltaDecimal` | soma | Soma COM SINAL das variações de valor recorrente, já na unidade monetária. Valor NEGATIVO significa perda líquida de receita recorrente nas etapas do recorte. |
| `Opportunitiesdeltas.totalLoss` | soma | LEGADO — soma apenas das variacoes NEGATIVAS (faturamento perdido nas etapas), em CENTAVOS. O resultado e negativo. Use totalLossDecimal para exibir na unidade monetaria. |
| `Opportunitiesdeltas.totalLossDecimal` | soma | Soma apenas das variações NEGATIVAS — o faturamento efetivamente perdido dentro das etapas, já na unidade monetária. O resultado é negativo (ganhos não abatem a perda aqui). |
| `Opportunitiesdeltas.totalGain` | soma | LEGADO — soma apenas das variacoes POSITIVAS (faturamento ganho nas etapas), em CENTAVOS. Use totalGainDecimal para exibir na unidade monetaria. |
| `Opportunitiesdeltas.totalGainDecimal` | soma | Soma apenas das variações POSITIVAS — o faturamento acrescentado dentro das etapas, já na unidade monetária (perdas não abatem o ganho aqui). |
| `Opportunitiesdeltas.countLoss` | contagem de registros | Quantidade de passagens por etapa que TERMINARAM COM PERDA de valor (delta negativo) |
| `Opportunitiesdeltas.countGain` | contagem de registros | Quantidade de passagens por etapa que terminaram com ganho de valor (delta positivo) |
| `Opportunitiesdeltas.avgDelta` | média | LEGADO — variacao media de valor por passagem de etapa, em CENTAVOS. Negativo = perda media. Use avgDeltaDecimal para exibir na unidade monetaria. |
| `Opportunitiesdeltas.avgDeltaDecimal` | média | Variação média de valor por passagem de etapa, já na unidade monetária. Valor NEGATIVO significa que, em média, a oportunidade perde faturamento na etapa. |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Opportunitiesdeltas.id` oculta no editor | número | — |
| `Opportunitiesdeltas.fkOpportunity` | número | ID da oportunidade que sofreu a variação de valor |
| `Opportunitiesdeltas.fkPipeline` | número | ID do funil (pipeline) onde a variação aconteceu |
| `Opportunitiesdeltas.fkStage` | número | ID da etapa que a oportunidade DEIXOU — é dentro dela que a variação aconteceu. Para o nome da etapa, use o cubo Pipestages. |
| `Opportunitiesdeltas.fkFromstage` | número | ID da etapa de ONDE a oportunidade tinha vindo ao entrar na etapa medida. Nulo quando não havia etapa anterior. Para o nome, use o cubo OpportunityDeltaFromStage. |
| `Opportunitiesdeltas.fkTostage` | número | ID da etapa de DESTINO ao sair da etapa medida. Nulo quando a saída foi por ganho ou perda da oportunidade. Para o nome, use o cubo OpportunityDeltaToStage. |
| `Opportunitiesdeltas.fkUser` | número | ID do usuário que provocou a saída da etapa. Nulo ou 0 = a saída foi feita pelo sistema ou por uma automação. |
| `Opportunitiesdeltas.reason` | número | Motivo da saída da etapa (0-Mudou de etapa, 1-Ganhou, 2-Perdeu, 3-Mudou de funil) |
| `Opportunitiesdeltas.reasonName` | texto | Nome legível do motivo da saída da etapa |
| `Opportunitiesdeltas.entryvalue` | número | LEGADO — valor da oportunidade na ENTRADA da etapa, em CENTAVOS (inteiro x100). Use entryvalueDecimal para exibir na unidade monetária. |
| `Opportunitiesdeltas.entryvalueDecimal` | número | Valor da oportunidade quando ela entrou na etapa, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunitiesdeltas.exitvalue` | número | LEGADO — valor da oportunidade na SAÍDA da etapa, em CENTAVOS (inteiro x100). Use exitvalueDecimal para exibir na unidade monetária. |
| `Opportunitiesdeltas.exitvalueDecimal` | número | Valor da oportunidade quando ela saiu da etapa, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Opportunitiesdeltas.delta` | número | LEGADO — variação de valor na etapa (saída menos entrada) COM SINAL, em CENTAVOS (inteiro x100). NEGATIVO = perda de faturamento na etapa. Use deltaDecimal para exibir na unidade monetária. |
| `Opportunitiesdeltas.deltaDecimal` | número | Variação de valor sofrida dentro da etapa (saída menos entrada), já na unidade monetária. Valor NEGATIVO significa PERDA de faturamento na etapa; positivo, ganho. |
| `Opportunitiesdeltas.entryrecurrentvalue` | número | LEGADO — valor recorrente na ENTRADA da etapa, em CENTAVOS (inteiro x100). Use entryrecurrentvalueDecimal para exibir na unidade monetária. |
| `Opportunitiesdeltas.entryrecurrentvalueDecimal` | número | Valor recorrente da oportunidade quando ela entrou na etapa, já na unidade monetária. |
| `Opportunitiesdeltas.exitrecurrentvalue` | número | LEGADO — valor recorrente na SAÍDA da etapa, em CENTAVOS (inteiro x100). Use exitrecurrentvalueDecimal para exibir na unidade monetária. |
| `Opportunitiesdeltas.exitrecurrentvalueDecimal` | número | Valor recorrente da oportunidade quando ela saiu da etapa, já na unidade monetária. |
| `Opportunitiesdeltas.recurrentdelta` | número | LEGADO — variação do valor RECORRENTE na etapa COM SINAL, em CENTAVOS (inteiro x100). NEGATIVO = perda de receita recorrente na etapa. Use recurrentdeltaDecimal para exibir na unidade monetária. |
| `Opportunitiesdeltas.recurrentdeltaDecimal` | número | Variação do valor recorrente dentro da etapa (saída menos entrada), já na unidade monetária. Valor NEGATIVO significa PERDA de receita recorrente na etapa. |
| `Opportunitiesdeltas.enteredat` | data/hora | Data/hora em que a oportunidade ENTROU na etapa medida |
| `Opportunitiesdeltas.exitedat` | data/hora | Data/hora em que a oportunidade SAIU da etapa medida. É a data do fato: use esta dimensão para recortar o período do relatório. |
| `Opportunitiesdeltas.timeInStage` | número | Tempo em segundos que a oportunidade passou na etapa até sofrer esta variação. Nulo quando a data de entrada não é conhecida. |
| `Opportunitiesdeltas.lastbisync` | data/hora | Última sincronização de BI |

### Opportunitiesfiles

**Arquivos por Oportunidade** — 7 medidas e 7 dimensões.

Relacionamento entre oportunidades e arquivos anexados. Permite gerenciar documentos, propostas e materiais vinculados a cada oportunidade.

| Medida | Agregação | O que representa |
|---|---|---|
| `Opportunitiesfiles.count` | contagem de registros | Total de arquivos vinculados a oportunidades |
| `Opportunitiesfiles.countProductAttachments` | contagem de registros | Anexos vinculados a um produto específico do carrinho — a receita de um medicamento, por exemplo. Anexos criados antes da existência desse vínculo contam como anexo do carrinho. |
| `Opportunitiesfiles.countCartAttachments` | contagem de registros | Anexos da oportunidade ou do carrinho como um todo, sem vínculo com um produto específico. |
| `Opportunitiesfiles.distinctProductsWithAttachment` | contagem de valores distintos | Quantidade de produtos distintos que receberam ao menos um anexo. |
| `Opportunitiesfiles.distinctOpportunitiesWithProductAttachment` | contagem de valores distintos | Oportunidades em que ao menos um produto do carrinho recebeu anexo. É o numerador do indicador de pedidos com receita entregue. |
| `Opportunitiesfiles.countByClient` | contagem de registros | Anexos que o próprio cliente enviou pela tela do carrinho dele. |
| `Opportunitiesfiles.countByAgent` | contagem de registros | Anexos enviados pelo lado do atendimento — atendente, assistente de IA, automação ou extensão. |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Opportunitiesfiles.id` oculta no editor | número | — |
| `Opportunitiesfiles.fkOpportunity` | número | ID da oportunidade |
| `Opportunitiesfiles.fkFile` | número | ID do arquivo |
| `Opportunitiesfiles.fkProduct` | número | ID do produto do carrinho a que o anexo se refere. Vazio ou 0 quando o anexo é do carrinho ou da oportunidade como um todo — que é o caso de todo anexo criado antes de o vínculo por produto existir. |
| `Opportunitiesfiles.isProductAttachment` | número | 1 quando o anexo se refere a um produto específico do carrinho, 0 quando se refere ao carrinho ou à oportunidade como um todo. |
| `Opportunitiesfiles.product_name` | texto | Nome do produto a que o anexo se refere. |
| `Opportunitiesfiles.byclient` | número | 1 quando o próprio cliente enviou o anexo pela tela do carrinho, 0 quando veio do lado do atendimento (atendente, assistente de IA, automação ou extensão). Anexos criados antes dessa distinção contam como enviados pelo atendimento. |

### Opportunitieshistory

**Histórico de Oportunidades** — 10 medidas e 7 dimensões.

Linha do tempo das oportunidades do CRM: criacao, atualizacao, troca de responsavel, mudanca de etapa, ganho, perda, reabertura e execucao de automacao. Use para medir o MOVIMENTO do funil ao longo do tempo; para o estado atual de cada oportunidade, use o cubo Opportunities.

| Medida | Agregação | O que representa |
|---|---|---|
| `Opportunitieshistory.count` | contagem de registros | Total de eventos registrados |
| `Opportunitieshistory.distinctOpportunities` | contagem de valores distintos | Total de oportunidades distintas com eventos no periodo |
| `Opportunitieshistory.countCreated` | contagem de registros | Oportunidades criadas |
| `Opportunitieshistory.countUpdated` | contagem de registros | Atualizacoes de dados da oportunidade |
| `Opportunitieshistory.countResponsibleChanged` | contagem de registros | Transferencias de responsavel |
| `Opportunitieshistory.countStageChanged` | contagem de registros | Mudancas de etapa no funil |
| `Opportunitieshistory.countWon` | contagem de registros | Oportunidades marcadas como ganhas |
| `Opportunitieshistory.countLost` | contagem de registros | Oportunidades marcadas como perdidas |
| `Opportunitieshistory.countReopened` | contagem de registros | Oportunidades reabertas |
| `Opportunitieshistory.countAutomation` | contagem de registros | Eventos gerados por execucao de automacao |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Opportunitieshistory.id` oculta no editor | número | — |
| `Opportunitieshistory.fk_opportunity` | número | ID da oportunidade |
| `Opportunitieshistory.type` | número | Tipo do evento (0-Criacao, 1-Atualizacao, 2-Transferencia de responsavel, 3-Mudanca de etapa, 4-Ganhou, 5-Perdeu, 6-Reabriu, 7-Executou automacao) |
| `Opportunitieshistory.typeName` | texto | Nome do tipo do evento |
| `Opportunitieshistory.text` | texto | Descricao do evento em texto livre. Campo de alta cardinalidade: use em consulta de linhas (com limit), nunca como agrupamento de um grafico. |
| `Opportunitieshistory.createdAt` | data/hora | Data/hora do evento |
| `Opportunitieshistory.updatedAt` | data/hora | Data/hora da ultima alteracao do registro |

Recortes prontos deste cubo, aplicáveis com um clique na configuração do componente:

| Segmento | O que filtra |
|---|---|
| `Opportunitieshistory.stageMovements` | Somente mudancas de etapa |
| `Opportunitieshistory.outcomes` | Somente desfechos (ganho ou perda) |

### Opportunitiesproducts

**Produtos por Oportunidade** — 7 medidas e 20 dimensões.

Produtos incluidos em cada oportunidade de venda. Contem informacoes de quantidade, preco, descontos e valor total por produto no carrinho da oportunidade.

| Medida | Agregação | O que representa |
|---|---|---|
| `Opportunitiesproducts.count` | contagem de registros | Total de produtos em oportunidades |
| `Opportunitiesproducts.distinctOpportunities` | contagem de valores distintos | Total de oportunidades com produtos |
| `Opportunitiesproducts.distinctProducts` | contagem de valores distintos | Total de produtos distintos vendidos |
| `Opportunitiesproducts.totalQuantity` | soma | LEGADO — quantidade total multiplicada por 100 (1 unidade é gravada como 100). Use totalQuantityDecimal para a quantidade real. |
| `Opportunitiesproducts.totalQuantityDecimal` | soma | Quantidade total de produtos na quantidade real (convertida do inteiro x100 gravado no banco). |
| `Opportunitiesproducts.avgQuantity` | média | LEGADO — quantidade média multiplicada por 100 (1 unidade é gravada como 100). Use avgQuantityDecimal para a quantidade real. |
| `Opportunitiesproducts.avgQuantityDecimal` | média | Quantidade média por item na quantidade real (convertida do inteiro x100 gravado no banco). |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Opportunitiesproducts.id` oculta no editor | número | — |
| `Opportunitiesproducts.fkOpportunity` | número | ID da oportunidade |
| `Opportunitiesproducts.fkProduct` | número | ID do produto |
| `Opportunitiesproducts.qty` | número | LEGADO — quantidade multiplicada por 100 (1 unidade é gravada como 100). Use qtyDecimal para a quantidade real. |
| `Opportunitiesproducts.qtyDecimal` | número | Quantidade real do item (convertida do inteiro x100 gravado no banco). |
| `Opportunitiesproducts.price` | número | LEGADO — preço unitário do produto em CENTAVOS, resolvido via join com Products (a tabela opportunitiesproducts não tem coluna de preço). É o preço de TABELA do catálogo e IGNORA o preço promocional: um item em promoção é cobrado por outro valor, e num carrinho bloqueado o preço do item está congelado e é outro ainda — nos dois casos use effectivePrice. Use priceDecimal para exibir na unidade monetária. |
| `Opportunitiesproducts.priceDecimal` | número | Preço unitário do produto (de tabela, antes do desconto), já na unidade monetária. Resolvido via join com Products, pois a tabela opportunitiesproducts não tem coluna de preço. ATENÇÃO: é o preço de TABELA do catálogo, não o do item, e IGNORA o promocional em vigor. Num carrinho bloqueado o preço fica ainda congelado no valor do momento do bloqueio. O que o cliente, o agente e o cartão de pedido enxergam é o efetivo — use effectivePriceDecimal para bater com eles. |
| `Opportunitiesproducts.effectivePrice` | número | LEGADO — preço unitário efetivo em CENTAVOS: o congelado do item quando o carrinho foi bloqueado, senão o promocional em vigor, senão o de tabela. Use effectivePriceDecimal para exibir na unidade monetária. |
| `Opportunitiesproducts.effectivePriceDecimal` | número | Preço unitário efetivamente cobrado no item, já na unidade monetária: o congelado quando o carrinho foi bloqueado, senão o promocional em vigor, senão o de tabela. É este que corresponde ao que o cliente viu, ao que o agente vê no carrinho e ao cartão de pedido — use este, e não priceDecimal, para calcular receita. |
| `Opportunitiesproducts.effectiveRecurrentPriceDecimal` | número | Preço recorrente efetivamente cobrado no item, já na unidade monetária: o congelado quando o carrinho foi bloqueado, senão o vigente no catálogo. |
| `Opportunitiesproducts.discount` | número | LEGADO — desconto com o percentual multiplicado por 100 (10% é gravado como 1000). Use discountDecimal para obter o percentual real. |
| `Opportunitiesproducts.discountDecimal` | número | Desconto em pontos percentuais reais (ex.: 10 significa 10%), convertido do inteiro x100 gravado no banco. Atenção: o formatador "Porcentagem" do widget espera fração (0,1 = 10%) e multiplica por 100, então aplicá-lo aqui exibiria 1000%; use "Número" ou o template personalizado "{0}%". |
| `Opportunitiesproducts.recurrentdiscount` | número | LEGADO — desconto recorrente com o percentual multiplicado por 100 (10% é gravado como 1000). Use recurrentdiscountDecimal para obter o percentual real. |
| `Opportunitiesproducts.recurrentdiscountDecimal` | número | Desconto recorrente em pontos percentuais reais (ex.: 10 significa 10%), convertido do inteiro x100 gravado no banco. Atenção: o formatador "Porcentagem" do widget espera fração (0,1 = 10%) e multiplica por 100, então aplicá-lo aqui exibiria 1000%; use "Número" ou o template personalizado "{0}%". |
| `Opportunitiesproducts.systemdiscountDecimal` | número | Parcela do desconto concedida automaticamente pelo sistema (automação, extensão, API ou assistente de IA), em pontos percentuais reais. Não é limitada pelo desconto máximo do cadastro do produto. |
| `Opportunitiesproducts.systemrecurrentdiscountDecimal` | número | Idem, sobre o valor recorrente do item. |
| `Opportunitiesproducts.effectiveDiscountDecimal` | número | Desconto realmente aplicado na linha: a parcela concedida pelo atendente MAIS a concedida pelo sistema, com teto de 100%. É este o percentual que fecha com o preço cobrado; as duas parcelas isoladas servem para analisar a origem do abatimento. |
| `Opportunitiesproducts.effectiveRecurrentDiscountDecimal` | número | Idem, sobre o valor recorrente do item. |
| `Opportunitiesproducts.disableusersdiscount` | número | 1 quando o desconto manual do atendente está bloqueado nesta linha (por automação ou extensão), 0 quando está liberado. |
| `Opportunitiesproducts.notes` | texto | Observação interna da linha do carrinho, escrita por automação ou extensão. Visível ao atendente, nunca ao cliente. |

### Opportunitiestags

**Etiquetas por Oportunidade** — 3 medidas e 3 dimensões.

Relacionamento entre oportunidades e etiquetas (tags). Permite categorizar, organizar e filtrar oportunidades por diferentes criterios.

| Medida | Agregação | O que representa |
|---|---|---|
| `Opportunitiestags.count` | contagem de registros | Total de relacionamentos oportunidade-tag |
| `Opportunitiestags.distinctOpportunities` | contagem de valores distintos | Total de oportunidades distintas com tags |
| `Opportunitiestags.distinctTags` | contagem de valores distintos | Total de tags distintas em oportunidades |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Opportunitiestags.id` oculta no editor | número | — |
| `Opportunitiestags.fkOpportunity` | número | ID da oportunidade |
| `Opportunitiestags.fkTag` | número | ID da tag |

### Opportunitiestimes

**Tempo por Estagio da Oportunidade** — 7 medidas e 8 dimensões.

Registro do tempo que cada oportunidade passou em cada estagio do pipeline. Permite analise detalhada do ciclo de vendas e identificacao de gargalos no funil.

| Medida | Agregação | O que representa |
|---|---|---|
| `Opportunitiestimes.count` | contagem de registros | Total de registros de tempo por etapa |
| `Opportunitiestimes.distinctOpportunities` | contagem de valores distintos | Total de oportunidades distintas com registro de tempo |
| `Opportunitiestimes.distinctStages` | contagem de valores distintos | Total de etapas distintas com registros de tempo |
| `Opportunitiestimes.totalTime` | soma | Tempo total em segundos |
| `Opportunitiestimes.avgTime` | média | Tempo médio por registro (segundos) |
| `Opportunitiestimes.minTime` | mínimo | Menor tempo registrado (segundos) |
| `Opportunitiestimes.maxTime` | máximo | Maior tempo registrado (segundos) |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Opportunitiestimes.id` oculta no editor | número | — |
| `Opportunitiestimes.fkOpportunity` | número | ID da oportunidade |
| `Opportunitiestimes.fkStage` | número | ID da etapa onde o tempo foi registrado |
| `Opportunitiestimes.time` | número | Tempo em segundos nesta etapa |
| `Opportunitiestimes.timeInMinutes` | número | Tempo em minutos nesta etapa |
| `Opportunitiestimes.timeInHours` | número | Tempo em horas nesta etapa |
| `Opportunitiestimes.timeInDays` | número | Tempo em dias nesta etapa |
| `Opportunitiestimes.lastbisync` | data/hora | Última sincronização de BI |

### OpportunityDeltaActor

**Delta de Valor -> Responsavel pela Saida** — 21 medidas e 71 dimensões.

Usuario que provocou a saida da etapa em que a variacao de valor foi medida. Vazio quando a saida foi feita pelo sistema ou por uma automacao. Permite descobrir com quem o faturamento esta sendo perdido.

| Medida | Agregação | O que representa |
|---|---|---|
| `OpportunityDeltaActor.count` | contagem de registros | Total de usuários ativos |
| `OpportunityDeltaActor.countActive` | contagem de registros | Usuários ativos |
| `OpportunityDeltaActor.countInactive` | contagem de registros | Usuários inativos |
| `OpportunityDeltaActor.countAdmins` | contagem de registros | Administradores |
| `OpportunityDeltaActor.countSupervisors` | contagem de registros | Supervisores, incluindo agentes com permissão |
| `OpportunityDeltaActor.countAgents` | contagem de registros | Agentes |
| `OpportunityDeltaActor.countLocked` | contagem de registros | Usuários bloqueados |
| `OpportunityDeltaActor.avgChatsToday` | média | Média de chats por usuário hoje |
| `OpportunityDeltaActor.totalChatsToday` | soma | Total de chats hoje |
| `OpportunityDeltaActor.avgCallsToday` | média | Média de chamadas por usuário hoje |
| `OpportunityDeltaActor.totalCallsToday` | soma | Total de chamadas hoje |
| `OpportunityDeltaActor.avgMaxChats` | média | Média de limite de chats simultâneos |
| `OpportunityDeltaActor.countWithWeakPassword` | contagem de registros | Usuários com senha fraca |
| `OpportunityDeltaActor.countWith2FA` | contagem de registros | Usuários com autenticação de 2 fatores |
| `OpportunityDeltaActor.avgChatTMA` | média | Tempo médio de atendimento de chat (total) em segundos |
| `OpportunityDeltaActor.avgChatTMAA` | média | Tempo médio de atendimento de chat (atribuído) em segundos |
| `OpportunityDeltaActor.avgChatTMPR` | média | Tempo médio de primeira resposta de chat (total) em segundos |
| `OpportunityDeltaActor.avgChatTMPRA` | média | Tempo médio de primeira resposta de chat (atribuído) em segundos |
| `OpportunityDeltaActor.avgCallTMA` | média | Tempo médio de atendimento de chamadas em segundos |
| `OpportunityDeltaActor.countWithAutoLogin` | contagem de registros | Usuários com auto-login habilitado |
| `OpportunityDeltaActor.countWithAllContactsGroups` | contagem de registros | Usuários com acesso a todos os grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `OpportunityDeltaActor.id` oculta no editor | número | — |
| `OpportunityDeltaActor.username` | texto | Nome de usuário |
| `OpportunityDeltaActor.fullname` | texto | Nome completo |
| `OpportunityDeltaActor.type` | número | Tipo (0-Admin, 1-Supervisor, 2-Agente) |
| `OpportunityDeltaActor.locked` | número | Bloqueado (0-Não, 1-Sim) |
| `OpportunityDeltaActor.sipuser` | texto | Usuário SIP |
| `OpportunityDeltaActor.maxchats` | número | Máximo de chats simultâneos |
| `OpportunityDeltaActor.chatenabled` | número | Chat habilitado |
| `OpportunityDeltaActor.tasksenabled` | número | Tarefas habilitadas |
| `OpportunityDeltaActor.tasksmonitor` | número | Monitor de tarefas habilitado |
| `OpportunityDeltaActor.enablesoftphone` | número | Softphone habilitado |
| `OpportunityDeltaActor.enabletwofa` | número | 2FA habilitado |
| `OpportunityDeltaActor.autologin` | número | Auto-login habilitado (0-Não, 1-Sim) |
| `OpportunityDeltaActor.allcontactsgroups` | número | Acesso a todos os grupos de contatos (0-Não, 1-Sim) |
| `OpportunityDeltaActor.contactsgroups` | texto | Array JSON de IDs de grupos de contatos |
| `OpportunityDeltaActor.tags` | texto | Array JSON de strings com filtros/tags |
| `OpportunityDeltaActor.hasTag` | sim/não | Verifica se o item possui a etiqueta cujo ID foi especificado |
| `OpportunityDeltaActor.hasContactGroups` | sim/não | Verifica se o item possui o grupo de contatos cujo ID foi especificado |
| `OpportunityDeltaActor.hasAnyContactGroups` | número | Verifica se usuário tem algum grupo de contato |
| `OpportunityDeltaActor.hasAnyTags` | número | Verifica se usuário tem alguma tag |
| `OpportunityDeltaActor.contactGroupsCount` | número | Quantidade de grupos de contatos do usuário |
| `OpportunityDeltaActor.tagsCount` | número | Quantidade de tags do usuário |
| `OpportunityDeltaActor.chattma` | número | TMA de chat - tempo total (segundos) |
| `OpportunityDeltaActor.chattmaa` | número | TMA de chat - tempo atribuído (segundos) |
| `OpportunityDeltaActor.chattmpr` | número | TMPR de chat - tempo total (segundos) |
| `OpportunityDeltaActor.chattmpra` | número | TMPR de chat - tempo atribuído (segundos) |
| `OpportunityDeltaActor.calltma` | número | TMA de chamadas (segundos) |
| `OpportunityDeltaActor.canaccessabandoned` | número | Pode acessar abandonados |
| `OpportunityDeltaActor.cancreatecampaigns` | número | Pode criar campanhas |
| `OpportunityDeltaActor.candropqueuecall` | número | Pode derrubar chamada da fila |
| `OpportunityDeltaActor.canrequestaisummary` | número | Pode solicitar resumo IA |
| `OpportunityDeltaActor.canseechatssummary` | número | Pode ver resumo de chats |
| `OpportunityDeltaActor.canchangeexten` | número | Pode trocar ramal |
| `OpportunityDeltaActor.canreopenchat` | número | Pode reabrir chat próprio |
| `OpportunityDeltaActor.canreopenotherschat` | número | Pode reabrir chat de outros |
| `OpportunityDeltaActor.canuseinternalchat` | número | Pode usar chat interno |
| `OpportunityDeltaActor.canopennewchat` | número | Pode abrir novo chat |
| `OpportunityDeltaActor.candownloadchat` | número | Pode baixar histórico de chat |
| `OpportunityDeltaActor.canexportchat` | número | Pode exportar chat |
| `OpportunityDeltaActor.canaccesschatgroups` | número | Pode acessar grupos de chat |
| `OpportunityDeltaActor.canreadhistorymessages` | número | Pode ler mensagens históricas |
| `OpportunityDeltaActor.limitpulledchats` | número | Limitar chats puxados |
| `OpportunityDeltaActor.ignorelimitsforblockedchats` | número | Ignorar limites para chats bloqueados |
| `OpportunityDeltaActor.keeponline` | número | Manter online |
| `OpportunityDeltaActor.cancreatetasksforeveryone` | número | Pode criar tarefas para qualquer um |
| `OpportunityDeltaActor.canchangepreferredagents` | número | Pode alterar agentes preferenciais |
| `OpportunityDeltaActor.forcesurvey` | número | Forçar pesquisa |
| `OpportunityDeltaActor.caneditgallery` | número | Pode editar galeria |
| `OpportunityDeltaActor.caneditfaq` | número | Pode editar FAQ |
| `OpportunityDeltaActor.caneditnews` | número | Pode editar notícias |
| `OpportunityDeltaActor.caneditcatalog` | número | Pode editar catálogo |
| `OpportunityDeltaActor.caneditextensions` | número | Pode editar extensões |
| `OpportunityDeltaActor.showscoreondashboard` | número | Mostrar score no dashboard |
| `OpportunityDeltaActor.locklogout` | número | Bloquear logout |
| `OpportunityDeltaActor.pullincludesonwaitinglist` | número | Puxar incluindo lista de espera |
| `OpportunityDeltaActor.canchoosechattopull` | número | Pode escolher chat para puxar |
| `OpportunityDeltaActor.canusecopilot` | número | Pode usar copiloto IA |
| `OpportunityDeltaActor.allowcopilotscheduler` | número | Permitir agendamento de copiloto |
| `OpportunityDeltaActor.enablesupfunctions` | número | Funções de supervisor habilitadas |
| `OpportunityDeltaActor.passworddate` | data/hora | Data da última alteração de senha |
| `OpportunityDeltaActor.createdAt` | data/hora | Data de criação |
| `OpportunityDeltaActor.updatedAt` | data/hora | Data de atualização |
| `OpportunityDeltaActor.wanumber` | texto | Número WhatsApp |
| `OpportunityDeltaActor.waid` | texto | WhatsApp ID |
| `OpportunityDeltaActor.fk_visualgroup` | número | ID do grupo visual |
| `OpportunityDeltaActor.preferredqueue` | número | ID da fila preferencial |
| `OpportunityDeltaActor.chatsrespondedtoday` | número | Chats respondidos hoje |
| `OpportunityDeltaActor.aisummarycounts` | número | Contagem de resumos IA |
| `OpportunityDeltaActor.aisuggestionscount` | número | Contagem de sugestões IA |
| `OpportunityDeltaActor.copilotqueue` | número | Fila do copiloto |
| `OpportunityDeltaActor.lastcounterreset` | número | Último reset dos contadores (timestamp) |

### OpportunityDeltaFromStage

**Variacao de Valor -> Etapa de Origem** — 7 medidas e 16 dimensões.

Etapa de onde a oportunidade tinha vindo ao entrar na etapa em que a variacao de valor foi medida. Permite analisar se a perda de faturamento depende do caminho percorrido no funil.

| Medida | Agregação | O que representa |
|---|---|---|
| `OpportunityDeltaFromStage.count` | contagem de registros | Total de estágios |
| `OpportunityDeltaFromStage.countCanCreate` | contagem de registros | Estágios onde pode criar oportunidade |
| `OpportunityDeltaFromStage.countCanWin` | contagem de registros | Estágios de vitória |
| `OpportunityDeltaFromStage.countWithStagnationAlert` | contagem de registros | Estágios com alerta de estagnação |
| `OpportunityDeltaFromStage.countWithEnterAutomation` | contagem de registros | Estágios com automação de entrada |
| `OpportunityDeltaFromStage.countWithLeaveAutomation` | contagem de registros | Estágios com automação de saída |
| `OpportunityDeltaFromStage.countWithStagnationAutomation` | contagem de registros | Estágios com automação de estagnação |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `OpportunityDeltaFromStage.id` oculta no editor | número | — |
| `OpportunityDeltaFromStage.name` | texto | Nome do estágio |
| `OpportunityDeltaFromStage.description` | texto | Descrição |
| `OpportunityDeltaFromStage.color` | texto | Cor do estágio |
| `OpportunityDeltaFromStage.winprobability` | número | Probabilidade de vitória (%) padrão |
| `OpportunityDeltaFromStage.cancreate` | número | Pode criar oportunidade |
| `OpportunityDeltaFromStage.canwin` | número | Pode ganhar oportunidade |
| `OpportunityDeltaFromStage.stagnationalert` | número | Alerta de estagnação (dias) |
| `OpportunityDeltaFromStage.enterautomation` | número | ID da Automação de entrada |
| `OpportunityDeltaFromStage.leaveautomation` | número | ID da Automação de saída |
| `OpportunityDeltaFromStage.stagnationautomation` | número | ID da Automação de estagnação |
| `OpportunityDeltaFromStage.createdAt` | data/hora | Data de criação |
| `OpportunityDeltaFromStage.updatedAt` | data/hora | Data de atualização |
| `OpportunityDeltaFromStage.fk_pipeline` | número | ID do pipeline |
| `OpportunityDeltaFromStage.intid` | número | ID interno |
| `OpportunityDeltaFromStage.requiredforms` | texto | Formulários obrigatórios (JSON) |

### OpportunityDeltaToStage

**Variacao de Valor -> Etapa de Destino** — 7 medidas e 16 dimensões.

Etapa para onde a oportunidade foi ao sair da etapa em que a variacao de valor foi medida. Fica vazia quando a saida foi por ganho ou perda da oportunidade.

| Medida | Agregação | O que representa |
|---|---|---|
| `OpportunityDeltaToStage.count` | contagem de registros | Total de estágios |
| `OpportunityDeltaToStage.countCanCreate` | contagem de registros | Estágios onde pode criar oportunidade |
| `OpportunityDeltaToStage.countCanWin` | contagem de registros | Estágios de vitória |
| `OpportunityDeltaToStage.countWithStagnationAlert` | contagem de registros | Estágios com alerta de estagnação |
| `OpportunityDeltaToStage.countWithEnterAutomation` | contagem de registros | Estágios com automação de entrada |
| `OpportunityDeltaToStage.countWithLeaveAutomation` | contagem de registros | Estágios com automação de saída |
| `OpportunityDeltaToStage.countWithStagnationAutomation` | contagem de registros | Estágios com automação de estagnação |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `OpportunityDeltaToStage.id` oculta no editor | número | — |
| `OpportunityDeltaToStage.name` | texto | Nome do estágio |
| `OpportunityDeltaToStage.description` | texto | Descrição |
| `OpportunityDeltaToStage.color` | texto | Cor do estágio |
| `OpportunityDeltaToStage.winprobability` | número | Probabilidade de vitória (%) padrão |
| `OpportunityDeltaToStage.cancreate` | número | Pode criar oportunidade |
| `OpportunityDeltaToStage.canwin` | número | Pode ganhar oportunidade |
| `OpportunityDeltaToStage.stagnationalert` | número | Alerta de estagnação (dias) |
| `OpportunityDeltaToStage.enterautomation` | número | ID da Automação de entrada |
| `OpportunityDeltaToStage.leaveautomation` | número | ID da Automação de saída |
| `OpportunityDeltaToStage.stagnationautomation` | número | ID da Automação de estagnação |
| `OpportunityDeltaToStage.createdAt` | data/hora | Data de criação |
| `OpportunityDeltaToStage.updatedAt` | data/hora | Data de atualização |
| `OpportunityDeltaToStage.fk_pipeline` | número | ID do pipeline |
| `OpportunityDeltaToStage.intid` | número | ID interno |
| `OpportunityDeltaToStage.requiredforms` | texto | Formulários obrigatórios (JSON) |

### OpportunityFileProduct

**Anexos da Oportunidade -> Produto** — 22 medidas e 58 dimensões.

Produto do carrinho a que o anexo se refere, como a receita de um medicamento. Fica vazio quando o anexo pertence ao carrinho ou a oportunidade como um todo.

| Medida | Agregação | O que representa |
|---|---|---|
| `OpportunityFileProduct.count` | contagem de registros | Total de produtos |
| `OpportunityFileProduct.countAvailable` | contagem de registros | Produtos disponíveis |
| `OpportunityFileProduct.countUnavailable` | contagem de registros | Produtos indisponíveis |
| `OpportunityFileProduct.countHiddenFromClients` | contagem de registros | Produtos ocultos de clientes |
| `OpportunityFileProduct.countWithRecurrentValue` | contagem de registros | Produtos com valor recorrente |
| `OpportunityFileProduct.countAIIndexed` | contagem de registros | Produtos indexados para IA |
| `OpportunityFileProduct.totalValue` | soma | LEGADO — valor total em CENTAVOS (a coluna é gravada como inteiro x100). Use totalValueDecimal para exibir na unidade monetária. |
| `OpportunityFileProduct.totalValueDecimal` | soma | Valor total dos produtos, já na unidade monetária (convertido dos centavos gravados no banco). |
| `OpportunityFileProduct.totalRecurrentValue` | soma | LEGADO — valor recorrente total em CENTAVOS (a coluna é gravada como inteiro x100). Use totalRecurrentValueDecimal para exibir na unidade monetária. |
| `OpportunityFileProduct.totalRecurrentValueDecimal` | soma | Valor recorrente total dos produtos, já na unidade monetária (convertido dos centavos gravados no banco). |
| `OpportunityFileProduct.avgValue` | média | LEGADO — valor médio em CENTAVOS (a coluna é gravada como inteiro x100). Use avgValueDecimal para exibir na unidade monetária. |
| `OpportunityFileProduct.avgValueDecimal` | média | Valor médio dos produtos, já na unidade monetária (convertido dos centavos gravados no banco). |
| `OpportunityFileProduct.avgRecurrentValue` | média | LEGADO — valor recorrente médio em CENTAVOS (a coluna é gravada como inteiro x100). Use avgRecurrentValueDecimal para exibir na unidade monetária. |
| `OpportunityFileProduct.avgRecurrentValueDecimal` | média | Valor recorrente médio dos produtos, já na unidade monetária (convertido dos centavos gravados no banco). |
| `OpportunityFileProduct.avgCommission` | média | LEGADO — comissão média com o percentual multiplicado por 100 (5% é gravado como 500). Use avgCommissionDecimal para obter o percentual real. |
| `OpportunityFileProduct.avgCommissionDecimal` | média | Comissão média em pontos percentuais reais (ex.: 5 significa 5%), convertida do inteiro x100 gravado no banco. Atenção: o formatador "Porcentagem" do widget espera fração (0,1 = 10%) e multiplica por 100, então aplicá-lo aqui exibiria 1000%; use "Número" ou o template personalizado "{0}%". |
| `OpportunityFileProduct.avgMaxDiscount` | média | LEGADO — desconto máximo médio com o percentual multiplicado por 100 (10% é gravado como 1000). Use avgMaxDiscountDecimal para obter o percentual real. |
| `OpportunityFileProduct.avgMaxDiscountDecimal` | média | Desconto máximo médio em pontos percentuais reais (ex.: 10 significa 10%), convertido do inteiro x100 gravado no banco. Atenção: o formatador "Porcentagem" do widget espera fração (0,1 = 10%) e multiplica por 100, então aplicá-lo aqui exibiria 1000%; use "Número" ou o template personalizado "{0}%". |
| `OpportunityFileProduct.minValue` | mínimo | LEGADO — menor valor de produto em CENTAVOS (a coluna é gravada como inteiro x100). Use minValueDecimal para exibir na unidade monetária. |
| `OpportunityFileProduct.minValueDecimal` | mínimo | Menor valor de produto, já na unidade monetária (convertido dos centavos gravados no banco). |
| `OpportunityFileProduct.maxValue` | máximo | LEGADO — maior valor de produto em CENTAVOS (a coluna é gravada como inteiro x100). Use maxValueDecimal para exibir na unidade monetária. |
| `OpportunityFileProduct.maxValueDecimal` | máximo | Maior valor de produto, já na unidade monetária (convertido dos centavos gravados no banco). |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `OpportunityFileProduct.id` oculta no editor | número | — |
| `OpportunityFileProduct.name` | texto | Nome do produto |
| `OpportunityFileProduct.description` | texto | Descrição |
| `OpportunityFileProduct.url` | texto | URL do produto |
| `OpportunityFileProduct.internalcode` | texto | Código interno |
| `OpportunityFileProduct.gtin` | texto | GTIN (código de barras) |
| `OpportunityFileProduct.value` | número | LEGADO — valor do produto em CENTAVOS (inteiro x100). Use valueDecimal para exibir na unidade monetária. |
| `OpportunityFileProduct.valueDecimal` | número | Valor do produto, já na unidade monetária (convertido dos centavos gravados no banco). |
| `OpportunityFileProduct.recurrentvalue` | número | LEGADO — valor recorrente em CENTAVOS (inteiro x100). Use recurrentvalueDecimal para exibir na unidade monetária. |
| `OpportunityFileProduct.recurrentvalueDecimal` | número | Valor recorrente do produto, já na unidade monetária (convertido dos centavos gravados no banco). |
| `OpportunityFileProduct.available` | número | Disponível (0-Não, 1-Sim) |
| `OpportunityFileProduct.availableName` | texto | Status de disponibilidade |
| `OpportunityFileProduct.hiddenfromclients` | número | Oculto de clientes (0-Não, 1-Sim) |
| `OpportunityFileProduct.maxdiscount` | número | LEGADO — desconto máximo permitido com o percentual multiplicado por 100 (10% é gravado como 1000). Use maxdiscountDecimal para obter o percentual real. |
| `OpportunityFileProduct.maxdiscountDecimal` | número | Desconto máximo permitido em pontos percentuais reais (ex.: 10 significa 10%), convertido do inteiro x100 gravado no banco. Atenção: o formatador "Porcentagem" do widget espera fração (0,1 = 10%) e multiplica por 100, então aplicá-lo aqui exibiria 1000%; use "Número" ou o template personalizado "{0}%". |
| `OpportunityFileProduct.maxrecurrentdiscount` | número | LEGADO — desconto recorrente máximo com o percentual multiplicado por 100 (10% é gravado como 1000). Use maxrecurrentdiscountDecimal para obter o percentual real. |
| `OpportunityFileProduct.maxrecurrentdiscountDecimal` | número | Desconto recorrente máximo em pontos percentuais reais (ex.: 10 significa 10%), convertido do inteiro x100 gravado no banco. Atenção: o formatador "Porcentagem" do widget espera fração (0,1 = 10%) e multiplica por 100, então aplicá-lo aqui exibiria 1000%; use "Número" ou o template personalizado "{0}%". |
| `OpportunityFileProduct.commission` | número | LEGADO — comissão com o percentual multiplicado por 100 (5% é gravado como 500). Use commissionDecimal para obter o percentual real. |
| `OpportunityFileProduct.commissionDecimal` | número | Comissão em pontos percentuais reais (ex.: 5 significa 5%), convertida do inteiro x100 gravado no banco. Atenção: o formatador "Porcentagem" do widget espera fração (0,1 = 10%) e multiplica por 100, então aplicá-lo aqui exibiria 1000%; use "Número" ou o template personalizado "{0}%". |
| `OpportunityFileProduct.measurementunit` | texto | Unidade de medida |
| `OpportunityFileProduct.aiindexed` | número | Estado da indexação para a busca dos assistentes de IA (0-Pendente, 1-Indexado, 2-Erro, 3-Sem chave de IA, 4-Não indexável) |
| `OpportunityFileProduct.category` | texto | Categoria do produto |
| `OpportunityFileProduct.color` | texto | Cor |
| `OpportunityFileProduct.material` | texto | Material |
| `OpportunityFileProduct.itemgroupid` | texto | Código que agrupa as variações do mesmo produto (grade de tamanho/cor) |
| `OpportunityFileProduct.qty` | número | Quantidade em estoque |
| `OpportunityFileProduct.destaque` | número | Item destacado na vitrine do WebChat V2 (0-Não, 1-Sim) |
| `OpportunityFileProduct.external` | número | Produto vindo de feed externo (0-Não, 1-Sim) |
| `OpportunityFileProduct.lastexternalupdate` | data/hora | Última atualização vinda do feed externo |
| `OpportunityFileProduct.ismedicine` | número | É medicamento (0-Não, 1-Sim) |
| `OpportunityFileProduct.prescriptiononly` | número | Venda sob prescrição médica (0-Não, 1-Sim) |
| `OpportunityFileProduct.requiresprescription` | número | Exige receita na venda (0-Não, 1-Sim) |
| `OpportunityFileProduct.msregistry` | texto | Registro no Ministério da Saúde/ANVISA |
| `OpportunityFileProduct.activeingredient` | texto | Princípio ativo |
| `OpportunityFileProduct.alternativename` | texto | Nome alternativo/comercial do produto |
| `OpportunityFileProduct.offertext` | texto | Texto de oferta/campanha exibido nos cards do produto (ex.: "Leve 3 pague 2") |
| `OpportunityFileProduct.alternativeproducts` | texto | Códigos internos dos produtos que substituem este de forma direta e equivalente, separados por vírgula |
| `OpportunityFileProduct.addtoqueues` | número | Adicionar a filas ao ser vendido |
| `OpportunityFileProduct.createdby` | número | ID do usuário criador |
| `OpportunityFileProduct.valueRange` | texto | LEGADO — as faixas comparam o valor em CENTAVOS contra limites escritos como se fossem reais, então um produto de R$ 50,00 (value = 5000) cai em "R$ 1000-5000". Use valueRangeDecimal. |
| `OpportunityFileProduct.valueRangeDecimal` | texto | Faixa de valor do produto, calculada sobre o valor já convertido para a unidade monetária. |
| `OpportunityFileProduct.productType` | texto | Tipo de produto (Único ou Recorrente) |
| `OpportunityFileProduct.createdAt` | data/hora | Data de criação |
| `OpportunityFileProduct.updatedAt` | data/hora | Data de atualização |
| `OpportunityFileProduct.queuedata` | texto | Dados de fila (JSON) |
| `OpportunityFileProduct.associatedforms` | texto | Formulários associados (JSON) |
| `OpportunityFileProduct.currency` | texto | Código de moeda ISO 4217 (3 letras) |
| `OpportunityFileProduct.condition` | texto | Condição do produto (new, refurbished, used) |
| `OpportunityFileProduct.brand` | texto | Marca do produto |
| `OpportunityFileProduct.saleprice` | número | LEGADO — preço de venda/promocional em CENTAVOS (inteiro x100). Use salepriceDecimal para exibir na unidade monetária. |
| `OpportunityFileProduct.salepriceDecimal` | número | Preço de venda/promocional, já na unidade monetária (convertido dos centavos gravados no banco). |
| `OpportunityFileProduct.status` | texto | Status do produto (active, archived) |
| `OpportunityFileProduct.gender` | texto | Gênero (female, male, unisex) |
| `OpportunityFileProduct.size` | texto | Tamanho do produto |
| `OpportunityFileProduct.agegroup` | texto | Faixa etária (adult, all ages, teen, kids, toddler, infant, newborn) |
| `OpportunityFileProduct.mpn` | texto | Número de peça do fabricante (MPN) |
| `OpportunityFileProduct.onSale` | texto | Indica se o produto está em promoção |
| `OpportunityFileProduct.discountPercentage` | número | Porcentagem de desconto do preço promocional |

### OpportunityResponsible

**Oportunidades -> Responsável** — 21 medidas e 71 dimensões.

Usuario designado como responsavel principal pela oportunidade de venda. Este usuario e o dono da oportunidade e responsavel por avanca-la no funil.

| Medida | Agregação | O que representa |
|---|---|---|
| `OpportunityResponsible.count` | contagem de registros | Total de usuários ativos |
| `OpportunityResponsible.countActive` | contagem de registros | Usuários ativos |
| `OpportunityResponsible.countInactive` | contagem de registros | Usuários inativos |
| `OpportunityResponsible.countAdmins` | contagem de registros | Administradores |
| `OpportunityResponsible.countSupervisors` | contagem de registros | Supervisores, incluindo agentes com permissão |
| `OpportunityResponsible.countAgents` | contagem de registros | Agentes |
| `OpportunityResponsible.countLocked` | contagem de registros | Usuários bloqueados |
| `OpportunityResponsible.avgChatsToday` | média | Média de chats por usuário hoje |
| `OpportunityResponsible.totalChatsToday` | soma | Total de chats hoje |
| `OpportunityResponsible.avgCallsToday` | média | Média de chamadas por usuário hoje |
| `OpportunityResponsible.totalCallsToday` | soma | Total de chamadas hoje |
| `OpportunityResponsible.avgMaxChats` | média | Média de limite de chats simultâneos |
| `OpportunityResponsible.countWithWeakPassword` | contagem de registros | Usuários com senha fraca |
| `OpportunityResponsible.countWith2FA` | contagem de registros | Usuários com autenticação de 2 fatores |
| `OpportunityResponsible.avgChatTMA` | média | Tempo médio de atendimento de chat (total) em segundos |
| `OpportunityResponsible.avgChatTMAA` | média | Tempo médio de atendimento de chat (atribuído) em segundos |
| `OpportunityResponsible.avgChatTMPR` | média | Tempo médio de primeira resposta de chat (total) em segundos |
| `OpportunityResponsible.avgChatTMPRA` | média | Tempo médio de primeira resposta de chat (atribuído) em segundos |
| `OpportunityResponsible.avgCallTMA` | média | Tempo médio de atendimento de chamadas em segundos |
| `OpportunityResponsible.countWithAutoLogin` | contagem de registros | Usuários com auto-login habilitado |
| `OpportunityResponsible.countWithAllContactsGroups` | contagem de registros | Usuários com acesso a todos os grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `OpportunityResponsible.id` oculta no editor | número | — |
| `OpportunityResponsible.username` | texto | Nome de usuário |
| `OpportunityResponsible.fullname` | texto | Nome completo |
| `OpportunityResponsible.type` | número | Tipo (0-Admin, 1-Supervisor, 2-Agente) |
| `OpportunityResponsible.locked` | número | Bloqueado (0-Não, 1-Sim) |
| `OpportunityResponsible.sipuser` | texto | Usuário SIP |
| `OpportunityResponsible.maxchats` | número | Máximo de chats simultâneos |
| `OpportunityResponsible.chatenabled` | número | Chat habilitado |
| `OpportunityResponsible.tasksenabled` | número | Tarefas habilitadas |
| `OpportunityResponsible.tasksmonitor` | número | Monitor de tarefas habilitado |
| `OpportunityResponsible.enablesoftphone` | número | Softphone habilitado |
| `OpportunityResponsible.enabletwofa` | número | 2FA habilitado |
| `OpportunityResponsible.autologin` | número | Auto-login habilitado (0-Não, 1-Sim) |
| `OpportunityResponsible.allcontactsgroups` | número | Acesso a todos os grupos de contatos (0-Não, 1-Sim) |
| `OpportunityResponsible.contactsgroups` | texto | Array JSON de IDs de grupos de contatos |
| `OpportunityResponsible.tags` | texto | Array JSON de strings com filtros/tags |
| `OpportunityResponsible.hasTag` | sim/não | Verifica se o item possui a etiqueta cujo ID foi especificado |
| `OpportunityResponsible.hasContactGroups` | sim/não | Verifica se o item possui o grupo de contatos cujo ID foi especificado |
| `OpportunityResponsible.hasAnyContactGroups` | número | Verifica se usuário tem algum grupo de contato |
| `OpportunityResponsible.hasAnyTags` | número | Verifica se usuário tem alguma tag |
| `OpportunityResponsible.contactGroupsCount` | número | Quantidade de grupos de contatos do usuário |
| `OpportunityResponsible.tagsCount` | número | Quantidade de tags do usuário |
| `OpportunityResponsible.chattma` | número | TMA de chat - tempo total (segundos) |
| `OpportunityResponsible.chattmaa` | número | TMA de chat - tempo atribuído (segundos) |
| `OpportunityResponsible.chattmpr` | número | TMPR de chat - tempo total (segundos) |
| `OpportunityResponsible.chattmpra` | número | TMPR de chat - tempo atribuído (segundos) |
| `OpportunityResponsible.calltma` | número | TMA de chamadas (segundos) |
| `OpportunityResponsible.canaccessabandoned` | número | Pode acessar abandonados |
| `OpportunityResponsible.cancreatecampaigns` | número | Pode criar campanhas |
| `OpportunityResponsible.candropqueuecall` | número | Pode derrubar chamada da fila |
| `OpportunityResponsible.canrequestaisummary` | número | Pode solicitar resumo IA |
| `OpportunityResponsible.canseechatssummary` | número | Pode ver resumo de chats |
| `OpportunityResponsible.canchangeexten` | número | Pode trocar ramal |
| `OpportunityResponsible.canreopenchat` | número | Pode reabrir chat próprio |
| `OpportunityResponsible.canreopenotherschat` | número | Pode reabrir chat de outros |
| `OpportunityResponsible.canuseinternalchat` | número | Pode usar chat interno |
| `OpportunityResponsible.canopennewchat` | número | Pode abrir novo chat |
| `OpportunityResponsible.candownloadchat` | número | Pode baixar histórico de chat |
| `OpportunityResponsible.canexportchat` | número | Pode exportar chat |
| `OpportunityResponsible.canaccesschatgroups` | número | Pode acessar grupos de chat |
| `OpportunityResponsible.canreadhistorymessages` | número | Pode ler mensagens históricas |
| `OpportunityResponsible.limitpulledchats` | número | Limitar chats puxados |
| `OpportunityResponsible.ignorelimitsforblockedchats` | número | Ignorar limites para chats bloqueados |
| `OpportunityResponsible.keeponline` | número | Manter online |
| `OpportunityResponsible.cancreatetasksforeveryone` | número | Pode criar tarefas para qualquer um |
| `OpportunityResponsible.canchangepreferredagents` | número | Pode alterar agentes preferenciais |
| `OpportunityResponsible.forcesurvey` | número | Forçar pesquisa |
| `OpportunityResponsible.caneditgallery` | número | Pode editar galeria |
| `OpportunityResponsible.caneditfaq` | número | Pode editar FAQ |
| `OpportunityResponsible.caneditnews` | número | Pode editar notícias |
| `OpportunityResponsible.caneditcatalog` | número | Pode editar catálogo |
| `OpportunityResponsible.caneditextensions` | número | Pode editar extensões |
| `OpportunityResponsible.showscoreondashboard` | número | Mostrar score no dashboard |
| `OpportunityResponsible.locklogout` | número | Bloquear logout |
| `OpportunityResponsible.pullincludesonwaitinglist` | número | Puxar incluindo lista de espera |
| `OpportunityResponsible.canchoosechattopull` | número | Pode escolher chat para puxar |
| `OpportunityResponsible.canusecopilot` | número | Pode usar copiloto IA |
| `OpportunityResponsible.allowcopilotscheduler` | número | Permitir agendamento de copiloto |
| `OpportunityResponsible.enablesupfunctions` | número | Funções de supervisor habilitadas |
| `OpportunityResponsible.passworddate` | data/hora | Data da última alteração de senha |
| `OpportunityResponsible.createdAt` | data/hora | Data de criação |
| `OpportunityResponsible.updatedAt` | data/hora | Data de atualização |
| `OpportunityResponsible.wanumber` | texto | Número WhatsApp |
| `OpportunityResponsible.waid` | texto | WhatsApp ID |
| `OpportunityResponsible.fk_visualgroup` | número | ID do grupo visual |
| `OpportunityResponsible.preferredqueue` | número | ID da fila preferencial |
| `OpportunityResponsible.chatsrespondedtoday` | número | Chats respondidos hoje |
| `OpportunityResponsible.aisummarycounts` | número | Contagem de resumos IA |
| `OpportunityResponsible.aisuggestionscount` | número | Contagem de sugestões IA |
| `OpportunityResponsible.copilotqueue` | número | Fila do copiloto |
| `OpportunityResponsible.lastcounterreset` | número | Último reset dos contadores (timestamp) |

### OpportunityStageOrigin

**Oportunidades -> Etapa de Origem** — 7 medidas e 16 dimensões.

Etapa de onde a oportunidade veio ao entrar na etapa em que esta agora. Fica vazia quando a oportunidade nasceu na etapa atual e nunca se moveu. Permite analisar a variacao de valor em aberto pelo caminho percorrido no funil.

| Medida | Agregação | O que representa |
|---|---|---|
| `OpportunityStageOrigin.count` | contagem de registros | Total de estágios |
| `OpportunityStageOrigin.countCanCreate` | contagem de registros | Estágios onde pode criar oportunidade |
| `OpportunityStageOrigin.countCanWin` | contagem de registros | Estágios de vitória |
| `OpportunityStageOrigin.countWithStagnationAlert` | contagem de registros | Estágios com alerta de estagnação |
| `OpportunityStageOrigin.countWithEnterAutomation` | contagem de registros | Estágios com automação de entrada |
| `OpportunityStageOrigin.countWithLeaveAutomation` | contagem de registros | Estágios com automação de saída |
| `OpportunityStageOrigin.countWithStagnationAutomation` | contagem de registros | Estágios com automação de estagnação |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `OpportunityStageOrigin.id` oculta no editor | número | — |
| `OpportunityStageOrigin.name` | texto | Nome do estágio |
| `OpportunityStageOrigin.description` | texto | Descrição |
| `OpportunityStageOrigin.color` | texto | Cor do estágio |
| `OpportunityStageOrigin.winprobability` | número | Probabilidade de vitória (%) padrão |
| `OpportunityStageOrigin.cancreate` | número | Pode criar oportunidade |
| `OpportunityStageOrigin.canwin` | número | Pode ganhar oportunidade |
| `OpportunityStageOrigin.stagnationalert` | número | Alerta de estagnação (dias) |
| `OpportunityStageOrigin.enterautomation` | número | ID da Automação de entrada |
| `OpportunityStageOrigin.leaveautomation` | número | ID da Automação de saída |
| `OpportunityStageOrigin.stagnationautomation` | número | ID da Automação de estagnação |
| `OpportunityStageOrigin.createdAt` | data/hora | Data de criação |
| `OpportunityStageOrigin.updatedAt` | data/hora | Data de atualização |
| `OpportunityStageOrigin.fk_pipeline` | número | ID do pipeline |
| `OpportunityStageOrigin.intid` | número | ID interno |
| `OpportunityStageOrigin.requiredforms` | texto | Formulários obrigatórios (JSON) |

### OpportunityTimePipeline

**Pipeline do Tempo Registrado** — 7 medidas e 22 dimensões.

Pipeline ao qual pertence o estagio onde o tempo de permanencia foi registrado. Permite filtrar e agrupar tempos por pipeline.

| Medida | Agregação | O que representa |
|---|---|---|
| `OpportunityTimePipeline.count` | contagem de registros | Total de pipelines |
| `OpportunityTimePipeline.countCRM` | contagem de registros | Pipelines de CRM |
| `OpportunityTimePipeline.countTicket` | contagem de registros | Pipelines de Ticket |
| `OpportunityTimePipeline.countWithWinAutomation` | contagem de registros | Pipelines com automação de vitória |
| `OpportunityTimePipeline.countWithLoseAutomation` | contagem de registros | Pipelines com automação de perda |
| `OpportunityTimePipeline.avgMaxDaysOnPipeline` | média | Média de dias máximos no pipeline |
| `OpportunityTimePipeline.countWithDeltaMonitoring` | contagem de registros | Funis com o monitoramento de variação de valor por etapa ligado. É neles, e só neles, que o cubo "Variacao de Valor por Etapa" tem dados — use esta medida para saber a cobertura antes de concluir que não houve variação. |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `OpportunityTimePipeline.id` oculta no editor | número | — |
| `OpportunityTimePipeline.name` | texto | Nome do pipeline |
| `OpportunityTimePipeline.description` | texto | Descrição |
| `OpportunityTimePipeline.type` | número | Tipo (0-CRM, 1-Ticket) |
| `OpportunityTimePipeline.visibility` | número | Visibilidade |
| `OpportunityTimePipeline.maxdaysonpipeline` | número | Máximo de dias no pipeline |
| `OpportunityTimePipeline.winautomation` | número | Automação de vitória |
| `OpportunityTimePipeline.loseautomation` | número | Automação de perda |
| `OpportunityTimePipeline.duedateautomation` | número | Automação de data de vencimento |
| `OpportunityTimePipeline.frozenautomation` | número | Automação de congelamento |
| `OpportunityTimePipeline.unfrozenautomation` | número | Automação de descongelamento |
| `OpportunityTimePipeline.lockoncartvalue` | número | Travar no valor do carrinho |
| `OpportunityTimePipeline.monitordelta` | número | 1 quando o funil registra quanto de faturamento cada oportunidade ganha ou perde em cada etapa, 0 quando não registra. Um funil com 0 não produz nenhum dado no cubo "Variacao de Valor por Etapa", e a ausência de variação ali não significa que não houve variação. |
| `OpportunityTimePipeline.createdAt` | data/hora | Data de criação |
| `OpportunityTimePipeline.updatedAt` | data/hora | Data de atualização |
| `OpportunityTimePipeline.stageorders` | texto | Ordem dos estágios (JSON) |
| `OpportunityTimePipeline.forms` | texto | Formulários (JSON) |
| `OpportunityTimePipeline.documentstemplates` | texto | Templates de documentos (JSON) |
| `OpportunityTimePipeline.groups` | texto | Grupos (JSON) |
| `OpportunityTimePipeline.permissions` | texto | Permissões (JSON) |
| `OpportunityTimePipeline.lossreasons` | texto | Motivos de perda (JSON) |
| `OpportunityTimePipeline.opportunitiesautomation` | texto | Automação de oportunidades (JSON) |

### OpportunityTimeStage

**Estagio do Tempo Registrado** — 7 medidas e 16 dimensões.

Estagio do pipeline onde o tempo de permanencia da oportunidade foi registrado. Permite analisar quanto tempo cada oportunidade passou em cada estagio do funil.

| Medida | Agregação | O que representa |
|---|---|---|
| `OpportunityTimeStage.count` | contagem de registros | Total de estágios |
| `OpportunityTimeStage.countCanCreate` | contagem de registros | Estágios onde pode criar oportunidade |
| `OpportunityTimeStage.countCanWin` | contagem de registros | Estágios de vitória |
| `OpportunityTimeStage.countWithStagnationAlert` | contagem de registros | Estágios com alerta de estagnação |
| `OpportunityTimeStage.countWithEnterAutomation` | contagem de registros | Estágios com automação de entrada |
| `OpportunityTimeStage.countWithLeaveAutomation` | contagem de registros | Estágios com automação de saída |
| `OpportunityTimeStage.countWithStagnationAutomation` | contagem de registros | Estágios com automação de estagnação |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `OpportunityTimeStage.id` oculta no editor | número | — |
| `OpportunityTimeStage.name` | texto | Nome do estágio |
| `OpportunityTimeStage.description` | texto | Descrição |
| `OpportunityTimeStage.color` | texto | Cor do estágio |
| `OpportunityTimeStage.winprobability` | número | Probabilidade de vitória (%) padrão |
| `OpportunityTimeStage.cancreate` | número | Pode criar oportunidade |
| `OpportunityTimeStage.canwin` | número | Pode ganhar oportunidade |
| `OpportunityTimeStage.stagnationalert` | número | Alerta de estagnação (dias) |
| `OpportunityTimeStage.enterautomation` | número | ID da Automação de entrada |
| `OpportunityTimeStage.leaveautomation` | número | ID da Automação de saída |
| `OpportunityTimeStage.stagnationautomation` | número | ID da Automação de estagnação |
| `OpportunityTimeStage.createdAt` | data/hora | Data de criação |
| `OpportunityTimeStage.updatedAt` | data/hora | Data de atualização |
| `OpportunityTimeStage.fk_pipeline` | número | ID do pipeline |
| `OpportunityTimeStage.intid` | número | ID interno |
| `OpportunityTimeStage.requiredforms` | texto | Formulários obrigatórios (JSON) |

### Origins

**Origens** — 1 medidas e 5 dimensões.

Origens de leads e oportunidades. Permite rastrear a fonte de aquisicao de contatos como campanhas, indicacoes, redes sociais, etc.

| Medida | Agregação | O que representa |
|---|---|---|
| `Origins.count` | contagem de registros | Total de origens cadastradas |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Origins.id` oculta no editor | número | — |
| `Origins.name` | texto | Nome da origem |
| `Origins.symbol` | texto | Simbolo/icone (ate 5 caracteres) |
| `Origins.createdAt` | data/hora | Data de criacao |
| `Origins.updatedAt` | data/hora | Data de atualizacao |

### Persistentstore

**Armazenamento Persistente** — 6 medidas e 11 dimensões.

Armazenamento persistente de dados no formato chave-valor com suporte a TTL. Usado para cache e dados temporarios.

| Medida | Agregação | O que representa |
|---|---|---|
| `Persistentstore.count` | contagem de registros | Total de registros |
| `Persistentstore.countActive` | contagem de registros | Registros ativos (nao expirados) |
| `Persistentstore.countExpired` | contagem de registros | Registros expirados |
| `Persistentstore.avgTTL` | média | TTL medio (segundos) |
| `Persistentstore.avgDataSize` | média | Tamanho medio dos dados (bytes) |
| `Persistentstore.totalDataSize` | soma | Tamanho total dos dados (bytes) |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Persistentstore.id` oculta no editor | número | — |
| `Persistentstore.key` | texto | Chave do registro |
| `Persistentstore.keyPrefix` | texto | Prefixo da chave (antes do primeiro:) |
| `Persistentstore.ttl` | número | Tempo de vida em segundos |
| `Persistentstore.timestamp` | número | Timestamp de criacao (Unix) |
| `Persistentstore.data` | texto | Dados armazenados |
| `Persistentstore.dataSize` | número | Tamanho dos dados (bytes) |
| `Persistentstore.isExpired` | número | Expirado (0-Nao, 1-Sim) |
| `Persistentstore.expiresAt` | data/hora | Data/hora de expiracao |
| `Persistentstore.createdAt` | data/hora | Data de criacao |
| `Persistentstore.updatedAt` | data/hora | Data de atualizacao |

### Pipelines

**Pipelines** — 7 medidas e 22 dimensões.

Funis de vendas (CRM) e tickets. Define a estrutura de estagios e automacoes para gestao de oportunidades e processos comerciais.

| Medida | Agregação | O que representa |
|---|---|---|
| `Pipelines.count` | contagem de registros | Total de pipelines |
| `Pipelines.countCRM` | contagem de registros | Pipelines de CRM |
| `Pipelines.countTicket` | contagem de registros | Pipelines de Ticket |
| `Pipelines.countWithWinAutomation` | contagem de registros | Pipelines com automação de vitória |
| `Pipelines.countWithLoseAutomation` | contagem de registros | Pipelines com automação de perda |
| `Pipelines.avgMaxDaysOnPipeline` | média | Média de dias máximos no pipeline |
| `Pipelines.countWithDeltaMonitoring` | contagem de registros | Funis com o monitoramento de variação de valor por etapa ligado. É neles, e só neles, que o cubo "Variacao de Valor por Etapa" tem dados — use esta medida para saber a cobertura antes de concluir que não houve variação. |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Pipelines.id` oculta no editor | número | — |
| `Pipelines.name` | texto | Nome do pipeline |
| `Pipelines.description` | texto | Descrição |
| `Pipelines.type` | número | Tipo (0-CRM, 1-Ticket) |
| `Pipelines.visibility` | número | Visibilidade |
| `Pipelines.maxdaysonpipeline` | número | Máximo de dias no pipeline |
| `Pipelines.winautomation` | número | Automação de vitória |
| `Pipelines.loseautomation` | número | Automação de perda |
| `Pipelines.duedateautomation` | número | Automação de data de vencimento |
| `Pipelines.frozenautomation` | número | Automação de congelamento |
| `Pipelines.unfrozenautomation` | número | Automação de descongelamento |
| `Pipelines.lockoncartvalue` | número | Travar no valor do carrinho |
| `Pipelines.monitordelta` | número | 1 quando o funil registra quanto de faturamento cada oportunidade ganha ou perde em cada etapa, 0 quando não registra. Um funil com 0 não produz nenhum dado no cubo "Variacao de Valor por Etapa", e a ausência de variação ali não significa que não houve variação. |
| `Pipelines.createdAt` | data/hora | Data de criação |
| `Pipelines.updatedAt` | data/hora | Data de atualização |
| `Pipelines.stageorders` | texto | Ordem dos estágios (JSON) |
| `Pipelines.forms` | texto | Formulários (JSON) |
| `Pipelines.documentstemplates` | texto | Templates de documentos (JSON) |
| `Pipelines.groups` | texto | Grupos (JSON) |
| `Pipelines.permissions` | texto | Permissões (JSON) |
| `Pipelines.lossreasons` | texto | Motivos de perda (JSON) |
| `Pipelines.opportunitiesautomation` | texto | Automação de oportunidades (JSON) |

### Pipestages

**Estagios do Pipeline** — 7 medidas e 16 dimensões.

Estagios (etapas) dos pipelines de vendas. Define as fases do funil incluindo probabilidade de vitoria, automacoes de entrada/saida e alertas de estagnacao.

| Medida | Agregação | O que representa |
|---|---|---|
| `Pipestages.count` | contagem de registros | Total de estágios |
| `Pipestages.countCanCreate` | contagem de registros | Estágios onde pode criar oportunidade |
| `Pipestages.countCanWin` | contagem de registros | Estágios de vitória |
| `Pipestages.countWithStagnationAlert` | contagem de registros | Estágios com alerta de estagnação |
| `Pipestages.countWithEnterAutomation` | contagem de registros | Estágios com automação de entrada |
| `Pipestages.countWithLeaveAutomation` | contagem de registros | Estágios com automação de saída |
| `Pipestages.countWithStagnationAutomation` | contagem de registros | Estágios com automação de estagnação |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Pipestages.id` oculta no editor | número | — |
| `Pipestages.name` | texto | Nome do estágio |
| `Pipestages.description` | texto | Descrição |
| `Pipestages.color` | texto | Cor do estágio |
| `Pipestages.winprobability` | número | Probabilidade de vitória (%) padrão |
| `Pipestages.cancreate` | número | Pode criar oportunidade |
| `Pipestages.canwin` | número | Pode ganhar oportunidade |
| `Pipestages.stagnationalert` | número | Alerta de estagnação (dias) |
| `Pipestages.enterautomation` | número | ID da Automação de entrada |
| `Pipestages.leaveautomation` | número | ID da Automação de saída |
| `Pipestages.stagnationautomation` | número | ID da Automação de estagnação |
| `Pipestages.createdAt` | data/hora | Data de criação |
| `Pipestages.updatedAt` | data/hora | Data de atualização |
| `Pipestages.fk_pipeline` | número | ID do pipeline |
| `Pipestages.intid` | número | ID interno |
| `Pipestages.requiredforms` | texto | Formulários obrigatórios (JSON) |

### Products

**Produtos e Servicos** — 22 medidas e 58 dimensões.

Catalogo de produtos e servicos disponiveis para venda. Contem informacoes de preco, categoria, descricao e pode ser vinculado a oportunidades.

| Medida | Agregação | O que representa |
|---|---|---|
| `Products.count` | contagem de registros | Total de produtos |
| `Products.countAvailable` | contagem de registros | Produtos disponíveis |
| `Products.countUnavailable` | contagem de registros | Produtos indisponíveis |
| `Products.countHiddenFromClients` | contagem de registros | Produtos ocultos de clientes |
| `Products.countWithRecurrentValue` | contagem de registros | Produtos com valor recorrente |
| `Products.countAIIndexed` | contagem de registros | Produtos indexados para IA |
| `Products.totalValue` | soma | LEGADO — valor total em CENTAVOS (a coluna é gravada como inteiro x100). Use totalValueDecimal para exibir na unidade monetária. |
| `Products.totalValueDecimal` | soma | Valor total dos produtos, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Products.totalRecurrentValue` | soma | LEGADO — valor recorrente total em CENTAVOS (a coluna é gravada como inteiro x100). Use totalRecurrentValueDecimal para exibir na unidade monetária. |
| `Products.totalRecurrentValueDecimal` | soma | Valor recorrente total dos produtos, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Products.avgValue` | média | LEGADO — valor médio em CENTAVOS (a coluna é gravada como inteiro x100). Use avgValueDecimal para exibir na unidade monetária. |
| `Products.avgValueDecimal` | média | Valor médio dos produtos, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Products.avgRecurrentValue` | média | LEGADO — valor recorrente médio em CENTAVOS (a coluna é gravada como inteiro x100). Use avgRecurrentValueDecimal para exibir na unidade monetária. |
| `Products.avgRecurrentValueDecimal` | média | Valor recorrente médio dos produtos, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Products.avgCommission` | média | LEGADO — comissão média com o percentual multiplicado por 100 (5% é gravado como 500). Use avgCommissionDecimal para obter o percentual real. |
| `Products.avgCommissionDecimal` | média | Comissão média em pontos percentuais reais (ex.: 5 significa 5%), convertida do inteiro x100 gravado no banco. Atenção: o formatador "Porcentagem" do widget espera fração (0,1 = 10%) e multiplica por 100, então aplicá-lo aqui exibiria 1000%; use "Número" ou o template personalizado "{0}%". |
| `Products.avgMaxDiscount` | média | LEGADO — desconto máximo médio com o percentual multiplicado por 100 (10% é gravado como 1000). Use avgMaxDiscountDecimal para obter o percentual real. |
| `Products.avgMaxDiscountDecimal` | média | Desconto máximo médio em pontos percentuais reais (ex.: 10 significa 10%), convertido do inteiro x100 gravado no banco. Atenção: o formatador "Porcentagem" do widget espera fração (0,1 = 10%) e multiplica por 100, então aplicá-lo aqui exibiria 1000%; use "Número" ou o template personalizado "{0}%". |
| `Products.minValue` | mínimo | LEGADO — menor valor de produto em CENTAVOS (a coluna é gravada como inteiro x100). Use minValueDecimal para exibir na unidade monetária. |
| `Products.minValueDecimal` | mínimo | Menor valor de produto, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Products.maxValue` | máximo | LEGADO — maior valor de produto em CENTAVOS (a coluna é gravada como inteiro x100). Use maxValueDecimal para exibir na unidade monetária. |
| `Products.maxValueDecimal` | máximo | Maior valor de produto, já na unidade monetária (convertido dos centavos gravados no banco). |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Products.id` oculta no editor | número | — |
| `Products.name` | texto | Nome do produto |
| `Products.description` | texto | Descrição |
| `Products.url` | texto | URL do produto |
| `Products.internalcode` | texto | Código interno |
| `Products.gtin` | texto | GTIN (código de barras) |
| `Products.value` | número | LEGADO — valor do produto em CENTAVOS (inteiro x100). Use valueDecimal para exibir na unidade monetária. |
| `Products.valueDecimal` | número | Valor do produto, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Products.recurrentvalue` | número | LEGADO — valor recorrente em CENTAVOS (inteiro x100). Use recurrentvalueDecimal para exibir na unidade monetária. |
| `Products.recurrentvalueDecimal` | número | Valor recorrente do produto, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Products.available` | número | Disponível (0-Não, 1-Sim) |
| `Products.availableName` | texto | Status de disponibilidade |
| `Products.hiddenfromclients` | número | Oculto de clientes (0-Não, 1-Sim) |
| `Products.maxdiscount` | número | LEGADO — desconto máximo permitido com o percentual multiplicado por 100 (10% é gravado como 1000). Use maxdiscountDecimal para obter o percentual real. |
| `Products.maxdiscountDecimal` | número | Desconto máximo permitido em pontos percentuais reais (ex.: 10 significa 10%), convertido do inteiro x100 gravado no banco. Atenção: o formatador "Porcentagem" do widget espera fração (0,1 = 10%) e multiplica por 100, então aplicá-lo aqui exibiria 1000%; use "Número" ou o template personalizado "{0}%". |
| `Products.maxrecurrentdiscount` | número | LEGADO — desconto recorrente máximo com o percentual multiplicado por 100 (10% é gravado como 1000). Use maxrecurrentdiscountDecimal para obter o percentual real. |
| `Products.maxrecurrentdiscountDecimal` | número | Desconto recorrente máximo em pontos percentuais reais (ex.: 10 significa 10%), convertido do inteiro x100 gravado no banco. Atenção: o formatador "Porcentagem" do widget espera fração (0,1 = 10%) e multiplica por 100, então aplicá-lo aqui exibiria 1000%; use "Número" ou o template personalizado "{0}%". |
| `Products.commission` | número | LEGADO — comissão com o percentual multiplicado por 100 (5% é gravado como 500). Use commissionDecimal para obter o percentual real. |
| `Products.commissionDecimal` | número | Comissão em pontos percentuais reais (ex.: 5 significa 5%), convertida do inteiro x100 gravado no banco. Atenção: o formatador "Porcentagem" do widget espera fração (0,1 = 10%) e multiplica por 100, então aplicá-lo aqui exibiria 1000%; use "Número" ou o template personalizado "{0}%". |
| `Products.measurementunit` | texto | Unidade de medida |
| `Products.aiindexed` | número | Estado da indexação para a busca dos assistentes de IA (0-Pendente, 1-Indexado, 2-Erro, 3-Sem chave de IA, 4-Não indexável) |
| `Products.category` | texto | Categoria do produto |
| `Products.color` | texto | Cor |
| `Products.material` | texto | Material |
| `Products.itemgroupid` | texto | Código que agrupa as variações do mesmo produto (grade de tamanho/cor) |
| `Products.qty` | número | Quantidade em estoque |
| `Products.destaque` | número | Item destacado na vitrine do WebChat V2 (0-Não, 1-Sim) |
| `Products.external` | número | Produto vindo de feed externo (0-Não, 1-Sim) |
| `Products.lastexternalupdate` | data/hora | Última atualização vinda do feed externo |
| `Products.ismedicine` | número | É medicamento (0-Não, 1-Sim) |
| `Products.prescriptiononly` | número | Venda sob prescrição médica (0-Não, 1-Sim) |
| `Products.requiresprescription` | número | Exige receita na venda (0-Não, 1-Sim) |
| `Products.msregistry` | texto | Registro no Ministério da Saúde/ANVISA |
| `Products.activeingredient` | texto | Princípio ativo |
| `Products.alternativename` | texto | Nome alternativo/comercial do produto |
| `Products.offertext` | texto | Texto de oferta/campanha exibido nos cards do produto (ex.: "Leve 3 pague 2") |
| `Products.alternativeproducts` | texto | Códigos internos dos produtos que substituem este de forma direta e equivalente, separados por vírgula |
| `Products.addtoqueues` | número | Adicionar a filas ao ser vendido |
| `Products.createdby` | número | ID do usuário criador |
| `Products.valueRange` | texto | LEGADO — as faixas comparam o valor em CENTAVOS contra limites escritos como se fossem reais, então um produto de R$ 50,00 (value = 5000) cai em "R$ 1000-5000". Use valueRangeDecimal. |
| `Products.valueRangeDecimal` | texto | Faixa de valor do produto, calculada sobre o valor já convertido para a unidade monetária. |
| `Products.productType` | texto | Tipo de produto (Único ou Recorrente) |
| `Products.createdAt` | data/hora | Data de criação |
| `Products.updatedAt` | data/hora | Data de atualização |
| `Products.queuedata` | texto | Dados de fila (JSON) |
| `Products.associatedforms` | texto | Formulários associados (JSON) |
| `Products.currency` | texto | Código de moeda ISO 4217 (3 letras) |
| `Products.condition` | texto | Condição do produto (new, refurbished, used) |
| `Products.brand` | texto | Marca do produto |
| `Products.saleprice` | número | LEGADO — preço de venda/promocional em CENTAVOS (inteiro x100). Use salepriceDecimal para exibir na unidade monetária. |
| `Products.salepriceDecimal` | número | Preço de venda/promocional, já na unidade monetária (convertido dos centavos gravados no banco). |
| `Products.status` | texto | Status do produto (active, archived) |
| `Products.gender` | texto | Gênero (female, male, unisex) |
| `Products.size` | texto | Tamanho do produto |
| `Products.agegroup` | texto | Faixa etária (adult, all ages, teen, kids, toddler, infant, newborn) |
| `Products.mpn` | texto | Número de peça do fabricante (MPN) |
| `Products.onSale` | texto | Indica se o produto está em promoção |
| `Products.discountPercentage` | número | Porcentagem de desconto do preço promocional |

### Productsqueues

**Produtos por Fila** — 3 medidas e 3 dimensões.

Relacionamento many-to-many entre produtos e filas de atendimento. Define quais produtos estao disponiveis em cada fila.

| Medida | Agregação | O que representa |
|---|---|---|
| `Productsqueues.count` | contagem de registros | Total de relacionamentos produto-fila |
| `Productsqueues.distinctProducts` | contagem de valores distintos | Total de produtos distintos em filas |
| `Productsqueues.distinctQueues` | contagem de valores distintos | Total de filas distintas com produtos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Productsqueues.id` oculta no editor | número | — |
| `Productsqueues.fkProduct` | número | ID do produto |
| `Productsqueues.fkQueue` | número | ID da fila |

### Queues

**Filas de Atendimento** — 20 medidas e 32 dimensões.

Filas de atendimento multicanal (WhatsApp, Facebook, Telegram, Instagram, Email, Voz, WebChat). Configura canais de comunicacao com clientes e suas regras de distribuicao.

| Medida | Agregação | O que representa |
|---|---|---|
| `Queues.count` | contagem de registros | Total de filas |
| `Queues.countActive` | contagem de registros | Filas ativas |
| `Queues.countInactive` | contagem de registros | Filas inativas |
| `Queues.countEnabled` | contagem de registros | Filas com servidor habilitado |
| `Queues.countVoice` | contagem de registros | Filas de voz |
| `Queues.countWhatsAppMD` | contagem de registros | Filas de WhatsApp |
| `Queues.countWhatsAppOficial` | contagem de registros | Filas de WhatsApp |
| `Queues.countFacebook` | contagem de registros | Filas de Facebook |
| `Queues.countTelegram` | contagem de registros | Filas de Telegram |
| `Queues.countInstagram` | contagem de registros | Filas de Instagram |
| `Queues.avgMaxChatsPerAgent` | média | Média de máximo de chats por agente |
| `Queues.avgMinAgents` | média | Média de agentes mínimos |
| `Queues.countWithSurvey` | contagem de registros | Filas com pesquisa de satisfação |
| `Queues.countWithIVR` | contagem de registros | Filas com IVR configurado |
| `Queues.countWithAISummary` | contagem de registros | Filas com resumo IA habilitado |
| `Queues.countWithAIInsultDetection` | contagem de registros | Filas com detecção de insultos IA |
| `Queues.countWithAIMoodCheck` | contagem de registros | Filas com verificação de humor IA |
| `Queues.countWithSyncedCart` | contagem de registros | Filas em que o carrinho do visitante é uma oportunidade de CRM sincronizada ao vivo com a tela dele. Nessas filas TODO atendimento cria uma oportunidade-carrinho no funil configurado, o que infla a contagem do funil — é o que o segmento "Sem carrinhos" do cubo de oportunidades existe para descontar. |
| `Queues.countWithLocalCatalog` | contagem de registros | Filas que abrem o catálogo próprio do sistema por link, inclusive em canais que não são o webchat. |
| `Queues.countRequiringPrescription` | contagem de registros | Filas em que produtos marcados como de venda sob prescrição só podem ser fechados com a receita anexada ao pedido. |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Queues.id` oculta no editor | número | — |
| `Queues.number` | número | Número da fila |
| `Queues.name` | texto | Nome da fila |
| `Queues.type` | número | Tipo de fila |
| `Queues.status` | número | Status (0-Inativo, 1-Ativo) |
| `Queues.enabled` | número | Servidor habilitado |
| `Queues.maxchatsperagent` | número | Máximo de chats por agente |
| `Queues.distributionstrategy` | número | Estratégia de distribuição (0-Menos chats no momento, 1-Menos atendimentos no total, 2-Aleatório, 3-Circular) |
| `Queues.sendsurvey` | número | Enviar pesquisa |
| `Queues.autoaddcontacts` | número | Adicionar contatos automaticamente |
| `Queues.aisummary` | número | Resumo IA |
| `Queues.aiinsultdetection` | número | Detecção de insultos IA |
| `Queues.aimoodcheck` | número | Verificação de humor IA: 0 = só sinalizar no painel, 1 = automação a partir de insatisfação leve, 2 = automação só com insatisfação forte, 3 = desabilitar (sem sinal no painel e sem automação; o humor continua avaliado) |
| `Queues.createdAt` | data/hora | Data de criação |
| `Queues.updatedAt` | data/hora | Data de atualização |
| `Queues.minagents` | número | Número mínimo de agentes |
| `Queues.clienttimeout` | número | Timeout do cliente (minutos) |
| `Queues.preferlastagent` | número | Preferir último agente |
| `Queues.locktime` | número | Tempo de bloqueio (segundos) |
| `Queues.requirereasontoclose` | número | Requer motivo para encerrar |
| `Queues.autogenerateprotocol` | número | Gerar protocolo automaticamente |
| `Queues.autoopen` | número | Abertura automática |
| `Queues.allowactive` | número | Permitir ativo |
| `Queues.extradata` | texto | Dados extras (JSON) |
| `Queues.syncedcartenabled` | número | 1 quando o carrinho do visitante é uma oportunidade de CRM sincronizada ao vivo com a tela dele, 0 quando não há carrinho. Numa fila com 1, todo atendimento cria uma oportunidade no funil configurado. |
| `Queues.syncedcartpipeline` | número | ID do funil de CRM onde as oportunidades-carrinho desta fila são criadas. É o funil cuja taxa de conversão precisa ser lida descontando os carrinhos que nunca receberam item. |
| `Queues.syncedcartstage` | número | ID da etapa em que a oportunidade-carrinho nasce. |
| `Queues.syncedcartorderstage` | número | ID da etapa para onde o carrinho é movido quando vira pedido. É a etapa que marca a conversão do carrinho em venda. |
| `Queues.syncedcartrequireprescription` | número | 1 quando produtos de venda sob prescrição exigem a receita anexada antes de o pedido ser fechado nesta fila, 0 quando não exigem. |
| `Queues.localcatalogenabled` | número | 1 quando a fila abre o catálogo próprio do sistema por link, inclusive fora do webchat, 0 quando não abre. |
| `Queues.catalogenabled` | número | 1 quando a fila oferece catálogo de produtos ao cliente, 0 quando não oferece. |
| `Queues.cartenabled` | número | 1 quando o cliente pode montar um carrinho a partir do catálogo da fila, 0 quando não pode. |

### Reasons

**Motivos de Pausa** — 5 medidas e 11 dimensões.

Motivos de pausa e ausencia dos agentes. Define as razoes que os agentes podem selecionar ao entrar em pausa ou ficar indisponivel.

| Medida | Agregação | O que representa |
|---|---|---|
| `Reasons.count` | contagem de registros | Total de motivos |
| `Reasons.countActive` | contagem de registros | Total de motivos ativos |
| `Reasons.countInactive` | contagem de registros | Total de motivos inativos |
| `Reasons.countAlertSupervisor` | contagem de registros | Total de motivos que alertam supervisor |
| `Reasons.countBlockAgent` | contagem de registros | Total de motivos que bloqueiam agente |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Reasons.id` oculta no editor | número | — |
| `Reasons.text` | texto | Texto do motivo |
| `Reasons.maxtime` | número | Tempo máximo permitido em segundos |
| `Reasons.timesperday` | número | Vezes permitidas por dia |
| `Reasons.status` | número | Status (1=Ativo, 0=Inativo) |
| `Reasons.statusName` | texto | Nome do status |
| `Reasons.action` | número | Ação (1=Alertar supervisor, 0=Bloquear agente) |
| `Reasons.actionName` | texto | Nome da ação |
| `Reasons.stopmonitoring` | número | Para monitoramento? (1=Sim, 0=Não) |
| `Reasons.stopmonitoringName` | texto | Para monitoramento? |
| `Reasons.lastbisync` | data/hora | Última sincronização |

### Reasonsqueues

**Motivos por Fila** — 1 medidas e 3 dimensões.

Relacionamento entre motivos de pausa e filas de atendimento. Define quais motivos de pausa estao disponiveis em cada fila.

| Medida | Agregação | O que representa |
|---|---|---|
| `Reasonsqueues.count` | contagem de registros | Total de relacionamentos motivo-fila |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Reasonsqueues.id` oculta no editor | número | — |
| `Reasonsqueues.fkReason` | número | ID do motivo |
| `Reasonsqueues.fkQueue` | número | ID da fila |

### RecordCloser

**Geral -> Responsável pelo Fechamento** — 21 medidas e 71 dimensões.

Usuario que encerrou ou fechou o registro. Aplicavel a oportunidades (ganhas/perdidas) e tarefas (concluidas).

| Medida | Agregação | O que representa |
|---|---|---|
| `RecordCloser.count` | contagem de registros | Total de usuários ativos |
| `RecordCloser.countActive` | contagem de registros | Usuários ativos |
| `RecordCloser.countInactive` | contagem de registros | Usuários inativos |
| `RecordCloser.countAdmins` | contagem de registros | Administradores |
| `RecordCloser.countSupervisors` | contagem de registros | Supervisores, incluindo agentes com permissão |
| `RecordCloser.countAgents` | contagem de registros | Agentes |
| `RecordCloser.countLocked` | contagem de registros | Usuários bloqueados |
| `RecordCloser.avgChatsToday` | média | Média de chats por usuário hoje |
| `RecordCloser.totalChatsToday` | soma | Total de chats hoje |
| `RecordCloser.avgCallsToday` | média | Média de chamadas por usuário hoje |
| `RecordCloser.totalCallsToday` | soma | Total de chamadas hoje |
| `RecordCloser.avgMaxChats` | média | Média de limite de chats simultâneos |
| `RecordCloser.countWithWeakPassword` | contagem de registros | Usuários com senha fraca |
| `RecordCloser.countWith2FA` | contagem de registros | Usuários com autenticação de 2 fatores |
| `RecordCloser.avgChatTMA` | média | Tempo médio de atendimento de chat (total) em segundos |
| `RecordCloser.avgChatTMAA` | média | Tempo médio de atendimento de chat (atribuído) em segundos |
| `RecordCloser.avgChatTMPR` | média | Tempo médio de primeira resposta de chat (total) em segundos |
| `RecordCloser.avgChatTMPRA` | média | Tempo médio de primeira resposta de chat (atribuído) em segundos |
| `RecordCloser.avgCallTMA` | média | Tempo médio de atendimento de chamadas em segundos |
| `RecordCloser.countWithAutoLogin` | contagem de registros | Usuários com auto-login habilitado |
| `RecordCloser.countWithAllContactsGroups` | contagem de registros | Usuários com acesso a todos os grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `RecordCloser.id` oculta no editor | número | — |
| `RecordCloser.username` | texto | Nome de usuário |
| `RecordCloser.fullname` | texto | Nome completo |
| `RecordCloser.type` | número | Tipo (0-Admin, 1-Supervisor, 2-Agente) |
| `RecordCloser.locked` | número | Bloqueado (0-Não, 1-Sim) |
| `RecordCloser.sipuser` | texto | Usuário SIP |
| `RecordCloser.maxchats` | número | Máximo de chats simultâneos |
| `RecordCloser.chatenabled` | número | Chat habilitado |
| `RecordCloser.tasksenabled` | número | Tarefas habilitadas |
| `RecordCloser.tasksmonitor` | número | Monitor de tarefas habilitado |
| `RecordCloser.enablesoftphone` | número | Softphone habilitado |
| `RecordCloser.enabletwofa` | número | 2FA habilitado |
| `RecordCloser.autologin` | número | Auto-login habilitado (0-Não, 1-Sim) |
| `RecordCloser.allcontactsgroups` | número | Acesso a todos os grupos de contatos (0-Não, 1-Sim) |
| `RecordCloser.contactsgroups` | texto | Array JSON de IDs de grupos de contatos |
| `RecordCloser.tags` | texto | Array JSON de strings com filtros/tags |
| `RecordCloser.hasTag` | sim/não | Verifica se o item possui a etiqueta cujo ID foi especificado |
| `RecordCloser.hasContactGroups` | sim/não | Verifica se o item possui o grupo de contatos cujo ID foi especificado |
| `RecordCloser.hasAnyContactGroups` | número | Verifica se usuário tem algum grupo de contato |
| `RecordCloser.hasAnyTags` | número | Verifica se usuário tem alguma tag |
| `RecordCloser.contactGroupsCount` | número | Quantidade de grupos de contatos do usuário |
| `RecordCloser.tagsCount` | número | Quantidade de tags do usuário |
| `RecordCloser.chattma` | número | TMA de chat - tempo total (segundos) |
| `RecordCloser.chattmaa` | número | TMA de chat - tempo atribuído (segundos) |
| `RecordCloser.chattmpr` | número | TMPR de chat - tempo total (segundos) |
| `RecordCloser.chattmpra` | número | TMPR de chat - tempo atribuído (segundos) |
| `RecordCloser.calltma` | número | TMA de chamadas (segundos) |
| `RecordCloser.canaccessabandoned` | número | Pode acessar abandonados |
| `RecordCloser.cancreatecampaigns` | número | Pode criar campanhas |
| `RecordCloser.candropqueuecall` | número | Pode derrubar chamada da fila |
| `RecordCloser.canrequestaisummary` | número | Pode solicitar resumo IA |
| `RecordCloser.canseechatssummary` | número | Pode ver resumo de chats |
| `RecordCloser.canchangeexten` | número | Pode trocar ramal |
| `RecordCloser.canreopenchat` | número | Pode reabrir chat próprio |
| `RecordCloser.canreopenotherschat` | número | Pode reabrir chat de outros |
| `RecordCloser.canuseinternalchat` | número | Pode usar chat interno |
| `RecordCloser.canopennewchat` | número | Pode abrir novo chat |
| `RecordCloser.candownloadchat` | número | Pode baixar histórico de chat |
| `RecordCloser.canexportchat` | número | Pode exportar chat |
| `RecordCloser.canaccesschatgroups` | número | Pode acessar grupos de chat |
| `RecordCloser.canreadhistorymessages` | número | Pode ler mensagens históricas |
| `RecordCloser.limitpulledchats` | número | Limitar chats puxados |
| `RecordCloser.ignorelimitsforblockedchats` | número | Ignorar limites para chats bloqueados |
| `RecordCloser.keeponline` | número | Manter online |
| `RecordCloser.cancreatetasksforeveryone` | número | Pode criar tarefas para qualquer um |
| `RecordCloser.canchangepreferredagents` | número | Pode alterar agentes preferenciais |
| `RecordCloser.forcesurvey` | número | Forçar pesquisa |
| `RecordCloser.caneditgallery` | número | Pode editar galeria |
| `RecordCloser.caneditfaq` | número | Pode editar FAQ |
| `RecordCloser.caneditnews` | número | Pode editar notícias |
| `RecordCloser.caneditcatalog` | número | Pode editar catálogo |
| `RecordCloser.caneditextensions` | número | Pode editar extensões |
| `RecordCloser.showscoreondashboard` | número | Mostrar score no dashboard |
| `RecordCloser.locklogout` | número | Bloquear logout |
| `RecordCloser.pullincludesonwaitinglist` | número | Puxar incluindo lista de espera |
| `RecordCloser.canchoosechattopull` | número | Pode escolher chat para puxar |
| `RecordCloser.canusecopilot` | número | Pode usar copiloto IA |
| `RecordCloser.allowcopilotscheduler` | número | Permitir agendamento de copiloto |
| `RecordCloser.enablesupfunctions` | número | Funções de supervisor habilitadas |
| `RecordCloser.passworddate` | data/hora | Data da última alteração de senha |
| `RecordCloser.createdAt` | data/hora | Data de criação |
| `RecordCloser.updatedAt` | data/hora | Data de atualização |
| `RecordCloser.wanumber` | texto | Número WhatsApp |
| `RecordCloser.waid` | texto | WhatsApp ID |
| `RecordCloser.fk_visualgroup` | número | ID do grupo visual |
| `RecordCloser.preferredqueue` | número | ID da fila preferencial |
| `RecordCloser.chatsrespondedtoday` | número | Chats respondidos hoje |
| `RecordCloser.aisummarycounts` | número | Contagem de resumos IA |
| `RecordCloser.aisuggestionscount` | número | Contagem de sugestões IA |
| `RecordCloser.copilotqueue` | número | Fila do copiloto |
| `RecordCloser.lastcounterreset` | número | Último reset dos contadores (timestamp) |

### RecordCreator

**Geral -> Criador do Registro** — 21 medidas e 71 dimensões.

Usuario que criou o registro no sistema. Aplicavel a contatos, oportunidades, pipelines e estagios.

| Medida | Agregação | O que representa |
|---|---|---|
| `RecordCreator.count` | contagem de registros | Total de usuários ativos |
| `RecordCreator.countActive` | contagem de registros | Usuários ativos |
| `RecordCreator.countInactive` | contagem de registros | Usuários inativos |
| `RecordCreator.countAdmins` | contagem de registros | Administradores |
| `RecordCreator.countSupervisors` | contagem de registros | Supervisores, incluindo agentes com permissão |
| `RecordCreator.countAgents` | contagem de registros | Agentes |
| `RecordCreator.countLocked` | contagem de registros | Usuários bloqueados |
| `RecordCreator.avgChatsToday` | média | Média de chats por usuário hoje |
| `RecordCreator.totalChatsToday` | soma | Total de chats hoje |
| `RecordCreator.avgCallsToday` | média | Média de chamadas por usuário hoje |
| `RecordCreator.totalCallsToday` | soma | Total de chamadas hoje |
| `RecordCreator.avgMaxChats` | média | Média de limite de chats simultâneos |
| `RecordCreator.countWithWeakPassword` | contagem de registros | Usuários com senha fraca |
| `RecordCreator.countWith2FA` | contagem de registros | Usuários com autenticação de 2 fatores |
| `RecordCreator.avgChatTMA` | média | Tempo médio de atendimento de chat (total) em segundos |
| `RecordCreator.avgChatTMAA` | média | Tempo médio de atendimento de chat (atribuído) em segundos |
| `RecordCreator.avgChatTMPR` | média | Tempo médio de primeira resposta de chat (total) em segundos |
| `RecordCreator.avgChatTMPRA` | média | Tempo médio de primeira resposta de chat (atribuído) em segundos |
| `RecordCreator.avgCallTMA` | média | Tempo médio de atendimento de chamadas em segundos |
| `RecordCreator.countWithAutoLogin` | contagem de registros | Usuários com auto-login habilitado |
| `RecordCreator.countWithAllContactsGroups` | contagem de registros | Usuários com acesso a todos os grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `RecordCreator.id` oculta no editor | número | — |
| `RecordCreator.username` | texto | Nome de usuário |
| `RecordCreator.fullname` | texto | Nome completo |
| `RecordCreator.type` | número | Tipo (0-Admin, 1-Supervisor, 2-Agente) |
| `RecordCreator.locked` | número | Bloqueado (0-Não, 1-Sim) |
| `RecordCreator.sipuser` | texto | Usuário SIP |
| `RecordCreator.maxchats` | número | Máximo de chats simultâneos |
| `RecordCreator.chatenabled` | número | Chat habilitado |
| `RecordCreator.tasksenabled` | número | Tarefas habilitadas |
| `RecordCreator.tasksmonitor` | número | Monitor de tarefas habilitado |
| `RecordCreator.enablesoftphone` | número | Softphone habilitado |
| `RecordCreator.enabletwofa` | número | 2FA habilitado |
| `RecordCreator.autologin` | número | Auto-login habilitado (0-Não, 1-Sim) |
| `RecordCreator.allcontactsgroups` | número | Acesso a todos os grupos de contatos (0-Não, 1-Sim) |
| `RecordCreator.contactsgroups` | texto | Array JSON de IDs de grupos de contatos |
| `RecordCreator.tags` | texto | Array JSON de strings com filtros/tags |
| `RecordCreator.hasTag` | sim/não | Verifica se o item possui a etiqueta cujo ID foi especificado |
| `RecordCreator.hasContactGroups` | sim/não | Verifica se o item possui o grupo de contatos cujo ID foi especificado |
| `RecordCreator.hasAnyContactGroups` | número | Verifica se usuário tem algum grupo de contato |
| `RecordCreator.hasAnyTags` | número | Verifica se usuário tem alguma tag |
| `RecordCreator.contactGroupsCount` | número | Quantidade de grupos de contatos do usuário |
| `RecordCreator.tagsCount` | número | Quantidade de tags do usuário |
| `RecordCreator.chattma` | número | TMA de chat - tempo total (segundos) |
| `RecordCreator.chattmaa` | número | TMA de chat - tempo atribuído (segundos) |
| `RecordCreator.chattmpr` | número | TMPR de chat - tempo total (segundos) |
| `RecordCreator.chattmpra` | número | TMPR de chat - tempo atribuído (segundos) |
| `RecordCreator.calltma` | número | TMA de chamadas (segundos) |
| `RecordCreator.canaccessabandoned` | número | Pode acessar abandonados |
| `RecordCreator.cancreatecampaigns` | número | Pode criar campanhas |
| `RecordCreator.candropqueuecall` | número | Pode derrubar chamada da fila |
| `RecordCreator.canrequestaisummary` | número | Pode solicitar resumo IA |
| `RecordCreator.canseechatssummary` | número | Pode ver resumo de chats |
| `RecordCreator.canchangeexten` | número | Pode trocar ramal |
| `RecordCreator.canreopenchat` | número | Pode reabrir chat próprio |
| `RecordCreator.canreopenotherschat` | número | Pode reabrir chat de outros |
| `RecordCreator.canuseinternalchat` | número | Pode usar chat interno |
| `RecordCreator.canopennewchat` | número | Pode abrir novo chat |
| `RecordCreator.candownloadchat` | número | Pode baixar histórico de chat |
| `RecordCreator.canexportchat` | número | Pode exportar chat |
| `RecordCreator.canaccesschatgroups` | número | Pode acessar grupos de chat |
| `RecordCreator.canreadhistorymessages` | número | Pode ler mensagens históricas |
| `RecordCreator.limitpulledchats` | número | Limitar chats puxados |
| `RecordCreator.ignorelimitsforblockedchats` | número | Ignorar limites para chats bloqueados |
| `RecordCreator.keeponline` | número | Manter online |
| `RecordCreator.cancreatetasksforeveryone` | número | Pode criar tarefas para qualquer um |
| `RecordCreator.canchangepreferredagents` | número | Pode alterar agentes preferenciais |
| `RecordCreator.forcesurvey` | número | Forçar pesquisa |
| `RecordCreator.caneditgallery` | número | Pode editar galeria |
| `RecordCreator.caneditfaq` | número | Pode editar FAQ |
| `RecordCreator.caneditnews` | número | Pode editar notícias |
| `RecordCreator.caneditcatalog` | número | Pode editar catálogo |
| `RecordCreator.caneditextensions` | número | Pode editar extensões |
| `RecordCreator.showscoreondashboard` | número | Mostrar score no dashboard |
| `RecordCreator.locklogout` | número | Bloquear logout |
| `RecordCreator.pullincludesonwaitinglist` | número | Puxar incluindo lista de espera |
| `RecordCreator.canchoosechattopull` | número | Pode escolher chat para puxar |
| `RecordCreator.canusecopilot` | número | Pode usar copiloto IA |
| `RecordCreator.allowcopilotscheduler` | número | Permitir agendamento de copiloto |
| `RecordCreator.enablesupfunctions` | número | Funções de supervisor habilitadas |
| `RecordCreator.passworddate` | data/hora | Data da última alteração de senha |
| `RecordCreator.createdAt` | data/hora | Data de criação |
| `RecordCreator.updatedAt` | data/hora | Data de atualização |
| `RecordCreator.wanumber` | texto | Número WhatsApp |
| `RecordCreator.waid` | texto | WhatsApp ID |
| `RecordCreator.fk_visualgroup` | número | ID do grupo visual |
| `RecordCreator.preferredqueue` | número | ID da fila preferencial |
| `RecordCreator.chatsrespondedtoday` | número | Chats respondidos hoje |
| `RecordCreator.aisummarycounts` | número | Contagem de resumos IA |
| `RecordCreator.aisuggestionscount` | número | Contagem de sugestões IA |
| `RecordCreator.copilotqueue` | número | Fila do copiloto |
| `RecordCreator.lastcounterreset` | número | Último reset dos contadores (timestamp) |

### Remotesupportsessions

**Sessoes de Suporte Remoto** — 12 medidas e 16 dimensões.

Sessoes de suporte remoto e assistencia remota. Permite acompanhar sessoes de acesso remoto para suporte tecnico.

| Medida | Agregação | O que representa |
|---|---|---|
| `Remotesupportsessions.count` | contagem de registros | Total de sessoes |
| `Remotesupportsessions.countRemoteSupport` | contagem de registros | Sessoes de suporte remoto |
| `Remotesupportsessions.countWebAssistance` | contagem de registros | Sessoes de assistencia remota web |
| `Remotesupportsessions.countDesktopAssistance` | contagem de registros | Sessoes de assistencia remota desktop |
| `Remotesupportsessions.countValid` | contagem de registros | Sessoes validas nao utilizadas |
| `Remotesupportsessions.countConnecting` | contagem de registros | Sessoes em conexao |
| `Remotesupportsessions.countConnected` | contagem de registros | Sessoes conectadas |
| `Remotesupportsessions.countFinishedByRemote` | contagem de registros | Finalizadas pelo usuario remoto |
| `Remotesupportsessions.countFinishedByAgent` | contagem de registros | Finalizadas pelo agente |
| `Remotesupportsessions.countFailed` | contagem de registros | Sessoes com falha |
| `Remotesupportsessions.countCancelled` | contagem de registros | Sessoes canceladas |
| `Remotesupportsessions.avgDuration` | média | Duracao media das sessoes (segundos) |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Remotesupportsessions.id` oculta no editor | número | — |
| `Remotesupportsessions.key` | texto | Chave da sessao |
| `Remotesupportsessions.type` | número | Tipo (0-Suporte remoto, 1-Assistencia web, 2-Assistencia desktop) |
| `Remotesupportsessions.typeName` | texto | Nome do tipo de sessao |
| `Remotesupportsessions.status` | número | Status (0-Valida, 1-Conectando, 2-Conectada, 3-Fin.remoto, 4-Fin.agente, 5-Falha, 6-Cancelada) |
| `Remotesupportsessions.statusName` | texto | Nome do status |
| `Remotesupportsessions.failreason` | texto | Motivo da falha |
| `Remotesupportsessions.fkQueue` | número | ID da fila |
| `Remotesupportsessions.fkChat` | número | ID do chat vinculado |
| `Remotesupportsessions.fkUser` | número | ID do usuario/agente |
| `Remotesupportsessions.fkVisualgroup` | número | ID do grupo visual |
| `Remotesupportsessions.validuntil` | data/hora | Valida ate |
| `Remotesupportsessions.connectiontime` | data/hora | Hora da conexao |
| `Remotesupportsessions.endtime` | data/hora | Hora do encerramento |
| `Remotesupportsessions.createdAt` | data/hora | Data de criacao |
| `Remotesupportsessions.updatedAt` | data/hora | Data de atualizacao |

### SupervisorQueues

**Filas dos Supervisores** — 3 medidas e 3 dimensões.

Relacionamento entre supervisores e filas de atendimento. Define quais filas cada supervisor pode monitorar e gerenciar.

| Medida | Agregação | O que representa |
|---|---|---|
| `SupervisorQueues.count` | contagem de registros | Total de relacionamentos supervisor-fila |
| `SupervisorQueues.distinctUsers` | contagem de valores distintos | Total de supervisores distintos |
| `SupervisorQueues.distinctQueues` | contagem de valores distintos | Total de filas distintas |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `SupervisorQueues.id` oculta no editor | número | — |
| `SupervisorQueues.fk_user` | número | ID do usuário (supervisor) |
| `SupervisorQueues.fk_queue` | número | ID da fila |

### Surveys

**Pesquisas de Satisfacao** — 9 medidas e 13 dimensões.

Resultados de pesquisas de satisfacao realizadas apos atendimentos de chat ou chamadas telefonicas.

| Medida | Agregação | O que representa |
|---|---|---|
| `Surveys.count` | contagem de registros | Total de pesquisas respondidas |
| `Surveys.countChat` | contagem de registros | Pesquisas de chat |
| `Surveys.countCall` | contagem de registros | Pesquisas de chamadas |
| `Surveys.avgGrade` | média | Nota media |
| `Surveys.minGrade` | mínimo | Menor nota |
| `Surveys.maxGrade` | máximo | Maior nota |
| `Surveys.countPromoters` | contagem de registros | Promotores (nota >= 9) |
| `Surveys.countPassives` | contagem de registros | Passivos (nota 7-8) |
| `Surveys.countDetractors` | contagem de registros | Detratores (nota < 7) |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Surveys.id` oculta no editor | número | — |
| `Surveys.grade` | número | Nota da pesquisa |
| `Surveys.gradeCategory` | texto | Categoria NPS |
| `Surveys.number` | texto | Numero do cliente |
| `Surveys.origin` | texto | Origem da pesquisa |
| `Surveys.sipuser` | texto | Usuario SIP (para chamadas) |
| `Surveys.linkedid` | texto | Linked ID da chamada |
| `Surveys.uniqueid` | texto | Unique ID da chamada |
| `Surveys.fkChat` | número | ID do atendimento de chat |
| `Surveys.fkCall` | número | ID da chamada |
| `Surveys.fkUser` | número | ID do usuario/agente |
| `Surveys.calldate` | data/hora | Data/hora da pesquisa |
| `Surveys.createdAt` | data/hora | Data de criacao |

### Tags

**Etiquetas** — 6 medidas e 11 dimensões.

Etiquetas (tags) para categorizacao de registros. Podem ser usadas em contatos, tarefas, oportunidades e FAQs para organizacao e filtragem.

| Medida | Agregação | O que representa |
|---|---|---|
| `Tags.count` | contagem de registros | Total de tags |
| `Tags.countContactTags` | contagem de registros | Total de tags de contato |
| `Tags.countFaqTags` | contagem de registros | Total de tags de FAQ |
| `Tags.countTaskTags` | contagem de registros | Total de tags de tarefa |
| `Tags.countDealTags` | contagem de registros | Total de tags de oportunidade/deal |
| `Tags.countTicketTags` | contagem de registros | Total de tags de ticket |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Tags.id` oculta no editor | número | — |
| `Tags.name` | texto | Nome da tag |
| `Tags.bgcolor` | texto | Cor de fundo (hex) |
| `Tags.fgcolor` | texto | Cor do texto (hex) |
| `Tags.contacttag` | número | É tag de contato? (1=Sim, 0=Não) |
| `Tags.faqtag` | número | É tag de FAQ? (1=Sim, 0=Não) |
| `Tags.tasktag` | número | É tag de tarefa? (1=Sim, 0=Não) |
| `Tags.dealtag` | número | É tag de oportunidade/deal? (1=Sim, 0=Não) |
| `Tags.tickettag` | número | É tag de ticket? (1=Sim, 0=Não) |
| `Tags.tagTypes` | texto | Tipos de uso da tag (concatenados) |
| `Tags.lastbisync` | data/hora | Última sincronização |

### TaskOwner

**Tarefas -> Proprietário** — 21 medidas e 71 dimensões.

Usuario que criou e e proprietario da tarefa. Este usuario tem controle total sobre a tarefa e suas configuracoes.

| Medida | Agregação | O que representa |
|---|---|---|
| `TaskOwner.count` | contagem de registros | Total de usuários ativos |
| `TaskOwner.countActive` | contagem de registros | Usuários ativos |
| `TaskOwner.countInactive` | contagem de registros | Usuários inativos |
| `TaskOwner.countAdmins` | contagem de registros | Administradores |
| `TaskOwner.countSupervisors` | contagem de registros | Supervisores, incluindo agentes com permissão |
| `TaskOwner.countAgents` | contagem de registros | Agentes |
| `TaskOwner.countLocked` | contagem de registros | Usuários bloqueados |
| `TaskOwner.avgChatsToday` | média | Média de chats por usuário hoje |
| `TaskOwner.totalChatsToday` | soma | Total de chats hoje |
| `TaskOwner.avgCallsToday` | média | Média de chamadas por usuário hoje |
| `TaskOwner.totalCallsToday` | soma | Total de chamadas hoje |
| `TaskOwner.avgMaxChats` | média | Média de limite de chats simultâneos |
| `TaskOwner.countWithWeakPassword` | contagem de registros | Usuários com senha fraca |
| `TaskOwner.countWith2FA` | contagem de registros | Usuários com autenticação de 2 fatores |
| `TaskOwner.avgChatTMA` | média | Tempo médio de atendimento de chat (total) em segundos |
| `TaskOwner.avgChatTMAA` | média | Tempo médio de atendimento de chat (atribuído) em segundos |
| `TaskOwner.avgChatTMPR` | média | Tempo médio de primeira resposta de chat (total) em segundos |
| `TaskOwner.avgChatTMPRA` | média | Tempo médio de primeira resposta de chat (atribuído) em segundos |
| `TaskOwner.avgCallTMA` | média | Tempo médio de atendimento de chamadas em segundos |
| `TaskOwner.countWithAutoLogin` | contagem de registros | Usuários com auto-login habilitado |
| `TaskOwner.countWithAllContactsGroups` | contagem de registros | Usuários com acesso a todos os grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `TaskOwner.id` oculta no editor | número | — |
| `TaskOwner.username` | texto | Nome de usuário |
| `TaskOwner.fullname` | texto | Nome completo |
| `TaskOwner.type` | número | Tipo (0-Admin, 1-Supervisor, 2-Agente) |
| `TaskOwner.locked` | número | Bloqueado (0-Não, 1-Sim) |
| `TaskOwner.sipuser` | texto | Usuário SIP |
| `TaskOwner.maxchats` | número | Máximo de chats simultâneos |
| `TaskOwner.chatenabled` | número | Chat habilitado |
| `TaskOwner.tasksenabled` | número | Tarefas habilitadas |
| `TaskOwner.tasksmonitor` | número | Monitor de tarefas habilitado |
| `TaskOwner.enablesoftphone` | número | Softphone habilitado |
| `TaskOwner.enabletwofa` | número | 2FA habilitado |
| `TaskOwner.autologin` | número | Auto-login habilitado (0-Não, 1-Sim) |
| `TaskOwner.allcontactsgroups` | número | Acesso a todos os grupos de contatos (0-Não, 1-Sim) |
| `TaskOwner.contactsgroups` | texto | Array JSON de IDs de grupos de contatos |
| `TaskOwner.tags` | texto | Array JSON de strings com filtros/tags |
| `TaskOwner.hasTag` | sim/não | Verifica se o item possui a etiqueta cujo ID foi especificado |
| `TaskOwner.hasContactGroups` | sim/não | Verifica se o item possui o grupo de contatos cujo ID foi especificado |
| `TaskOwner.hasAnyContactGroups` | número | Verifica se usuário tem algum grupo de contato |
| `TaskOwner.hasAnyTags` | número | Verifica se usuário tem alguma tag |
| `TaskOwner.contactGroupsCount` | número | Quantidade de grupos de contatos do usuário |
| `TaskOwner.tagsCount` | número | Quantidade de tags do usuário |
| `TaskOwner.chattma` | número | TMA de chat - tempo total (segundos) |
| `TaskOwner.chattmaa` | número | TMA de chat - tempo atribuído (segundos) |
| `TaskOwner.chattmpr` | número | TMPR de chat - tempo total (segundos) |
| `TaskOwner.chattmpra` | número | TMPR de chat - tempo atribuído (segundos) |
| `TaskOwner.calltma` | número | TMA de chamadas (segundos) |
| `TaskOwner.canaccessabandoned` | número | Pode acessar abandonados |
| `TaskOwner.cancreatecampaigns` | número | Pode criar campanhas |
| `TaskOwner.candropqueuecall` | número | Pode derrubar chamada da fila |
| `TaskOwner.canrequestaisummary` | número | Pode solicitar resumo IA |
| `TaskOwner.canseechatssummary` | número | Pode ver resumo de chats |
| `TaskOwner.canchangeexten` | número | Pode trocar ramal |
| `TaskOwner.canreopenchat` | número | Pode reabrir chat próprio |
| `TaskOwner.canreopenotherschat` | número | Pode reabrir chat de outros |
| `TaskOwner.canuseinternalchat` | número | Pode usar chat interno |
| `TaskOwner.canopennewchat` | número | Pode abrir novo chat |
| `TaskOwner.candownloadchat` | número | Pode baixar histórico de chat |
| `TaskOwner.canexportchat` | número | Pode exportar chat |
| `TaskOwner.canaccesschatgroups` | número | Pode acessar grupos de chat |
| `TaskOwner.canreadhistorymessages` | número | Pode ler mensagens históricas |
| `TaskOwner.limitpulledchats` | número | Limitar chats puxados |
| `TaskOwner.ignorelimitsforblockedchats` | número | Ignorar limites para chats bloqueados |
| `TaskOwner.keeponline` | número | Manter online |
| `TaskOwner.cancreatetasksforeveryone` | número | Pode criar tarefas para qualquer um |
| `TaskOwner.canchangepreferredagents` | número | Pode alterar agentes preferenciais |
| `TaskOwner.forcesurvey` | número | Forçar pesquisa |
| `TaskOwner.caneditgallery` | número | Pode editar galeria |
| `TaskOwner.caneditfaq` | número | Pode editar FAQ |
| `TaskOwner.caneditnews` | número | Pode editar notícias |
| `TaskOwner.caneditcatalog` | número | Pode editar catálogo |
| `TaskOwner.caneditextensions` | número | Pode editar extensões |
| `TaskOwner.showscoreondashboard` | número | Mostrar score no dashboard |
| `TaskOwner.locklogout` | número | Bloquear logout |
| `TaskOwner.pullincludesonwaitinglist` | número | Puxar incluindo lista de espera |
| `TaskOwner.canchoosechattopull` | número | Pode escolher chat para puxar |
| `TaskOwner.canusecopilot` | número | Pode usar copiloto IA |
| `TaskOwner.allowcopilotscheduler` | número | Permitir agendamento de copiloto |
| `TaskOwner.enablesupfunctions` | número | Funções de supervisor habilitadas |
| `TaskOwner.passworddate` | data/hora | Data da última alteração de senha |
| `TaskOwner.createdAt` | data/hora | Data de criação |
| `TaskOwner.updatedAt` | data/hora | Data de atualização |
| `TaskOwner.wanumber` | texto | Número WhatsApp |
| `TaskOwner.waid` | texto | WhatsApp ID |
| `TaskOwner.fk_visualgroup` | número | ID do grupo visual |
| `TaskOwner.preferredqueue` | número | ID da fila preferencial |
| `TaskOwner.chatsrespondedtoday` | número | Chats respondidos hoje |
| `TaskOwner.aisummarycounts` | número | Contagem de resumos IA |
| `TaskOwner.aisuggestionscount` | número | Contagem de sugestões IA |
| `TaskOwner.copilotqueue` | número | Fila do copiloto |
| `TaskOwner.lastcounterreset` | número | Último reset dos contadores (timestamp) |

### TaskResponsibles

**Tarefas -> Responsáveis** — 21 medidas e 71 dimensões.

Usuarios atribuidos como responsaveis pela execucao da tarefa. Uma tarefa pode ter multiplos responsaveis.

| Medida | Agregação | O que representa |
|---|---|---|
| `TaskResponsibles.count` | contagem de registros | Total de usuários ativos |
| `TaskResponsibles.countActive` | contagem de registros | Usuários ativos |
| `TaskResponsibles.countInactive` | contagem de registros | Usuários inativos |
| `TaskResponsibles.countAdmins` | contagem de registros | Administradores |
| `TaskResponsibles.countSupervisors` | contagem de registros | Supervisores, incluindo agentes com permissão |
| `TaskResponsibles.countAgents` | contagem de registros | Agentes |
| `TaskResponsibles.countLocked` | contagem de registros | Usuários bloqueados |
| `TaskResponsibles.avgChatsToday` | média | Média de chats por usuário hoje |
| `TaskResponsibles.totalChatsToday` | soma | Total de chats hoje |
| `TaskResponsibles.avgCallsToday` | média | Média de chamadas por usuário hoje |
| `TaskResponsibles.totalCallsToday` | soma | Total de chamadas hoje |
| `TaskResponsibles.avgMaxChats` | média | Média de limite de chats simultâneos |
| `TaskResponsibles.countWithWeakPassword` | contagem de registros | Usuários com senha fraca |
| `TaskResponsibles.countWith2FA` | contagem de registros | Usuários com autenticação de 2 fatores |
| `TaskResponsibles.avgChatTMA` | média | Tempo médio de atendimento de chat (total) em segundos |
| `TaskResponsibles.avgChatTMAA` | média | Tempo médio de atendimento de chat (atribuído) em segundos |
| `TaskResponsibles.avgChatTMPR` | média | Tempo médio de primeira resposta de chat (total) em segundos |
| `TaskResponsibles.avgChatTMPRA` | média | Tempo médio de primeira resposta de chat (atribuído) em segundos |
| `TaskResponsibles.avgCallTMA` | média | Tempo médio de atendimento de chamadas em segundos |
| `TaskResponsibles.countWithAutoLogin` | contagem de registros | Usuários com auto-login habilitado |
| `TaskResponsibles.countWithAllContactsGroups` | contagem de registros | Usuários com acesso a todos os grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `TaskResponsibles.id` oculta no editor | número | — |
| `TaskResponsibles.username` | texto | Nome de usuário |
| `TaskResponsibles.fullname` | texto | Nome completo |
| `TaskResponsibles.type` | número | Tipo (0-Admin, 1-Supervisor, 2-Agente) |
| `TaskResponsibles.locked` | número | Bloqueado (0-Não, 1-Sim) |
| `TaskResponsibles.sipuser` | texto | Usuário SIP |
| `TaskResponsibles.maxchats` | número | Máximo de chats simultâneos |
| `TaskResponsibles.chatenabled` | número | Chat habilitado |
| `TaskResponsibles.tasksenabled` | número | Tarefas habilitadas |
| `TaskResponsibles.tasksmonitor` | número | Monitor de tarefas habilitado |
| `TaskResponsibles.enablesoftphone` | número | Softphone habilitado |
| `TaskResponsibles.enabletwofa` | número | 2FA habilitado |
| `TaskResponsibles.autologin` | número | Auto-login habilitado (0-Não, 1-Sim) |
| `TaskResponsibles.allcontactsgroups` | número | Acesso a todos os grupos de contatos (0-Não, 1-Sim) |
| `TaskResponsibles.contactsgroups` | texto | Array JSON de IDs de grupos de contatos |
| `TaskResponsibles.tags` | texto | Array JSON de strings com filtros/tags |
| `TaskResponsibles.hasTag` | sim/não | Verifica se o item possui a etiqueta cujo ID foi especificado |
| `TaskResponsibles.hasContactGroups` | sim/não | Verifica se o item possui o grupo de contatos cujo ID foi especificado |
| `TaskResponsibles.hasAnyContactGroups` | número | Verifica se usuário tem algum grupo de contato |
| `TaskResponsibles.hasAnyTags` | número | Verifica se usuário tem alguma tag |
| `TaskResponsibles.contactGroupsCount` | número | Quantidade de grupos de contatos do usuário |
| `TaskResponsibles.tagsCount` | número | Quantidade de tags do usuário |
| `TaskResponsibles.chattma` | número | TMA de chat - tempo total (segundos) |
| `TaskResponsibles.chattmaa` | número | TMA de chat - tempo atribuído (segundos) |
| `TaskResponsibles.chattmpr` | número | TMPR de chat - tempo total (segundos) |
| `TaskResponsibles.chattmpra` | número | TMPR de chat - tempo atribuído (segundos) |
| `TaskResponsibles.calltma` | número | TMA de chamadas (segundos) |
| `TaskResponsibles.canaccessabandoned` | número | Pode acessar abandonados |
| `TaskResponsibles.cancreatecampaigns` | número | Pode criar campanhas |
| `TaskResponsibles.candropqueuecall` | número | Pode derrubar chamada da fila |
| `TaskResponsibles.canrequestaisummary` | número | Pode solicitar resumo IA |
| `TaskResponsibles.canseechatssummary` | número | Pode ver resumo de chats |
| `TaskResponsibles.canchangeexten` | número | Pode trocar ramal |
| `TaskResponsibles.canreopenchat` | número | Pode reabrir chat próprio |
| `TaskResponsibles.canreopenotherschat` | número | Pode reabrir chat de outros |
| `TaskResponsibles.canuseinternalchat` | número | Pode usar chat interno |
| `TaskResponsibles.canopennewchat` | número | Pode abrir novo chat |
| `TaskResponsibles.candownloadchat` | número | Pode baixar histórico de chat |
| `TaskResponsibles.canexportchat` | número | Pode exportar chat |
| `TaskResponsibles.canaccesschatgroups` | número | Pode acessar grupos de chat |
| `TaskResponsibles.canreadhistorymessages` | número | Pode ler mensagens históricas |
| `TaskResponsibles.limitpulledchats` | número | Limitar chats puxados |
| `TaskResponsibles.ignorelimitsforblockedchats` | número | Ignorar limites para chats bloqueados |
| `TaskResponsibles.keeponline` | número | Manter online |
| `TaskResponsibles.cancreatetasksforeveryone` | número | Pode criar tarefas para qualquer um |
| `TaskResponsibles.canchangepreferredagents` | número | Pode alterar agentes preferenciais |
| `TaskResponsibles.forcesurvey` | número | Forçar pesquisa |
| `TaskResponsibles.caneditgallery` | número | Pode editar galeria |
| `TaskResponsibles.caneditfaq` | número | Pode editar FAQ |
| `TaskResponsibles.caneditnews` | número | Pode editar notícias |
| `TaskResponsibles.caneditcatalog` | número | Pode editar catálogo |
| `TaskResponsibles.caneditextensions` | número | Pode editar extensões |
| `TaskResponsibles.showscoreondashboard` | número | Mostrar score no dashboard |
| `TaskResponsibles.locklogout` | número | Bloquear logout |
| `TaskResponsibles.pullincludesonwaitinglist` | número | Puxar incluindo lista de espera |
| `TaskResponsibles.canchoosechattopull` | número | Pode escolher chat para puxar |
| `TaskResponsibles.canusecopilot` | número | Pode usar copiloto IA |
| `TaskResponsibles.allowcopilotscheduler` | número | Permitir agendamento de copiloto |
| `TaskResponsibles.enablesupfunctions` | número | Funções de supervisor habilitadas |
| `TaskResponsibles.passworddate` | data/hora | Data da última alteração de senha |
| `TaskResponsibles.createdAt` | data/hora | Data de criação |
| `TaskResponsibles.updatedAt` | data/hora | Data de atualização |
| `TaskResponsibles.wanumber` | texto | Número WhatsApp |
| `TaskResponsibles.waid` | texto | WhatsApp ID |
| `TaskResponsibles.fk_visualgroup` | número | ID do grupo visual |
| `TaskResponsibles.preferredqueue` | número | ID da fila preferencial |
| `TaskResponsibles.chatsrespondedtoday` | número | Chats respondidos hoje |
| `TaskResponsibles.aisummarycounts` | número | Contagem de resumos IA |
| `TaskResponsibles.aisuggestionscount` | número | Contagem de sugestões IA |
| `TaskResponsibles.copilotqueue` | número | Fila do copiloto |
| `TaskResponsibles.lastcounterreset` | número | Último reset dos contadores (timestamp) |

### Tasks

**Tasks** — 13 medidas e 18 dimensões.

| Medida | Agregação | O que representa |
|---|---|---|
| `Tasks.count` | contagem de registros | Total de tarefas |
| `Tasks.countPending` | contagem de registros | Tarefas paradas |
| `Tasks.countInProgress` | contagem de registros | Tarefas em progresso |
| `Tasks.countCompleted` | contagem de registros | Tarefas concluídas |
| `Tasks.countOverdue` | contagem de registros | Tarefas atrasadas |
| `Tasks.avgProgress` | média | Progresso médio das tarefas (%) |
| `Tasks.avgCompletionTime` | média | Tempo médio de conclusão (segundos) |
| `Tasks.totalTime` | soma | Tempo total registrado (segundos) |
| `Tasks.avgTotalTime` | média | Tempo médio por tarefa (segundos) |
| `Tasks.countHighPriority` | contagem de registros | Tarefas de alta prioridade |
| `Tasks.countWithOpportunity` | contagem de registros | Tarefas vinculadas a oportunidades |
| `Tasks.countWithWatchers` | contagem de registros | Tarefas com observadores |
| `Tasks.countWithoutWatchers` | contagem de registros | Tarefas sem observadores |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Tasks.id` oculta no editor | número | — |
| `Tasks.title` | texto | Título da tarefa |
| `Tasks.description` | texto | Descrição |
| `Tasks.status` | número | Status (0-Parada, 1-Em progresso, 2-Concluída) |
| `Tasks.priority` | número | Prioridade (0-10) |
| `Tasks.progress` | número | Progresso (%) |
| `Tasks.type` | número | Tipo da tarefa |
| `Tasks.duedate` | data/hora | Data de vencimento |
| `Tasks.finishdate` | data/hora | Data de conclusão |
| `Tasks.createdAt` | data/hora | Data de criação |
| `Tasks.updatedAt` | data/hora | Data de atualização |
| `Tasks.order` | número | Ordem de exibição |
| `Tasks.checklist` | texto | Checklist (JSON) |
| `Tasks.alerts` | texto | Alertas (JSON) |
| `Tasks.schedulebegin` | data/hora | Início do agendamento |
| `Tasks.scheduleend` | data/hora | Fim do agendamento |
| `Tasks.action` | texto | Ação |
| `Tasks.actiondata` | texto | Dados da ação (JSON) |

### Taskscontacts

**Contatos por Tarefa** — 3 medidas e 5 dimensões.

Relacionamento many-to-many entre tarefas e contatos. Permite vincular tarefas a contatos especificos.

| Medida | Agregação | O que representa |
|---|---|---|
| `Taskscontacts.count` | contagem de registros | Total de relacionamentos tarefa-contato |
| `Taskscontacts.distinctTasks` | contagem de valores distintos | Total de tarefas distintas com contatos |
| `Taskscontacts.distinctContacts` | contagem de valores distintos | Total de contatos distintos em tarefas |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Taskscontacts.id` oculta no editor | número | — |
| `Taskscontacts.fkTask` | número | ID da tarefa |
| `Taskscontacts.fkContact` | número | ID do contato |
| `Taskscontacts.createdAt` | data/hora | Data de criacao |
| `Taskscontacts.updatedAt` | data/hora | Data de atualizacao |

### Tasksfiles

**Arquivos por Tarefa** — 1 medidas e 4 dimensões.

Relacionamento many-to-many entre tarefas e arquivos. Permite vincular documentos, imagens e outros arquivos às tarefas do sistema.

| Medida | Agregação | O que representa |
|---|---|---|
| `Tasksfiles.count` | contagem de registros | Total de arquivos vinculados a tarefas |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Tasksfiles.id` oculta no editor | número | — |
| `Tasksfiles.fkTask` | número | ID da tarefa |
| `Tasksfiles.fkFile` | número | ID do arquivo |
| `Tasksfiles.description` | texto | Descrição do arquivo |

### Taskstags

**Etiquetas por Tarefa** — 3 medidas e 3 dimensões.

Relacionamento many-to-many entre tarefas e etiquetas. Permite categorizar e organizar tarefas usando tags para facilitar filtragem e busca.

| Medida | Agregação | O que representa |
|---|---|---|
| `Taskstags.count` | contagem de registros | Total de relacionamentos tarefa-tag |
| `Taskstags.distinctTasks` | contagem de valores distintos | Total de tarefas distintas com tags |
| `Taskstags.distinctTags` | contagem de valores distintos | Total de tags distintas em tarefas |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Taskstags.id` oculta no editor | número | — |
| `Taskstags.fkTask` | número | ID da tarefa |
| `Taskstags.fkTag` | número | ID da tag |

### Taskstimes

**Apontamentos de Tempo** — 5 medidas e 9 dimensões.

Registro de horas trabalhadas em tarefas. Permite aos usuarios apontar o tempo dedicado a cada tarefa, com horario de inicio/fim e descricao do trabalho realizado.

| Medida | Agregação | O que representa |
|---|---|---|
| `Taskstimes.count` | contagem de registros | Total de apontamentos |
| `Taskstimes.totalTime` | soma | Tempo total apontado em minutos |
| `Taskstimes.avgTime` | média | Tempo médio por apontamento em minutos |
| `Taskstimes.distinctTasks` | contagem de valores distintos | Total de tarefas distintas com apontamento |
| `Taskstimes.distinctUsers` | contagem de valores distintos | Total de usuários distintos que apontaram horas |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Taskstimes.id` oculta no editor | número | — |
| `Taskstimes.fkTask` | número | ID da tarefa |
| `Taskstimes.fkUser` | número | ID do usuário |
| `Taskstimes.time` | número | Tempo em minutos |
| `Taskstimes.description` | texto | Descrição do apontamento |
| `Taskstimes.createdAt` | data/hora | Data de criação |
| `Taskstimes.starttime` | data/hora | Data/hora de início |
| `Taskstimes.endtime` | data/hora | Data/hora de término |
| `Taskstimes.totaltime` | número | Tempo total em minutos |

### Tasksusers

**Responsaveis por Tarefa** — 3 medidas e 3 dimensões.

Relacionamento many-to-many entre tarefas e usuarios responsaveis. Permite atribuir multiplos responsaveis a uma mesma tarefa para trabalho colaborativo.

| Medida | Agregação | O que representa |
|---|---|---|
| `Tasksusers.count` | contagem de registros | Total de relacionamentos tarefa-usuário |
| `Tasksusers.distinctTasks` | contagem de valores distintos | Total de tarefas distintas |
| `Tasksusers.distinctUsers` | contagem de valores distintos | Total de usuários distintos responsáveis |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Tasksusers.id` oculta no editor | número | — |
| `Tasksusers.fkTask` | número | ID da tarefa |
| `Tasksusers.fkUser` | número | ID do usuário |

### Users

**Usuarios** — 21 medidas e 71 dimensões.

Usuarios do sistema incluindo administradores, supervisores e agentes. Contem informacoes de perfil, permissoes, configuracoes e metricas de desempenho como TMA (Tempo Medio de Atendimento) e TMPR (Tempo Medio de Primeira Resposta).

| Medida | Agregação | O que representa |
|---|---|---|
| `Users.count` | contagem de registros | Total de usuários ativos |
| `Users.countActive` | contagem de registros | Usuários ativos |
| `Users.countInactive` | contagem de registros | Usuários inativos |
| `Users.countAdmins` | contagem de registros | Administradores |
| `Users.countSupervisors` | contagem de registros | Supervisores, incluindo agentes com permissão |
| `Users.countAgents` | contagem de registros | Agentes |
| `Users.countLocked` | contagem de registros | Usuários bloqueados |
| `Users.avgChatsToday` | média | Média de chats por usuário hoje |
| `Users.totalChatsToday` | soma | Total de chats hoje |
| `Users.avgCallsToday` | média | Média de chamadas por usuário hoje |
| `Users.totalCallsToday` | soma | Total de chamadas hoje |
| `Users.avgMaxChats` | média | Média de limite de chats simultâneos |
| `Users.countWithWeakPassword` | contagem de registros | Usuários com senha fraca |
| `Users.countWith2FA` | contagem de registros | Usuários com autenticação de 2 fatores |
| `Users.avgChatTMA` | média | Tempo médio de atendimento de chat (total) em segundos |
| `Users.avgChatTMAA` | média | Tempo médio de atendimento de chat (atribuído) em segundos |
| `Users.avgChatTMPR` | média | Tempo médio de primeira resposta de chat (total) em segundos |
| `Users.avgChatTMPRA` | média | Tempo médio de primeira resposta de chat (atribuído) em segundos |
| `Users.avgCallTMA` | média | Tempo médio de atendimento de chamadas em segundos |
| `Users.countWithAutoLogin` | contagem de registros | Usuários com auto-login habilitado |
| `Users.countWithAllContactsGroups` | contagem de registros | Usuários com acesso a todos os grupos de contatos |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Users.id` oculta no editor | número | — |
| `Users.username` | texto | Nome de usuário |
| `Users.fullname` | texto | Nome completo |
| `Users.type` | número | Tipo (0-Admin, 1-Supervisor, 2-Agente) |
| `Users.locked` | número | Bloqueado (0-Não, 1-Sim) |
| `Users.sipuser` | texto | Usuário SIP |
| `Users.maxchats` | número | Máximo de chats simultâneos |
| `Users.chatenabled` | número | Chat habilitado |
| `Users.tasksenabled` | número | Tarefas habilitadas |
| `Users.tasksmonitor` | número | Monitor de tarefas habilitado |
| `Users.enablesoftphone` | número | Softphone habilitado |
| `Users.enabletwofa` | número | 2FA habilitado |
| `Users.autologin` | número | Auto-login habilitado (0-Não, 1-Sim) |
| `Users.allcontactsgroups` | número | Acesso a todos os grupos de contatos (0-Não, 1-Sim) |
| `Users.contactsgroups` | texto | Array JSON de IDs de grupos de contatos |
| `Users.tags` | texto | Array JSON de strings com filtros/tags |
| `Users.hasTag` | sim/não | Verifica se o item possui a etiqueta cujo ID foi especificado |
| `Users.hasContactGroups` | sim/não | Verifica se o item possui o grupo de contatos cujo ID foi especificado |
| `Users.hasAnyContactGroups` | número | Verifica se usuário tem algum grupo de contato |
| `Users.hasAnyTags` | número | Verifica se usuário tem alguma tag |
| `Users.contactGroupsCount` | número | Quantidade de grupos de contatos do usuário |
| `Users.tagsCount` | número | Quantidade de tags do usuário |
| `Users.chattma` | número | TMA de chat - tempo total (segundos) |
| `Users.chattmaa` | número | TMA de chat - tempo atribuído (segundos) |
| `Users.chattmpr` | número | TMPR de chat - tempo total (segundos) |
| `Users.chattmpra` | número | TMPR de chat - tempo atribuído (segundos) |
| `Users.calltma` | número | TMA de chamadas (segundos) |
| `Users.canaccessabandoned` | número | Pode acessar abandonados |
| `Users.cancreatecampaigns` | número | Pode criar campanhas |
| `Users.candropqueuecall` | número | Pode derrubar chamada da fila |
| `Users.canrequestaisummary` | número | Pode solicitar resumo IA |
| `Users.canseechatssummary` | número | Pode ver resumo de chats |
| `Users.canchangeexten` | número | Pode trocar ramal |
| `Users.canreopenchat` | número | Pode reabrir chat próprio |
| `Users.canreopenotherschat` | número | Pode reabrir chat de outros |
| `Users.canuseinternalchat` | número | Pode usar chat interno |
| `Users.canopennewchat` | número | Pode abrir novo chat |
| `Users.candownloadchat` | número | Pode baixar histórico de chat |
| `Users.canexportchat` | número | Pode exportar chat |
| `Users.canaccesschatgroups` | número | Pode acessar grupos de chat |
| `Users.canreadhistorymessages` | número | Pode ler mensagens históricas |
| `Users.limitpulledchats` | número | Limitar chats puxados |
| `Users.ignorelimitsforblockedchats` | número | Ignorar limites para chats bloqueados |
| `Users.keeponline` | número | Manter online |
| `Users.cancreatetasksforeveryone` | número | Pode criar tarefas para qualquer um |
| `Users.canchangepreferredagents` | número | Pode alterar agentes preferenciais |
| `Users.forcesurvey` | número | Forçar pesquisa |
| `Users.caneditgallery` | número | Pode editar galeria |
| `Users.caneditfaq` | número | Pode editar FAQ |
| `Users.caneditnews` | número | Pode editar notícias |
| `Users.caneditcatalog` | número | Pode editar catálogo |
| `Users.caneditextensions` | número | Pode editar extensões |
| `Users.showscoreondashboard` | número | Mostrar score no dashboard |
| `Users.locklogout` | número | Bloquear logout |
| `Users.pullincludesonwaitinglist` | número | Puxar incluindo lista de espera |
| `Users.canchoosechattopull` | número | Pode escolher chat para puxar |
| `Users.canusecopilot` | número | Pode usar copiloto IA |
| `Users.allowcopilotscheduler` | número | Permitir agendamento de copiloto |
| `Users.enablesupfunctions` | número | Funções de supervisor habilitadas |
| `Users.passworddate` | data/hora | Data da última alteração de senha |
| `Users.createdAt` | data/hora | Data de criação |
| `Users.updatedAt` | data/hora | Data de atualização |
| `Users.wanumber` | texto | Número WhatsApp |
| `Users.waid` | texto | WhatsApp ID |
| `Users.fk_visualgroup` | número | ID do grupo visual |
| `Users.preferredqueue` | número | ID da fila preferencial |
| `Users.chatsrespondedtoday` | número | Chats respondidos hoje |
| `Users.aisummarycounts` | número | Contagem de resumos IA |
| `Users.aisuggestionscount` | número | Contagem de sugestões IA |
| `Users.copilotqueue` | número | Fila do copiloto |
| `Users.lastcounterreset` | número | Último reset dos contadores (timestamp) |

### Visualgroup

**Grupos Visuais** — 1 medidas e 5 dimensões.

Grupos visuais para organizacao e categorizacao de usuarios no sistema. Usado para agrupar agentes em equipes ou departamentos.

| Medida | Agregação | O que representa |
|---|---|---|
| `Visualgroup.count` | contagem de registros | Total de grupos visuais |

**Dimensões**

| Dimensão | Tipo | O que representa |
|---|---|---|
| `Visualgroup.id` oculta no editor | número | — |
| `Visualgroup.name` | texto | Nome do grupo |
| `Visualgroup.description` | texto | Descricao do grupo |
| `Visualgroup.createdAt` | data/hora | Data de criacao |
| `Visualgroup.updatedAt` | data/hora | Data de atualizacao |

---

# Datastore: banco de dados próprio da instância

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/datastore.html*

**Resumo.** Um banco SQLite exclusivo da sua instância para guardar dados que o atendimento precisa consultar ou registrar — usado nos fluxos de URA e automação, nos relatórios personalizados, nos assistentes de IA e nas extensões.

## 1. Quando o Datastore resolve

O Datastore existe para o dado que não cabe no cadastro padrão do produto. Ele é um banco relacional completo, com tabelas, índices, visões e gatilhos, gravado no servidor da instância — não no navegador e não no seu ERP. Quem consulta não percebe que existe um SQL por trás: o fluxo recebe o resultado em variáveis comuns.

| Cenário | O que fica no Datastore | Onde é usado |
|---|---|---|
| Consultar limite ou saldo antes de liberar um pedido | Tabela de clientes com documento, limite, saldo e data de atualização | Elemento de consulta dentro da URA ou automação da fila |
| Estoque próprio por loja, que o catálogo do produto não controla | Tabela de estoque com código do item e quantidade por loja | Fluxo de pedido e relatório de reposição |
| Registrar cada solicitação que passa pelo robô, para auditoria | Tabela de log com protocolo, telefone de origem, etapa e horário | Elemento de escrita no fluxo; conferência em consulta SQL |
| Relatório que junta dado do atendimento com dado externo | Tabela carregada por script, indexada pelas chaves de junção | Elemento de relatório com fonte SQLite |
| Responder pergunta de negócio a um assistente de IA | Tabela com a métrica já consolidada | Ferramenta de Datastore do assistente |

> **Uma instância, um banco.** Não há bancos separados por fila ou por projeto: todas as tabelas convivem no mesmo arquivo, com o mesmo teto de tamanho. Um teste executado pela aba de consulta grava no banco real — planeje os nomes das tabelas com prefixo de assunto (`estoque_`, `crm_`, `log_`) para não colidir com o trabalho de outra equipe.

## 2. Onde fica na tela

A tela do Datastore fica em **Configurações › Datastore** — os dois elementos de fluxo que a usam dependem do pacote de relatórios personalizados da instância. A tela reúne o editor de consultas, a criação de tabelas e o consumo de espaço. Quando o pacote não está no plano, a rota não abre; quando o pacote está ativo mas nenhuma tabela foi criada, a tela explica que o arquivo nasce no primeiro `CREATE TABLE`.

*Figura: O editor abre com uma aba numerada (“Consulta 1”). **Executar** roda a instrução sob o cursor ou a seleção; **Executar tudo** roda o conteúdo inteiro; **Histórico** traz as execuções anteriores. No pé aparecem o uso contra o teto do plano e a data da última manutenção.*

- **Nova consulta** abre outra aba de SQL, sem apagar a anterior.
- **Nova tabela** abre um assistente de criação — útil para quem não quer escrever o `CREATE TABLE` à mão. O banco passa a existir na primeira tabela criada por qualquer um dos dois caminhos.
- **Consumo** mostra banco + WAL contra o teto; a manutenção automática aparece como “última manutenção”.

## 3. Estado do banco e ciclo de vida

Antes de qualquer outra coisa, vale saber o que existe. O estado responde cinco perguntas: o pacote está ligado? o arquivo já existe? quanto ocupa? quando houve manutenção? há banco na lixeira?

| Campo | O que significa na prática |
|---|---|
| `enabled` | O pacote “Relatórios personalizados e Datastore” está ligado na instância. Desligado, qualquer operação devolve `DATASTORE_001`. |
| `exists` | O arquivo foi criado. Falso significa que ainda não houve nenhum `CREATE` — e qualquer instrução que não seja `CREATE` responde `DATASTORE_002`. |
| `sizeBytes` / `walBytes` / `maxBytes` | Consumo do arquivo, do journal WAL e o teto do plano. Ao encostar no teto, escritas passam a ser recusadas com `DATASTORE_004` — recusa definitiva, não é lentidão. |
| `lastMaintenance` | Última manutenção automática (compactação/limpeza). Nulo quando nunca rodou. |
| `trash` | Banco guardado na lixeira porque o pacote ficou desligado há menos de 120 horas. Religar o pacote no prazo restaura o mesmo arquivo; passado o prazo, ele é descartado. |

## 4. O que o motor permite

É SQLite 3, com as travas abaixo. Elas valem igual para a tela, para os elementos de fluxo, para os relatórios, para os assistentes e para as extensões.

- **Permitido:** tabelas `STRICT` e `WITHOUT ROWID`, índices, visões, gatilhos, chaves estrangeiras, `json_each` para listas, expressões e funções nativas do SQLite.
- **Proibido em todo acesso:** `ATTACH` / `DETACH`, `VACUUM`, `load_extension`, PRAGMA de escrita (exceto `foreign_keys` e `defer_foreign_keys` ) e qualquer leitura de arquivo do servidor.
- **Reservado ao sistema:** tabelas e objetos com prefixo `_omni_` e `sqlite_` não podem ser lidos nem alterados.
- **Concorrência:** uma operação de escrita por vez. Chamadas simultâneas esperam a vez; passando do tempo, recebem `DATASTORE_009` (ocupado, tente de novo).

## 5. Preparar o banco com um script

A preparação (criar tabelas, índices, visões, gatilhos) é feita pelo elemento **Script do Datastore** (`datastoreScript`, tipo 159) ou pelo assistente “Nova tabela”. O elemento aceita várias instruções separadas por ponto e vírgula e roda tudo dentro de uma transação aberta por ele: se uma instrução falhar, nenhuma é gravada. Por isso `BEGIN`, `COMMIT` e `ROLLBACK` no nível do script são recusados — a transação já é dele.

```
preparar_estoque: datastoreScript resultVariableName="setup" sql="
CREATE TABLE IF NOT EXISTS estoque_loja (
  loja      TEXT NOT NULL,
  sku       TEXT NOT NULL,
  quantidade INTEGER NOT NULL DEFAULT 0,
  atualizado_em TEXT DEFAULT (datetime('now')),
  PRIMARY KEY (loja, sku)
) STRICT;
CREATE INDEX IF NOT EXISTS estoque_sku ON estoque_loja(sku);
"
-> fim
```

- Não use variáveis nem parâmetros aqui: `{{...}}` no campo `sql` é recusado na gravação. Dado do atendimento entra pelo elemento de consulta, sempre como parâmetro.
- Escreva com `IF NOT EXISTS` / `IF EXISTS` para o script poder rodar de novo sem erro.
- O uso típico é uma automação executada uma única vez, ou um elemento no início da URA que garante a estrutura antes de consultar.
- O resultado traz `setup_changes` (linhas alteradas) e `setup_error` (vazio em sucesso).

## 6. Consultar e gravar dentro do fluxo

O elemento **Consultar o Datastore** (`datastoreQuery`, tipo 158) executa *uma* instrução: `SELECT` (inclusive `WITH`), `INSERT`, `UPDATE`, `DELETE`, upsert com `ON CONFLICT` e `RETURNING`. Não executa DDL nem controle de transação — para isso existe o script. O elemento tem **saída única**: o fluxo sempre segue, e o desfecho é lido nas variáveis.

A regra que evita a maior parte dos defeitos: **valor de variável nunca entra no texto do SQL**. Escreva o marcador (`:nome`, `@nome`, `$nome`) e informe o valor em `params`. O conteúdo — inclusive texto digitado pelo cliente — é ligado ao prepared statement e não pode virar SQL.

```
consulta_limite: datastoreQuery sql="SELECT limite, saldo FROM clientes WHERE cpf = :cpf" params=[{name: "cpf", value: "{{chat_client_document}}"}] resultMode="first" resultVariableName="cliente"
confere_erro: varCondition value="{{cliente_error}}" {
  case falha_de_banco conditionOperator="!=" conditionValue="" {
    aviso_falha: message text="Não consegui consultar seu cadastro agora. Vou chamar um atendente."
    fim_falha: terminate reason="Falha no Datastore"
  }
  else {
    confere_cadastro: varCondition value="{{cliente_count}}" {
      case nao_encontrado conditionOperator="=" conditionValue="0" {
        aviso_sem_cadastro: message text="Não localizei seu cadastro. Vou chamar o time comercial."
        fim_sem_cadastro: terminate reason="Cliente sem cadastro"
      }
      else {
        responde: message text="Seu limite disponível é {{cliente.limite}}."
      }
    }
  }
}
```

| Campo | O que faz |
|---|---|
| `sql` | Uma instrução, até 50.000 caracteres. Sem `{{...}}`, sem DDL, sem `BEGIN`. |
| `params` | Até 50 valores. Todos com `name` (casando o marcador) ou todos posicionais com `?`, na ordem — não misture os dois. Um valor que é exatamente uma expressão mantém o tipo (número, texto, nulo; lista e objeto vão como texto JSON); com texto em volta vira texto. `type: "number"` força número (aceita vírgula decimal, vazio vira nulo) e `type: "text"` força texto. |
| `resultMode` | `rows` (padrão): lista de objetos, uma por linha, para percorrer com `loop` ou ler `{{nome[0].coluna}}`. `first`: objeto da primeira linha ( `{{nome.coluna}}` ). `value`: primeira coluna da primeira linha — ideal para `SELECT count(*)`. `none`: não grava resultado (escritas). |
| `maxRows` | Só no modo `rows`: 1 a 1000, padrão 100. Passou disso, corta e marca `_truncated`. |
| `resultVariableName` | Nome base das variáveis. Só letras sem acento, números e sublinhado, até 80 caracteres — e nenhum derivado pode coincidir com variável de sistema. |

Cada execução grava seis variáveis. Elas são reescritas sempre, mesmo quando a instrução falha — é isso que permite tratar o erro dentro do próprio fluxo:

| Variável | Conteúdo |
|---|---|
| `nome` | Resultado conforme o `resultMode`. |
| `nome_count` | Linhas lidas. Zero é o gatilho natural para o ramo “não encontrei”. |
| `nome_changes` | Linhas alteradas por `INSERT` / `UPDATE` / `DELETE`. |
| `nome_last_id` | Rowid da linha inserida; vazio quando não é `INSERT`. |
| `nome_truncated` | `1` quando havia mais linhas do que o limite. |
| `nome_error` | Vazio em sucesso, ou o código `DATASTORE_xxx` da falha. |

> **Monte o ramo de erro sempre.** Um `varCondition` sobre `{{nome_error}}` diferente de vazio separa falha de banco de “não encontrei”, que é `{{nome_count}}` igual a zero. Sem esse ramo, uma tabela inexistente e um cliente sem cadastro produzem a mesma mensagem para o cliente.

## 7. Exemplo completo: do zero ao atendimento que consulta o banco

O caso: uma loja quer que o cliente consulte, pelo WhatsApp, quantas peças de um SKU existem na loja dele. Se o SKU não estiver na tabela, a conversa vai para o time comercial.

1. **Crie a estrutura** em uma automação executada uma vez (ou pela aba de consulta): o script do item 5, com `estoque_loja (loja, sku, quantidade)`.
2. **Carregue os dados** com um script de carga — ou pela importação do seu ERP, gravando no mesmo formato. Sempre com `IF NOT EXISTS` quando o comando for de criação, e com `ON CONFLICT` quando a carga puder repetir.
3. **Na URA da fila**, colete a loja e o SKU do cliente ( `question` ou `options` ) e guarde nas variáveis que o fluxo já usa.
4. **Consulte** com `resultMode="value"` e `maxRows` desnecessário — o retorno é um número só:
  ```
  estoque: datastoreQuery sql="SELECT quantidade FROM estoque_loja WHERE loja = :loja AND sku = :sku" params=[{name: "loja", value: "{{loja_escolhida}}"}, {name: "sku", value: "{{sku_informado}}"}] resultMode="value" resultVariableName="qtd"
  ```
5. **Trate os três desfechos:** `qtd_error` diferente de vazio → mensagem técnica e transferência para suporte; `qtd_count` igual a zero → “não trabalho esse item nesta loja” e transferência para o comercial; caso contrário, responda com `{{qtd}}`.
6. **Registre a consulta** com um segundo elemento, agora de escrita, na mesma tabela de log: `INSERT INTO log_consulta (protocolo, sku, quantidade) VALUES (:p,:s,:q)` com `resultMode="none"`. O protocolo vem de `{{chat_protocol}}`.
7. **Confira no editor**: rode `SELECT * FROM log_consulta ORDER BY rowid DESC LIMIT 5` na aba de consulta. Se a linha do atendimento de teste aparece, o caminho inteiro está ligado.

## 8. Pela API e pelo MCP

As mesmas operações existem fora do fluxo, para carga, conferência e integração. A diferença de comportamento entre elas é o que evita acidente em produção.

| Ferramenta | O que faz | O que recusa |
|---|---|---|
| `datastore_status` | Estado do banco: existe, tamanho, teto, manutenção, lixeira. Não abre o banco. | — |
| `datastore_list_tables` | Tabelas e visões com número de colunas, índices, gatilhos, `STRICT` / `WITHOUT ROWID` e estimativa de linhas. | — |
| `datastore_describe_table` | Colunas (tipo, obrigatoriedade, padrão, chave), índices, chaves estrangeiras, gatilhos e o `CREATE` original. Nome exato, com a caixa como foi gravado. | Tabela inexistente. |
| `datastore_query` | Uma instrução de leitura: `SELECT`, `WITH... SELECT` e PRAGMA de leitura ( `table_info`, `index_list`, `foreign_key_list`, `quick_check` ). | Qualquer escrita, DDL ou transação — `DATASTORE_003`, recusado pelo motor. |
| `datastore_execute` | Acesso total: escrita, DDL, índices, visões, gatilhos, transações e também leitura. `multi: true` roda um script inteiro. | `ATTACH`, `VACUUM`, `load_extension`, PRAGMA de escrita e objetos `_omni_*` / `sqlite_*`. |
| `datastore_create_download_url` | URL de uso único, sem autenticação, válida por 10 minutos, para baixar uma cópia consistente do `.sqlite`. | Banco inexistente. |

- `datastore_query` devolve `columns`, `rows` (arrays na ordem das colunas), `rowCount` e `truncated`. O teto é `maxRows` (padrão 200, até 10.000) ou o tamanho da resposta — refine com `WHERE`, `LIMIT` e `OFFSET`.
- Inteiro fora do intervalo seguro do JavaScript vem como texto; `BLOB` vem como `{"$blob": base64}`; célula acima de 64 KB vem resumida em `{"$truncatedText"|"$truncatedBlob", "length"}` — leia em partes com `substr()`.
- Em `datastore_execute`, `params` vale para *uma* instrução: com `multi: true` ele não é aplicado. Transação deixada aberta é desfeita no fim e a resposta traz `rolledBack: true`.
- `DROP` e `DELETE` não têm desfazer. Antes de rodar em massa, baixe a cópia do banco pela URL de download.

## 9. Relatórios com fonte SQLite

Um elemento de relatório personalizado pode ter o Datastore como fonte, em vez de um cubo. Isso permite cruzar dado do atendimento com tabela própria sem sair da plataforma. A configuração vai no `dataConfig` do elemento:

```
{
  "source": "sqlite",
  "sqlite": {
    "sql": "SELECT l.loja, COUNT(*) AS consultas FROM log_consulta l WHERE l.dia BETWEEN :de AND :ate GROUP BY l.loja",
    "params": [
      {"name": "de",  "source": "filter", "filterKey": "periodo", "part": "from"},
      {"name": "ate", "source": "filter", "filterKey": "periodo", "part": "to"}
    ]
  }
}
```

- Uma única instrução de **leitura**. Escrita é recusada pelo motor.
- Parâmetros são **nomeados** ( `:nome`, `@nome`, `$nome` ) — `?` posicional não é aceito neste caminho.
- Cada parâmetro declara de onde vem o valor: `source: "filter"` com `filterKey` do filtro global do relatório, ou `source: "fixed"` com valor fixo.
- Do filtro de período, `part` escolhe o pedaço: `from` (primeiro dia), `to` (último dia, inclusive) ou `toExclusive` (dia seguinte — use com `<` ). Em faixa numérica, `min` / `max`; em seleção múltipla, `json` para usar `col IN (SELECT value FROM json_each(:filas))`; em seleção simples, `value`.
- `required: false` liga nulo quando o filtro está vazio; sem isso, o filtro é obrigatório.

> **Teste antes de gravar.** A ferramenta `reports_run_sql` executa o SQL de um elemento (ou de um relatório já gravado, por `id` e `elementId`) e devolve as colunas detectadas e as linhas. Envie `{sql, bindings, globalFilters}` para simular exatamente o que a tela faria, inclusive com os filtros preenchidos. Exige administrador e o pacote ligado.

## 10. Assistentes de IA e extensões

Dois consumidores pedem acesso explícito, cada um com o seu vocabulário.

**Assistente de IA** — a ferramenta `datastore` do assistente é configurada por quatro chaves e uma lista de tabelas:

| Chave | Padrão | Efeito |
|---|---|---|
| `readOnly` | 1 | Só leitura. Com 0, o assistente pode escrever. |
| `allowDDL` | 0 | Só tem efeito com `readOnly: 0`. Com tabelas restritas, libera apenas tabelas e índices da lista — sem visões nem gatilhos. |
| `allTables` | 0 | Falso = o assistente só enxerga as tabelas marcadas em `schema`. |
| `schema.tables[]` | — | `{name, enabled, description}`. O nome aceita prefixo curinga ( `estoque_*` ); a `description` é o que o modelo lê para decidir quando consultar. |

**Extensão** — a instalação recebe a concessão `datastoregrant`: `{access: "read" | "write" | "readwrite", ddl: boolean, tables: ["pedidos", "itens_*"]}`. `write` é só escrita (a extensão não lê); `ddl` libera criar e alterar estrutura; a lista de tabelas aceita prefixo. Sem concessão, a extensão não alcança o banco — e conceder mais do que a extensão precisa é o erro mais comum na instalação.

## 11. Códigos de erro

| Código | Significado | O que fazer |
|---|---|---|
| `DATASTORE_001` | Pacote desligado na instância | Falar com quem administra o plano |
| `DATASTORE_002` | Banco ainda não existe | Criar a primeira tabela (script ou “Nova tabela”) |
| `DATASTORE_003` | Instrução proibida | DDL/transação no elemento de consulta: mover para o script |
| `DATASTORE_004` | Teto de tamanho atingido | Recusa definitiva: limpar dados ou ampliar o plano |
| `DATASTORE_005` | Memória insuficiente | Consultar menos linhas/colunas por vez |
| `DATASTORE_006` | Tempo esgotado | Criar índice, restringir o `WHERE` |
| `DATASTORE_007` | Erro de SQL | Tabela/coluna inexistente, sintaxe, `UNIQUE` / `NOT NULL` — a mensagem do SQLite aparece na depuração |
| `DATASTORE_008` | Parâmetro ou configuração inválida | Conferir nomes, tipos e a quantidade (até 50) |
| `DATASTORE_009` | Ocupado | Repetir depois; evitar rajada de escritas |
| `DATASTORE_010` | Armazenamento indisponível | Problema de infraestrutura — reportar |
| `DATASTORE_011` | Resultado grande demais | Reduzir colunas, paginar |

## 12. Boas práticas

- **Índice nas colunas de busca.** Toda consulta feita em fluxo tem prazo curto; sem índice, uma tabela grande estoura em `DATASTORE_006` justamente no atendimento do cliente.
- **Nada de dado sensível sem necessidade.** Documento, telefone e e-mail no banco ficam fora do alcance das travas do cadastro de contatos. Se precisar guardar, guarde o mínimo e saiba quem tem acesso ao download do arquivo.
- **Não use o Datastore como fila.** Ele é um banco de consulta: para enfileirar trabalho, use tarefas, automações e parkings do próprio produto.
- **Cópia antes de mudança estrutural.** `ALTER` e `DROP` rodam de verdade. O download do banco é a única rede de segurança.
- **Uma transação por escrita em lote.** No script, o lote inteiro é atômico; no elemento de consulta, cada chamada é uma instrução — um laço de 500 itens é 500 idas ao banco.
- **Nome de tabela com assunto.** O banco é um só para a instância toda.

---
