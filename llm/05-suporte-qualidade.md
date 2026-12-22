# Manual Omnichannel — Suporte & Qualidade

> Tema 5 de 9 do Manual Omnichannel (AtenderBem / Habilis). Texto extraído das páginas publicadas em https://ivannhabilis.github.io/manual_atenderbem/ (o HTML equivalente traz as capturas de tela; este arquivo traz o conteúdo escrito).
> Capítulos neste arquivo: 5. Cada capítulo é uma página do site com o mesmo nome.

## Capítulos

- Tickets (Mesa de Ajuda e Configurações) — https://ivannhabilis.github.io/manual_atenderbem/tickets.html
- FAQ — Módulo de Tickets e Automações — https://ivannhabilis.github.io/manual_atenderbem/tickets-faq.html
- Pesquisas — https://ivannhabilis.github.io/manual_atenderbem/pesquisas.html
- Suporte Visual Remoto — https://ivannhabilis.github.io/manual_atenderbem/suporte-visual-remoto.html
- Suporte Operacional — https://ivannhabilis.github.io/manual_atenderbem/suporte-operacional.html

---

# Tickets (Mesa de Ajuda e Configurações)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/tickets.html*

**Resumo.** Guia operacional do quadro Kanban e manual técnico de parametrização de todos os 6 módulos administrativos de Tickets no AtenderBem.

> **Dúvidas frequentes?** Consulte o FAQ — Módulo de Tickets e Automações com as respostas às perguntas mais comuns dos usuários (níveis de atendimento, motivos, templates de e-mail, SLA, estágios e variáveis de automação).

*Figura: Quadro Kanban operacional: cartões organizados por status, contadores e filtros de triagem rápida.*

## 1. Visão geral da operação (Mesa de Ajuda)

O módulo de **Tickets** é o centro de resolução de demandas assíncronas e estruturadas da plataforma **AtenderBem**. Ele gerencia solicitações que dependem de prazos contratuais (SLA), análise técnica aprofundada, dependência de peças ou validações financeiras.

> **Omnichannel Integrado:** Um ticket pode nascer automaticamente a partir de um atendimento via WhatsApp/Telefonia ou ser criado manualmente pelo atendente através do botão `+` roxo no topo do painel.

## 2. Filtros de triagem e visualização

A barra superior do quadro Kanban oferece ferramentas para refinamento de visualização em tempo real:

| Filtro | Valores Possíveis | Finalidade Operacional |
|---|---|---|
| Classifications | Todas ou classificação específica | Segmenta por macro-departamento (ex.: Suporte Técnico, Financeiro, Comercial). |
| Reason | Todos ou motivo específico | Filtra pela causa-raiz do chamado (ex.: Troca de Peça, Cobrança Indevida). |
| Queue | Todas ou fila específica | Filtra os tickets atribuídos a uma fila de atendimento setorial. |
| Priority | Low, Medium, High, Critical | Ordena e destaca demandas pelo nível de urgência/impacto. |
| My tickets | Alternador (Toggle) | Exibe exclusivamente os chamados sob responsabilidade do usuário autenticado. |

## 3. Colunas de status no Kanban

Os chamados transitam horizontalmente pelas 5 colunas de status padrão:

- **Open (Azul):** Chamados novos aguardando atribuição de responsável ou triagem inicial.
- **In Progress (Amarelo):** Chamados em análise ativa pelo atendente ou técnico responsável.
- **Awaiting Resource (Roxo):** Chamado pausado aguardando liberação de terceiro, peça física, visita técnica ou outro departamento.
- **Awaiting Customer (Laranja):** Chamado pausado aguardando envio de evidências, fotos, documentos ou retorno do cliente.
- **Resolved (Verde):** Demanda totalmente solucionada e encerrada.

## 4. Anatomia do cartão de ticket

- **Código do Protocolo:** Identificador amigável (ex.: `TK-20260807-05115` ).
- **Responsável:** Nome do agente ou *"No agent"* (quando não distribuído).
- **Assunto / Título:** Resumo da necessidade do cliente.
- **Tags e Rótulos:** Motivo, prioridade e classificação associados.
- **Contador de SLA / Tempo decorrido:** Indicador de tempo aberto (ex.: `-42d 5h` ) e barra de progresso do prazo.
- **Engrenagem de Ações:** Menu para reatribuição, adição de notas internas, troca de status ou anexo de arquivos.

---

## 5. Guia Completo de Configurações Administrativas

O ecossistema de Tickets é configurado em **6 áreas administrativas dedicadas**. Abaixo está o detalhamento completo de cada tela, seus campos, regras e opções:

- 👥
  **1. Service Groups** (`/base/config/tickets-service-groups`) — Grupos de atendimento e equipes responsáveis.
- 🗂️
  **2. Classifications** (`/base/config/tickets-classifications`) — Categorias e macro-divisões dos tickets.
- 🎯
  **3. Reasons** (`/base/config/tickets-reasons`) — Motivos detalhados de abertura de chamados.
- ✉️
  **4. Email Config** (`/base/config/tickets-email-config`) — Servidor de e-mail, notificações e modelos automáticos.
- 🔄
  **5. Stage Flows** (`/base/config/tickets-stage-flows`) — Fluxos de etapas, transições de status e regras de movimentação.
- ⚙️
  **6. System Config** (`/base/config/tickets-system-config`) — Parâmetros globais, prefixo de protocolo, SLAs e automações.

### 5.1. Grupos de Atendimento (`/base/config/tickets-service-groups`)

Define quais grupos de atendentes respondem por quais tipos de demanda dentro da empresa.

| Campo / Parâmetro | Tipo | Descrição e Regra de Negócio |
|---|---|---|
| Group Name | Texto | Nome de identificação do grupo (ex.: Suporte Técnico N2, Backoffice Financeiro ). |
| Description | Texto longo | Finalidade e escopo de atuação da equipe. |
| Members (Usuários) | Multi-seleção | Lista de atendentes/usuários que fazem parte deste grupo. |
| Supervisors | Multi-seleção | Gestores que recebem alertas de SLA estourado e têm permissão de reatribuição forçada. |
| Routing Policy | Seleção | Política de distribuição entre membros: Manual (Pull), Round-Robin (Circular) ou Menor Carga (Least Busy). |
| Active | Booleano (On/Off) | Habilita ou desativa a disponibilidade do grupo para novos tickets. |

### 5.2. Classificações (`/base/config/tickets-classifications`)

As classificações são as grandes categorias que organizam os chamados para relatórios e direcionamento inicial.

| Campo / Parâmetro | Tipo | Descrição e Regra de Negócio |
|---|---|---|
| Classification Name | Texto | Nome da classificação (ex.: Garantia & Trocas, Dúvidas de Faturamento, Manutenção Preventiva ). |
| Color / Tag Style | Seletor de cor | Cor de destaque visual nos cartões do quadro Kanban. |
| Default Service Group | Seleção | Grupo de atendimento que recebe os tickets desta classificação por padrão. |
| Default Stage Flow | Seleção | Fluxo de etapas (esteira Kanban) associado a esta categoria de chamado. |
| Order / Weight | Numérico | Ordem de exibição nos menus suspensos dos operadores. |
| Status | Ativo / Inativo | Determina se a classificação aparece no formulário de criação de tickets. |

### 5.3. Motivos de Abertura (`/base/config/tickets-reasons`)

Subcategorias específicas vinculadas obrigatoriamente a uma Classificação pai.

| Campo / Parâmetro | Tipo | Descrição e Regra de Negócio |
|---|---|---|
| Classification | Seleção | Classificação pai à qual o motivo pertence. |
| Reason Name | Texto | Nome do motivo (ex.: Falha no Cabeçote Laser, Erro de Emissão de Nota Fiscal ). |
| Default Priority | Seleção | Prioridade atribuída automaticamente ao selecionar o motivo ( Low, Medium, High, Critical ). |
| Default SLA (Horas) | Numérico | Tempo limite customizado de resolução específico para este motivo. |
| Require Resolution Note | Booleano | Quando `True`, bloqueia a conclusão do ticket sem preenchimento da justificativa de solução. |
| Active | Booleano | Controla a disponibilidade do motivo no sistema. |

### 5.4. Configuração de E-mail de Tickets (`/base/config/tickets-email-config`)

Parametrização do canal de comunicação por e-mail para envio de comprovantes, respostas e alertas aos solicitantes.

| Opção / Seção | Tipo | Descrição e Regra |
|---|---|---|
| SMTP / Outgoing Server | Host/Port/Auth | Servidor de envio de e-mails (Host, Porta 587/465, TLS/SSL, Usuário e Senha). |
| Sender Name & Address | Texto / E-mail | Nome exibido (ex.: Suporte Central ) e e-mail remetente (ex.: `suporte@suaempresa.com.br` ). |
| IMAP / Inbound Ingestion | Host/Port/Auth | [Opcional] Leitura de caixa de entrada para criação automática de tickets a partir de e-mails recebidos. |
| Template: New Ticket | HTML / Tags | Modelo de e-mail enviado ao cliente quando um ticket é criado (contendo `{protocol}` e `{subject}` ). |
| Template: Ticket Updated | HTML / Tags | Notificação enviada ao cliente quando um atendente adiciona uma resposta pública. |
| Template: Ticket Resolved | HTML / Tags | E-mail de conclusão com resumo da solução e link para pesquisa de satisfação. |

### 5.5. Fluxos de Etapas (`/base/config/tickets-stage-flows`)

Configura o ciclo de vida e a esteira de estágios pela qual o chamado transita (a máquina de estados do Kanban).

| Recurso / Configuração | Tipo | Descrição e Regra de Transição |
|---|---|---|
| Flow Name | Texto | Nome do fluxo (ex.: Fluxo Padrão de Suporte, Fluxo de Garantia e Devolução ). |
| Stages (Etapas / Colunas) | Lista ordenada | Cadastro das colunas visíveis (ex.: Open, In Progress, Awaiting Resource, Awaiting Customer, Resolved ). |
| Stage Color & Type | Seleção | Define a cor da coluna e o tipo lógico ( Inicial, Em Andamento, Pausado, Finalizado ). |
| Allowed Transitions | Matriz de regras | Restringe para quais colunas um ticket pode ser arrastado a partir do estágio atual. |
| Mandatory Fields on Stage | Seleção de campos | Campos que devem estar obrigatoriamente preenchidos antes de mover o ticket para esta etapa. |

### 5.6. Configurações Gerais do Sistema (`/base/config/tickets-system-config`)

Parâmetros globais de comportamento do módulo de Tickets:

| Parâmetro Global | Valor Padrão / Tipo | Efeito no Sistema |
|---|---|---|
| Protocol Prefix | `TK` (Texto) | Prefixo dos números de protocolo gerados (ex.: `TK-YYYYMMDD-XXXXX` ). |
| Business Hours Schedule | Dias e Horários | Calendário operacional para cálculo de SLA (ex.: Segunda a Sexta, 08:00 às 18:00). |
| Pause SLA on Pending | Sim (Booleano) | Congela a contagem de SLA enquanto o ticket estiver em Awaiting Customer ou Awaiting Resource. |
| Auto-Close Inactive Days | 7 (Numérico) | Dias de inatividade em Awaiting Customer antes de encerrar o ticket automaticamente. |
| Allow Customer Reopen | Não (Booleano) | Define se o cliente pode reabrir um ticket após estar em Resolved respondendo à mensagem. |
| Max Attachment Size | 10 MB (Numérico) | Tamanho máximo permitido para upload de arquivos, fotos e laudos nos tickets. |

---

## 6. Estudo de Caso Prático: Configuração Completa na Ordem de Dependência

Abaixo está o roteiro de parametrização de uma central de atendimento técnica completa na ordem exata de dependência dos cadastros:

1. **Passo 1 — Configurar Parâmetros Gerais do Sistema (`tickets-system-config`):** Defina o prefixo de protocolo como `TK`, ative o congelamento de SLA em status de espera ( *Pause SLA on Pending = True* ) e configure o horário de atendimento comercial (Seg a Sex das 08h às 18h).
2. **Passo 2 — Configurar o Canal de E-mail (`tickets-email-config`):** Insira as credenciais SMTP de `suporte@suaempresa.com.br` e ative o envio automático do comprovante de abertura com a tag `{protocol}`.
3. **Passo 3 — Criar o Grupo de Atendimento (`tickets-service-groups`):** Crie o grupo *"Equipe Técnica de Campo"*, adicione os técnicos especialistas como membros e selecione a distribuição por *Menor Carga (Least Busy)*.
4. **Passo 4 — Definir o Fluxo de Etapas (`tickets-stage-flows`):** Crie o fluxo *"Atendimento Técnico Industrial"* contendo as etapas: *Open › Triagem Técnica › Aguardando Peça › Em Manutenção › Concluído*.
5. **Passo 5 — Cadastrar a Classificação (`tickets-classifications`):** Cadastre a classificação *"Assistência de Máquinas Laser"* (Cor Roxa), associando-a ao grupo *"Equipe Técnica de Campo"* e ao fluxo *"Atendimento Técnico Industrial"*.
6. **Passo 6 — Cadastrar os Motivos de Abertura (`tickets-reasons`):** Cadastre o motivo *"Substituição de Espelho Óptico"* (Prioridade: **High** | SLA: **8 horas** | Exigir nota de resolução: **Sim** ).

## 7. Resumo e Boas Práticas de Governança

> - **Ordem de Cadastro:** Sempre configure primeiro o *System Config* e os *Service Groups* antes de cadastrar *Classificações* e *Motivos*, pois os últimos dependem dos primeiros.
> - **SLA Justo:** Mantenha o congelamento de SLA ativado em status de pendência externa para que as métricas da equipe reflitam apenas o tempo de trabalho real.
> - **Obrigatoriedade de Resolução:** Ative sempre o campo *Require Resolution Note* nos motivos críticos para manter um histórico rico de base de conhecimento.

---

## 8. Novo Módulo de Tickets (versão 13): múltiplos tickets por atendimento

A partir da **versão 13** do sistema, o módulo de Tickets passou a operar em um novo modelo de fluxo de trabalho. No modelo anterior, cada atendimento gerava **um único protocolo**, o que limitava o histórico a um único canal e a um único assunto. No modelo atual, **um mesmo atendimento pode conter múltiplos tickets**: dentro de uma única conversa é possível isolar, categorizar e tratar demandas diferentes de forma individual e organizada.

> **Impacto operacional:** o protocolo deixa de ser sinônimo de "atendimento". Um cliente que abre três assuntos distintos no mesmo chat passa a ter três tickets, com SLAs, responsáveis, estágios e históricos independentes.

### 8.1. Como um ticket nasce dentro de uma conversa

1. **Pelo menu de contexto da mensagem (chat/WhatsApp):** Ao selecionar uma mensagem, o menu oferece as opções *Criar Ticket*, *Associar ticket* e *Meus assuntos*.
2. **Por "Meus assuntos":** Abre a lista de assuntos já configurados no sistema (classificação/motivo) para escolha do assunto exato antes da abertura.
3. **Pelo botão `+` do painel:** Criação manual direta na mesa de ajuda (descrita no capítulo 1).

> **Criar x Associar:** use *Criar Ticket* quando a demanda for um registro novo e *Associar ticket* quando a conversa atual deve ser vinculada a um chamado já existente.

---

## 9. Estruturação de Grupos de Serviço, Níveis de Atendimento e SLA

Complemento operacional ao capítulo 5.1: abaixo está o detalhamento dos controles de nível, vínculo de equipe e escalonamento disponíveis em `Configurações > Ticket > Grupos de Serviço`.

### 9.1. Níveis de atendimento (até 6)

- **Limite:** o sistema permite configurar **até 6 níveis de atendimento** por Grupo de Serviço.
- **Personalização de nomes:** os níveis padrão (N1, N2,...) podem ser renomeados clicando diretamente no campo de texto, para alinhar à nomenclatura da empresa (ex.: *Triagem*, *Sustentação* ).
- **Ativação e desativação:** cada nível possui uma chave seletora de habilitar/desabilitar.

> **Hierarquia estrita:** se um nível intermediário for desativado (por exemplo, o N2), **todos os níveis subsequentes (N3, N4,...) serão desativados automaticamente**. Planeje a estrutura de níveis antes de cadastrar.

### 9.2. Vincular a equipe: agentes e supervisores

| Ícone / Papel | Como funciona | Regra de prioridade |
|---|---|---|
| Agentes (ícone de usuário) | Clique no ícone do nível desejado para abrir a janela de busca e adicionar os atendentes, definindo uma prioridade numérica para cada um. | A distribuição de tickets prioriza os menores valores: prioridade 1 recebe antes de prioridade 2. |
| Supervisores (ícone de coroa) | Clique no ícone para selecionar os supervisores do nível. | Passam a ter visibilidade sobre o andamento de todas as demandas daquela etapa. |

### 9.3. Distribuição do SLA (%) e regras de passagem de nível

**Distribuição do SLA (%):** define a porcentagem de tempo que o ticket pode permanecer em cada nível. A soma de todos os níveis ativos deve totalizar **obrigatoriamente 100%**. O ajuste pode ser feito manualmente ou pelos botões *Distribuir SLA igualmente* e *Auto-distribuir SLA*. O tempo total em horas/minutos associado a essa porcentagem é puxado posteriormente na configuração de *Motivos*.

| Regra de Passagem de Nível | Comportamento |
|---|---|
| SLA Breach | O ticket é escalonado de forma automática para o próximo nível assim que a porcentagem de tempo do SLA atual for atingida. |
| Tempo Fixo | Permite estipular um tempo exato (em minutos/horas) para que o ticket mude de nível por conta própria. |
| Manual | A mudança de nível depende da ação direta do atendente ou do supervisor. |

## 10. Cadastro de Usuários: a aba Tickets (Agente e Supervisor)

Depois de estruturar o Grupo de Serviço, é necessário ajustar os limites e permissões individuais diretamente no cadastro de cada colaborador (`Configurações > Usuários`, pelo ícone de edição do agente ou supervisor).

### 10.1. Usuário do tipo "Agente" — aba Tickets

| Campo | Descrição e Regra de Negócio |
|---|---|
| Níveis de ticket | Exibe automaticamente os Grupos e Níveis aos quais este agente foi associado no Grupo de Serviço (ex.: Grupo teste > N1 - Triagem ). |
| Capacidade máxima de tickets | Número limite de atendimentos simultâneos que o agente pode receber. Ao atingir essa quantidade de tickets abertos, o sistema deixa de direcionar novas demandas para ele e passa para o próximo agente da fila de prioridade. |
| Filas de ticket | Seleção manual de quais filas específicas o agente estará logado para receber as demandas. |

### 10.2. Usuário do tipo "Supervisor" — aba Tickets

| Campo | Descrição e Regra de Negócio |
|---|---|
| Níveis supervisionados (tickets) | Define os níveis de atendimento que o supervisor poderá visualizar e gerenciar. Ele terá acesso a todos os tickets das filas pertencentes aos níveis selecionados. |
| Filas supervisionadas (tickets) | Define as filas de ticket específicas que o supervisor poderá visualizar e gerenciar, além das filas já herdadas pelos níveis acima. |

---

## 11. Motivos: formulário de cadastro e as cinco abas pós-cadastro

Complemento ao capítulo 5.3. Os **Motivos** representam o nível de maior especificidade da árvore de categorização de demandas, situando-se abaixo das Classificações: eles determinam o assunto exato do chamado para fins de roteamento e tratamento. Caminho: `Configurações > Ticket > Motivos`.

### 11.1. Parâmetros do formulário inicial

| Campo | Obrigatório | Descrição e Regra de Negócio |
|---|---|---|
| Nome do Motivo | Sim | Identificador textual que define o assunto da demanda (ex.: Dúvidas sobre planos, Reembolsos, Parcerias ). |
| Grupo de Atendimento | Sim | Grupo responsável pelo tratamento deste motivo, puxado diretamente das configurações de Grupos de Serviço. |
| Classificação | Sim | Vínculo com a classificação-mãe à qual este motivo pertence. |
| Prioridade | Não | Peso padrão de gravidade do ticket ao dar entrada no sistema (Baixa, Média, Alta ou Urgente). |
| Horário Comercial | Não | Vincula o motivo a um calendário de expediente predefinido, delimitando as regras de atendimento. |
| SLA 1ª Resposta (min) | Não | Prazo máximo, em minutos, para o primeiro retorno do agente ao cliente (ex.: meta de até 3 minutos para dúvidas sobre parcerias). |
| SLA Resolução (horas) | Não | Prazo máximo, em horas, para o encerramento do caso (ex.: teto de resolução fixado em 2 horas para o tema de parcerias). |

> **Regra de negócio crucial:** após a criação e o salvamento do Motivo, **não é permitido editar a Classificação nem o Grupo de Atendimento**. Valide esses vínculos antes de confirmar; os demais campos permanecem editáveis.

### 11.2. Submotivos

O sistema permite ramificações ainda mais profundas (submotivos) para refinar o diagnóstico. Exemplos: dentro do motivo *Parcerias*, incluir o submotivo *"Aceita o segmento X?"*; dentro de *Faturas*, segmentar por *"Valor maior/menor"* ou *"Data de vencimento"*.

### 11.3. Abas de refinamento operacional (pós-cadastro)

Ao acessar um Motivo já criado, o sistema libera **cinco abas** de refinamento:

### 11.3.1. Filas

Gerencia a distribuição técnica baseada nos níveis herdados do Grupo de Serviço associado.

- **Cálculo de Resolução:** o tempo de atendimento por nível é sugerido automaticamente de forma proporcional, cruzando o tempo total definido no motivo com as porcentagens de distribuição configuradas no Grupo de Serviço (ex.: SLA total de 8 horas fatiado em minutos para cada nível técnico).
- **Ajuste Manual:** o gestor pode alterar o tempo de resolução de um nível; o sistema recalcula imediatamente o saldo do SLA para evitar inconsistências com o grupo base.
- **Aplicar Resolução Sugerida pelo Grupo:** restaura o cálculo proporcional automatizado do sistema.
- **Modelos de Distribuição:** define o comportamento da fila para cada nível, independentemente: *Manual*, *Circular (Round Robin)*, *Menos Ocupado*, *Mais Ocioso* ou *Por Capacidade*.
- **Inclusão de Equipe Extra:** além dos agentes fixados no Grupo de Serviço, é possível adicionar usuários diretamente em cada nível técnico. Esses agentes não fazem parte do grupo base, mas são considerados pelo motor de distribuição exclusivamente quando o ticket der entrada com este motivo específico.

### 11.3.2. Alertas

Permite parametrizar gatilhos e avisos baseados no consumo do SLA do chamado. Exemplo prático: programar para que, assim que o tempo consumido atingir **50% da meta do Nível 1**, o sistema dispare uma automação de aviso preventiva para a supervisão.

### 11.3.3. Automação

Possibilita o desvio do fluxo padrão de automação. A automação definida nesta aba **anula e substitui** a da Classificação. Se a aba for mantida em branco, o sistema herda o comportamento da Classificação; se ambas estiverem vazias, nenhuma automação é executada.

### 11.3.4. E-mails

Configuração de templates de e-mail e notificações específicos para o assunto, sob efeito cascata (do mais específico ao mais geral): 1º Motivo → 2º Classificação → 3º Configuração Geral. Caso nenhuma das três instâncias possua dados, nenhuma notificação é enviada.

### 11.3.5. Estágios

Permite determinar um fluxo (Kanban) de estágios diferenciado e exclusivo para o assunto. Se nenhuma personalização for feita nesta aba, o ticket adota automaticamente a esteira de estágios configurada na Classificação.

---

## 12. Configurações Gerais do Módulo e Portal Público do Ticket

Caminho: `Configurações > Tickets > Configurações Gerais`. Complementa o capítulo 5.6 com os parâmetros de automação de fechamento, visibilidade e segurança.

| Parâmetro | Efeito no Sistema |
|---|---|
| Horas para auto-fechamento | Define o intervalo de tempo que o cliente possui para validar a resposta do ticket. Assim que um agente altera o status para "Resolvido", o cronômetro é iniciado; se o cliente não interagir, contestar ou solicitar a reabertura nesse prazo, o sistema realiza o encerramento definitivo (status "Fechado") de forma automatizada. |
| Visibilidade de Tickets fechados | Determina por quantas horas os chamados já encerrados continuam sendo exibidos no painel principal de atendimento. Indispensável para otimizar a performance e evitar poluição visual, mantendo o foco nas demandas ativas. |
| Portal público | Gerencia quais informações serão exibidas para o cliente final na URL externa de acompanhamento do ticket (por exemplo, ocultar ou exibir o nome do agente responsável, a prioridade do chamado ou classificações internas). |

### 12.1. Permissões e ações do ticket

Configuração que estabelece os limites e regras de manipulação dos tickets dentro do sistema.

| Permissão | Comportamento quando ativada |
|---|---|
| Permitir Supervisor Fechar Ticket Diretamente | Garante poder de moderação para que supervisores encerrem sumariamente chamados duplicados, falsos ou inválidos. |
| Exigir Comentário ao Marcar como Resolvido/Fechar | Obriga o agente a digitar uma justificativa textual detalhando a solução aplicada antes de alterar o status para resolvido ou fechado. |
| Mudar Status ao Receber Resposta do Cliente | Retira o ticket do status "Aguardando Cliente" de forma automática assim que o solicitante insere uma nova mensagem no portal público. |
| Permitir agentes visualizar e se auto distribuir tickets sem agentes em suas filas | Por padrão de segurança, agentes comuns enxergam apenas os chamados atribuídos a eles. Com a chave ativada, os operadores passam a ver todos os tickets sem dono que estejam nas filas em que possuem cadastro e podem clicar em "Puxar para mim" para realizar a autoatribuição voluntária. |

> **Limite da autoatribuição:** um agente comum **nunca** terá permissão para enxergar tickets que já estejam sob a responsabilidade de outro operador.

### 12.2. URL pública de acompanhamento

O portal externo do ticket é acessado por uma URL tokenizada, sem exigência de login, no formato:

```
https://app.atenderbem.com/absolute/external/ticketportal/external/public?token=SEU_TOKEN&id=ID_DO_TICKET&hash=SEU_HASH
```

Nesse portal o cliente pode visualizar o resumo do ticket (status, prioridade, classificação, motivo, datas de criação e atualização), ler a descrição, acompanhar os comentários, inserir novos comentários e responder às solicitações da equipe.

---

## 13. E-mails de Tickets: eventos, hierarquia e fila de envio

A funcionalidade de E-mails automatiza a comunicação entre o sistema e os clientes durante todo o ciclo de vida de um ticket, definindo modelos enviados automaticamente em eventos específicos.

### 13.1. Eventos de disparo

| Evento | Quando é enviado |
|---|---|
| Ticket Criado | Enviado ao cliente quando o ticket é aberto. |
| Ticket Resolvido | Enviado quando o ticket é marcado como resolvido. |
| Ticket Reaberto | Enviado quando o ticket é reaberto. |
| Comentário Adicionado | Enviado quando há nova interação. |
| Ticket Fechado | Enviado quando o ticket é encerrado. |

### 13.2. Hierarquia de configuração (efeito cascata)

1. **1º nível — Configuração do Motivo:** se existir um template configurado diretamente no motivo do ticket, ele é utilizado.
2. **2º nível — Configuração da Classificação:** sem configuração no motivo, o sistema usa o template definido na classificação.
3. **3º nível — Configuração Geral:** sem configuração específica, é usada a configuração padrão do grupo de atendimento.
4. **Sem configuração:** se nenhuma das configurações estiver definida, nenhum e-mail é enviado.

### 13.3. Modelos, variáveis e fila de envio

- **Modelos HTML:** devem estar previamente cadastrados em `Cadastro > Modelos HTML`. Para cada evento disponível, seleciona-se um modelo previamente cadastrado.
- **Variáveis do ticket:** os templates podem usar variáveis dinâmicas. Uma das principais é `ticket_tracking_url`, que gera automaticamente o link para o portal externo do ticket (ver capítulo 12.2).
- **Fila de envio:** define qual fila de e-mail será utilizada para disparar as mensagens, sendo responsável por enviar os e-mails, definir o remetente e gerenciar a comunicação automática.
- **Pré-requisito de contato:** o contato do cliente deve possuir endereço de e-mail cadastrado ( `Contatos > Cadastro do Cliente > Campo E-mail` ) para que o envio seja realizado com sucesso.

---

## 14. Estágios e Classificações: fluxo, transições e automações

Estágios e Classificações são responsáveis pela organização operacional dos tickets. A esteira de estágios (capítulo 5.5) representa o fluxo operacional que um ticket percorre desde a abertura até a conclusão.

### 14.1. Estágios

Exemplos de estágios: *Confirmação do Problema*, *Análise Técnica*, *Ajuste e Orientação*, *Report de Bug*, *Finalizado*.

1. **Criar um fluxo de estágios:** acesse `Tickets > Estágios`, clique em *Adicionar* e informe o nome do fluxo.
2. **Adicionar estágios:** para cada etapa, clique em *Adicionar Estágio*, informe o nome, defina uma cor identificadora e salve.
3. **Definir o estágio inicial:** apenas **um** estágio pode ser definido como inicial, e todo ticket criado inicia obrigatoriamente nesse estágio.
4. **Definir os estágios finais:** é possível possuir **múltiplos** estágios finais. Para isso, edite o estágio e marque a opção *Estágio Final*.
5. **Configurar as transições:** após criar os estágios, configure as movimentações permitidas em uma matriz de *Origem → Destino Permitido* (ex.: *Confirmação do Problema → Análise de Configuração*; *Análise de Configuração → Ajuste e Orientação*; *Análise de Configuração → Report Bug* ).

> **Regras das transições:** estágios finais não podem avançar; estágios finais podem retornar para etapas anteriores; o sistema só permite movimentações previamente configuradas.

### 14.2. Classificações

As classificações representam categorias macro de atendimento (ex.: *Financeiro*, *Comercial*, *Suporte Técnico*, *Implantação*, *Desenvolvimento*). Cada classificação pode possuir fluxos de estágio próprios, templates de e-mail específicos e automações específicas.

1. **Criar a classificação:** acesse `Tickets > Classificações`, clique em *Adicionar* e informe o nome.
2. **Associar o fluxo de estágios:** selecione qual fluxo de estágios será utilizado por essa classificação (ex.: classificação *Financeiro* → fluxo *Abertura, Análise Financeira, Resolução, Encerramento* ).
3. **Configurar automações:** as classificações permitem executar fluxos automáticos em eventos como *Criar Ticket*, *Alterar Status*, *Alterar Prioridade*, *Distribuir Ticket*, *Fechar Ticket* e *Reabrir Ticket* — por exemplo, notificar supervisor, atualizar CRM, enviar mensagem automática ou criar tarefas internas.
4. **Configurar templates de e-mail específicos:** quando configurados, substituem a configuração geral e são utilizados apenas para tickets daquela classificação.

> **Benefícios do uso combinado:** os estágios trazem controle do fluxo operacional, rastreabilidade dos atendimentos, padronização de processos e indicadores de desempenho mais precisos. As classificações trazem organização dos tipos de atendimento, segmentação de processos, personalização de automações e melhor gestão de SLA e comunicação.

---

## 15. Painel de Tickets e Relatórios Gerenciais

### 15.1. Painel operacional

Na rotina, a equipe utiliza o **Painel de Tickets**, que conta com visões em **Kanban** (dividido por status ou por estágios) e listagens em **Tabela**.

### 15.2. Dashboard gerencial

O Dashboard funciona como o painel de controle diário do gestor. Sua finalidade não é a análise histórica profunda (papel dos Relatórios), mas a tomada de decisão rápida e proativa.

| Indicador | O que revela |
|---|---|
| SLA Compliance | Medidor gráfico com o percentual atual de conformidade com os prazos de SLA da operação, permitindo identificar se a equipe está dentro da meta ou em tendência de violação. |
| Distribuição de Volumetria por Hora | Fluxo de abertura de tickets ao longo do dia — vital para dimensionamento da equipe e identificação de picos de demanda e ociosidade. |
| Top 10 Motivos de Chamados | Ranking dos temas que mais geram tickets, apontando demandas recorrentes que, corrigidas, reduzem o volume de chamados. |
| Volumetria por Canais | Segmenta o volume total de chamados por origem, ajudando a entender o comportamento dos usuários e otimizar os canais preferenciais. |

### 15.3. Relatórios analíticos

Os Administradores possuem acesso a uma gama completa de relatórios de tickets:

| Relatório | Conteúdo |
|---|---|
| SLA Detalhado | Conformidade de SLA e tempos de resposta, com visão consolidada do cumprimento de prazos da operação. |
| Performance Agentes | Avalia a produtividade e a qualidade individual da equipe. |
| Top Problemas | Relatório visual que mapeia a natureza das demandas da base de clientes. |
| Volumetria | Gráfico evolutivo da entrada de chamados ao longo dos dias, com filtro por canal (WhatsApp, Webchat, E-mail, URA) e tabela consolidada de total de tickets por status (Abertos, Resolvidos, Fechados, Aguardando Cliente etc.). |
| Top Clientes | Lista dos clientes que geram o maior volume de chamados. |
| Tickets Empresa | Tela gerencial estratégica para análise isolada de contas corporativas (B2B): um menu de seleção dinâmica filtra um parceiro/cliente específico para que o sistema consolide instantaneamente sua linha do tempo de demandas. |
| Histórico | Tabela em listagem bruta com o repositório de todos os chamados da plataforma, exibindo ID do Ticket, Nome do Contato, Assunto, Agente Responsável, Canal de Entrada, Prioridade, Status Atual, Data de Criação, Tempo exato de Resposta e a Porcentagem de SLA atingida. |
| Auditoria | Painel com linha do tempo imutável exibindo a Data/Hora exata, o Usuário logado, a Ação realizada e o Ticket afetado — transparência sobre quem fez o quê dentro da plataforma. |

---

## 16. Automações: payload configurável de cada bloco de ticket

Complemento ao capítulo 7 do FAQ — Módulo de Tickets e Automações, que lista os tipos e os nomes dos blocos. Abaixo estão os **campos que cada bloco expõe na janela "Configurar..."** do construtor visual, com exemplos reais de preenchimento.

| Tipo | Bloco | Campos do payload (exemplos de preenchimento) |
|---|---|---|
| 111 | Criar ticket | Assunto (obrigatório), Descrição (obrigatória), Motivo, chave Vincular ao contato do chat atual, chave Associar ao chat atual e Nome da variável de resultado (ex.: `novo_ticket` ). |
| 112 | Editar ticket | ID do ticket, Prioridade, Sub-motivo e Tags. Campos deixados vazios são ignorados e não alterados no ticket. |
| 113 | Buscar ticket | Chaves de busca (ID, número, telefone ou e-mail), filtro opcional por Classificação, chave para associar os tickets encontrados ao atendimento atual e Nome da variável de resultado. |
| 114 | Adicionar comentário | ID do ticket, Conteúdo do comentário e Tipo de comentário (ex.: Externo ). |
| 115 | Resolver ticket | ID do ticket, Comentário de resolução (obrigatório) e Tipo de mensagem (ex.: Externo ). Dispara os cronômetros de SLA de fechamento. |
| 116 | Atribuir ticket | ID do ticket, Tipo de atribuição (ex.: Agente específico ) e ID do agente. Alternativamente aceita o tipo de distribuição ( `assignType` ). |
| 117 | Escalar ticket | ID do ticket e Descrição/mensagem de escalação. |
| 118 | Reabrir ticket | ID do ticket e Mensagem de reabertura (opcional). |
| 119 | Aguardar cliente | ID do ticket e Mensagem de retorno. |
| 120 | Vincular contato ao ticket | ID do ticket, chave Usar contato do chat atual e ID do contato. |
| 121 | Desvincular contato do ticket | ID do ticket, chave Usar contato do chat atual e ID do contato. |
| 122 | Alterar status do ticket | ID do ticket e Novo status (transição forçada para o estado operacional escolhido). |

> **Enums úteis nas automações:** `ticket_status` usa 1 (Aberto), 2 (Em atendimento), 3 (Aguardando cliente), 4 (Resolvido) e 5 (Fechado); `ticket_channel` usa 1 (API), 2 (Chat de atendimento), 3 (URA/IVR) e 4 (Painel Manual). Consulte o FAQ para o detalhamento de cada variável.

---

# FAQ — Módulo de Tickets e Automações

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/tickets-faq.html*

**Resumo.** As 32 dúvidas mais frequentes dos usuários sobre o módulo de Tickets, respondidas de forma objetiva.

> **Sobre este FAQ:** este material reúne as dúvidas levantadas pelos usuários durante o uso da função de Tickets. Cada resposta reflete o comportamento da plataforma AtenderBem (configurações em `/base/config/tickets-*`).

## Grupos de Serviço e Níveis de Atendimento

### 1. Quantos níveis de atendimento um Grupo de Serviço suporta e o que acontece se eu desativar um nível intermediário?

O sistema permite configurar até **6 níveis de atendimento** por Grupo de Serviço. Pela hierarquia estrita do sistema, ao desativar um nível intermediário (como o N2), **todos os níveis subsequentes (N3, N4, etc.) são desativados automaticamente**.

> **Na prática:** planeje a estrutura de níveis antes de cadastrar. Se precisar reorganizar, ative/desative os níveis de trás para frente para não perder a configuração dos níveis finais.

### 2. Quais campos do Motivo não podem mais ser alterados depois de salvar?

Após a confirmação inicial do Motivo, o sistema **bloqueia a alteração da Classificação e do Grupo de Atendimento**. Os demais campos (nome, prioridade padrão, SLAs, horário comercial e submotivos) continuam editáveis.

> **Atenção:** confira Classificação e Grupo de Atendimento antes de salvar o motivo — esses vínculos ficam travados e exigiriam recriar o motivo para mudar.

## Templates de E-mail e SLA

### 3. Qual a ordem de prioridade dos templates de e-mail enviados ao cliente?

O sistema usa uma estrutura em cascata que avalia do **mais específico ao mais geral**: 1º **Motivo** → 2º **Classificação** → 3º **Configuração Geral**. O template do nível mais específico configurado é o que dispara.

> **Dica:** se o e-mail enviado não é o que você esperava, verifique se há um template definido em um nível superior da cascata (Motivo e Classificação têm precedência sobre a Configuração Geral).

### 4. Quais são os modos de transição de nível ("Regras de Passagem de Nível") na distribuição de SLA?

Existem três modos disponíveis:

- **SLA Breach** — escala automaticamente o ticket quando o SLA do nível atual é violado;
- **Tempo Fixo** — escala automaticamente após um tempo fixo (em minutos/horas) no nível atual, independente do SLA;
- **Manual** — agentes e supervisores escalam o ticket manualmente para o próximo nível.

## Esteira de Estágios

### 5. O que acontece com um ticket que está em um Estágio Final?

Estágios marcados como **finais não podem avançar** para novas etapas do fluxo, contudo é **permitido retornar para etapas anteriores** para correções. Além disso, chegar a um estágio final dispara a automação *"Ao chegar em estágio final"*.

> **Na prática:** um ticket "Concluído" (final) não segue adiante, mas pode voltar para uma etapa anterior (ex.: "Em Manutenção") se precisar de correção.

## Visualização e Autoatribuição

### 6. Com a autoatribuição ("Puxar para mim") habilitada, o que um agente consegue visualizar?

A visualização livre é **exclusiva para chamados sem dono nas filas em que o agente está cadastrado**. Um agente comum **nunca terá permissão para enxergar tickets que já estejam sob a responsabilidade de outro operador**.

> **Atenção:** a chave "Permitir agentes visualizar e se auto distribuir tickets sem agentes em suas filas" (Configurações Gerais do módulo) libera a autoatribuição, mas não abre a visualização de chamados de outros operadores.

## Automações: Eventos e Blocos

### 7. Quais são os gatilhos válidos da lista de "Eventos de Automação" de tickets?

Os eventos nativos do sistema incluem:

- Ao criar ticket
- Ao distribuir
- Na primeira resposta
- Ao mudar status
- Ao mudar prioridade
- Ao mudar estágio
- Ao reatribuir
- Ao escalar
- Ao violar SLA
- Ao comentar
- Ao resolver
- Ao fechar
- Ao reabrir
- Inatividade do cliente
- Ao chegar em estágio final

### 8. Quais blocos de ação o construtor drag-and-drop oferece para tickets?

O editor conta com blocos nativos para manipular o ciclo de vida e as propriedades dos tickets:

- **Criar ticket** (111)
- **Editar ticket** (112)
- **Buscar ticket** (113)
- **Adicionar comentário** (114)
- **Resolver ticket** (115)
- **Atribuir ticket** (116)
- **Escalar ticket** (117)
- **Reabrir ticket** (118)
- **Aguardar cliente (ticket)** (119)
- **Vincular / Desvincular contato** (120/121)
- **Alterar status** (122)
- **Adicionar tag** (123)
- **Alterar estágio** (124)

## Variáveis e Templates Dinâmicos

### 9. Qual variável injeta a URL de acompanhamento e como capturo o nome do primeiro contato?

Use a variável `{{ ticket_tracking_url }}` para obter a URL pública (sem login) de acompanhamento do chamado. O nome do primeiro contato vinculado é capturado pelo array indexado: `{{ ticket_contacts[0].name }}`.

> **Lembre-se:** `ticket_contacts` é uma lista de objetos (`id`, `name`, `email`, `number`, `document`, `city`, `state`, `country`) — o primeiro elemento é sempre o índice `[0]`.

### 10. Para que serve a tela "Tickets Empresa"?

É o relatório de **gestão B2B**: permite realizar a análise isolada de contas corporativas, consolidando a linha do tempo de demandas ao filtrar um parceiro/empresa específico. Ideal para acompanhar todo o histórico de chamados de uma conta corporativa em um só lugar.

### 11. Quando as variáveis ticket_created_by_id e ticket_created_by_name estão disponíveis?

Ambas ficam disponíveis **exclusivamente na automação de criação** (evento "Ao criar ticket"). Quando o ticket é gerado automaticamente por uma **URA/IVR**, o ID retornado é `0` e o nome retornado é o da **árvore/URA executada**.

> **Atenção:** não use essas variáveis em outros eventos do ciclo de vida — fora do evento de criação elas não carregam valor confiável.

### 12. Qual o mapeamento dos enums da variável ticket_status?

| Valor | Status |
|---|---|
| 1 | Aberto |
| 2 | Em atendimento |
| 3 | Aguardando cliente |
| 4 | Resolvido |
| 5 | Fechado |

Esse mapeamento é usado nos blocos lógicos (condições) do construtor de automações para comparar o status atual do ticket.

### 13. Quais opções de configuração o elemento "Buscar ticket" disponibiliza?

O nó permite:

- **Busca por chaves**: ID, número, telefone ou e-mail do ticket;
- **Filtro opcional por Classificação** — se preenchido, retorna somente tickets daquela classificação;
- **Chave seletora para associar** os tickets encontrados ao atendimento (chat) atual;
- **Armazenamento do retorno em variável customizada** — cria `<nome>_list` (lista de tickets) e `<nome>_count` (quantidade).

### 14. Como funciona o gatilho "Inatividade do cliente"?

O gatilho monitora a **ausência de interação do solicitante** a partir de um **tempo limite definido em minutos** (ex.: 5 minutos), disparando fluxos automáticos como avisos preventivos ou cobrança de retorno. É configurado informando o tempo limite e o escopo (ex.: considerar a última mensagem enviada pelo cliente).

### 15. Como o sistema resolve conflitos entre automações de Motivo e Classificação?

A configuração definida no **Motivo anula e substitui a da Classificação**; se o Motivo estiver em branco, o fluxo **herda da Classificação**; se ambos estiverem vazios, **nenhuma automação é disparada**.

> **Regra de ouro:** o nível mais específico sempre vence. Configure automações no Motivo apenas quando a regra for exclusiva daquele motivo; caso contrário, mantenha na Classificação para reuso.

## Novo Módulo (versão 13)

### 16. Qual é a mudança principal trazida pela versão 13 do Módulo de Tickets?

A partir da **versão 13**, o fluxo de trabalho mudou: antes, cada atendimento gerava um **único protocolo**, limitando o histórico a um único canal; agora, **um mesmo atendimento pode conter múltiplos tickets**, permitindo isolar, categorizar e tratar demandas diferentes dentro de uma única conversa, de forma individual e organizada.

> **Na prática:** um cliente que relata dois problemas na mesma conversa pode ter dois tickets com SLAs, responsáveis, estágios e históricos independentes, sem misturar os assuntos.

### 17. Como criar ou associar um ticket dentro de uma conversa em andamento?

Selecione uma mensagem da conversa: o menu de contexto oferece *Criar Ticket*, *Associar ticket* e *Meus assuntos*. Use *Criar Ticket* para um registro novo, *Associar ticket* para vincular a conversa a um chamado já existente e *Meus assuntos* para escolher o assunto (classificação/motivo) já configurado. Alternativamente, o botão `+` do painel cria o ticket manualmente na mesa de ajuda.

## Níveis, Capacidade e Distribuição

### 18. Como a prioridade numérica dos agentes influencia a distribuição dos tickets?

Ao vincular agentes a um nível do Grupo de Serviço, define-se uma **prioridade numérica** por atendente. A distribuição prioriza os **menores valores**: um agente com prioridade **1 recebe antes** de um agente com prioridade 2.

### 19. O que é a "Capacidade máxima de tickets" de um agente?

É o número limite de **atendimentos simultâneos** que o agente pode receber, configurado na aba Tickets do cadastro do usuário (ex.: 10). Quando o agente atinge essa quantidade de tickets abertos, o sistema deixa de direcionar novas demandas para ele e passa para o próximo agente da fila de prioridade.

> **Boa prática:** ajuste a capacidade individual conforme a complexidade dos motivos que o agente atende — capacidades altas em demandas longas geram fila e risco de estouro de SLA.

### 20. Como funciona a Distribuição do SLA (%) por nível?

Ela define a porcentagem de tempo que o ticket pode permanecer em cada nível do Grupo de Serviço. A soma de todos os níveis ativos deve totalizar **obrigatoriamente 100%**, e o ajuste pode ser manual ou pelos botões *Distribuir SLA igualmente* e *Auto-distribuir SLA*. O tempo total (horas/minutos) associado a essas porcentagens é posteriormente puxado na configuração de **Motivos**.

> **Atenção:** como o tempo por nível do Motivo é proporcional a essas porcentagens, alterar a distribuição aqui afeta o fatiamento de SLA de todos os motivos vinculados ao grupo.

### 21. Quais modelos de distribuição de fila podem ser definidos na aba Filas do Motivo?

Cada nível técnico pode ter seu próprio comportamento de fila, entre:

- **Manual** — distribuição por ação dos agentes/supervisores;
- **Circular (Round Robin)** — revezamento sequencial entre os agentes;
- **Menos Ocupado** — prioriza quem tem menos carga no momento;
- **Mais Ocioso** — prioriza quem está há mais tempo sem atendimento;
- **Por Capacidade** — respeita o limite de capacidade máxima de cada agente.

## Motivos: cadastro e abas de refinamento

### 22. Quais são os campos do cadastro de um Motivo e quais são obrigatórios?

| Campo | Obrigatório |
|---|---|
| Nome do Motivo | Sim |
| Grupo de Atendimento | Sim |
| Classificação | Sim |
| Prioridade (Baixa, Média, Alta, Urgente) | Não |
| Horário Comercial (calendário de expediente) | Não |
| SLA 1ª Resposta (min) | Não |
| SLA Resolução (horas) | Não |

> **Atenção:** o cadastro separa o prazo de **primeira resposta** (em minutos) do prazo de **resolução** (em horas). Exemplo: dúvidas sobre parcerias podem ter meta de 1ª resposta de até 3 minutos e teto de resolução de 2 horas.

### 23. Para que serve a aba Alertas de um Motivo?

Ela parametriza gatilhos e avisos baseados no **consumo do SLA** do chamado. Exemplo prático: programar para que, assim que o tempo consumido atingir **50% da meta do Nível 1**, o sistema dispare uma automação de aviso preventiva para a supervisão.

> **Uso recomendado:** alertas em 50% permitem agir antes da violação de SLA; alertas em 80%/100% servem como registro de incidente e acionamento de escalonamento.

### 24. O que a aba Filas do Motivo permite configurar?

Ela gerencia a distribuição técnica com base nos níveis herdados do Grupo de Serviço:

- **Cálculo de Resolução:** o tempo por nível é sugerido automaticamente, de forma proporcional, cruzando o tempo total do motivo com as porcentagens do Grupo de Serviço (ex.: SLA total de 8 horas fatiado em minutos por nível);
- **Ajuste Manual:** o gestor altera o tempo de um nível e o sistema recalcula o saldo do SLA imediatamente;
- **Aplicar Resolução Sugerida pelo Grupo:** restaura o cálculo proporcional automatizado;
- **Modelos de Distribuição:** comportamento de fila por nível (ver pergunta 21).

### 25. É possível incluir uma equipe extra apenas para um motivo específico?

Sim. Além dos agentes fixados no Grupo de Serviço, a aba **Filas** do Motivo permite adicionar usuários diretamente em cada nível técnico. Esses agentes **não fazem parte do grupo base**, mas são considerados pelo motor de distribuição **exclusivamente quando o ticket der entrada com aquele motivo**.

## Configurações Gerais e Portal Público

### 26. O que define a configuração "Horas para auto-fechamento"?

Define o prazo que o cliente possui para validar a resposta do ticket. Ao alterar o status para **"Resolvido"**, o cronômetro inicia; se o cliente não interagir, contestar ou solicitar reabertura dentro do prazo, o sistema encerra o chamado de forma automatizada com status **"Fechado"**.

### 27. Quais informações posso ocultar do cliente no portal público do ticket?

A configuração **Portal público** (Configurações > Tickets > Configurações Gerais) gerencia quais informações são exibidas ao cliente final na URL externa de acompanhamento, como **ocultar ou exibir o nome do agente responsável, a prioridade do chamado e classificações internas**.

> **Transparência x ruído:** mostrar status, motivo e comentários costuma reduzir contatos repetidos; ocultar agente e prioridade evita cobranças indevidas sobre a fila interna.

### 28. Qual a diferença entre o relatório "Histórico" e o painel de "Auditoria"?

O **Histórico** é uma listagem bruta de todos os chamados da plataforma, com metadados de filtro (ID do Ticket, Contato, Assunto, Agente Responsável, Canal de Entrada, Prioridade, Status Atual, Data de Criação, Tempo exato de Resposta e Porcentagem de SLA atingida). A **Auditoria** é uma linha do tempo imutável que registra **Data/Hora, Usuário logado, Ação realizada e Ticket afetado** — ou seja, quem fez o quê dentro da plataforma.

## Automações: payloads e variáveis

### 29. Quais campos cada bloco de ação de ticket exige na configuração?

| Bloco | Campos principais |
|---|---|
| Criar ticket | Assunto (obrigatório), Descrição (obrigatória), Motivo, chaves "Vincular ao contato do chat atual" e "Associar ao chat atual", Nome da variável de resultado. |
| Editar ticket | ID do ticket, Prioridade, Sub-motivo e Tags (campos vazios são ignorados). |
| Buscar ticket | Chaves de busca, filtro por Classificação (opcional), associar ao chat atual e variável de resultado. |
| Adicionar comentário | ID do ticket, Conteúdo do comentário e Tipo de comentário (ex.: Externo). |
| Resolver ticket | ID do ticket, Comentário de resolução (obrigatório) e Tipo de mensagem. |
| Atribuir ticket | ID do ticket, Tipo de atribuição (ex.: Agente específico) e ID do agente. |
| Escalar ticket | ID do ticket e Descrição/mensagem de escalação. |
| Reabrir ticket | ID do ticket e Mensagem de reabertura (opcional). |
| Aguardar cliente | ID do ticket e Mensagem de retorno. |
| Vincular / Desvincular contato | ID do ticket, chave "Usar contato do chat atual" e ID do contato. |
| Alterar status | ID do ticket e Novo status. |

### 30. Como capturar o canal de WhatsApp de um supervisor do grupo?

O array `ticket_supervisors` lista os supervisores do grupo e expõe o identificador de WhatsApp de cada um. Use a notação de índice, por exemplo `{{ ticket_supervisors[0].waid }}` para o primeiro supervisor, e `ticket_supervisors_count` para saber quantos supervisores estão mapeados no grupo de serviço.

> **Uso típico:** notificar automaticamente a supervisão em canal de WhatsApp quando um ticket violar o SLA ou quando 50% da meta do nível for consumida.

### 31. Quando as variáveis ticket_agent_id e ticket_agent_name ficam vazias?

No evento **"ao criar"**, ambas iniciam **vazias**: o valor só é preenchido depois que a **distribuição** do ticket é executada e um analista é atribuído. Por isso, não use essas variáveis em automações disparadas na criação esperando um responsável definido.

> **Dica de fluxo:** para notificar o responsável, prefira um bloco de automação no evento "Ao distribuir" (ou "Ao reatribuir"), quando `ticket_agent_id` e `ticket_agent_name` já estão preenchidos.

### 32. Qual o mapeamento de ticket_channel e de ticket_is_sla_met?

`ticket_channel` traz o canal de entrada do ticket:

| Valor | Canal de entrada |
|---|---|
| 1 | API |
| 2 | Chat de atendimento |
| 3 | URA/IVR |
| 4 | Painel Manual |

Já `ticket_is_sla_met` é um booleano de avaliação de SLA: **1** (Cumprido), **0** (Estourado) e **vazio** (ainda não processado).

---

# Pesquisas

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/pesquisas.html*

**Resumo.** Criação, publicação, distribuição, coleta e análise de pesquisas de satisfação e formulários customizados.

> **Escopo e versionamento:** no material de origem, o módulo descrito foi introduzido na **versão 13**. Rótulos, disponibilidade e comportamento podem variar em outras versões; este capítulo registra somente funções comprovadas na documentação fornecida.

## 1. Visão geral e pontos de acesso

O módulo permite criar e administrar questionários como **NPS**, **CSAT**, **CES** e formulários customizados. A coleta pode ocorrer de modo síncrono, dentro de uma URA ou fluxo de automação, ou de modo assíncrono, por um link externo enviado ao respondente.

| Área | Finalidade comprovada |
|---|---|
| Configurações › Pesquisas | Cadastrar, parametrizar, publicar e gerenciar as pesquisas. |
| Configurações › Automação › Fluxo de Automação e URA | Usar os elementos de pesquisa em URAs e fluxos de automação. |
| Painel e Indicadores › Pesquisas | Acompanhar respostas, indicadores, gráficos e relatórios. |

### 1.1. O que pode ser associado à pesquisa

As associações dão contexto, rastreabilidade e capacidade de segmentação às respostas. No cadastro, o material de origem apresenta os seguintes vínculos disponíveis:

- Chat e Chamada;
- Fila de Chat e Fila de Tickets;
- Ticket e Oportunidade;
- Funil e Empresa;
- Contato e Atendente.

## 2. Criar e estruturar uma pesquisa

1. **Acesse Configurações › Pesquisas.** Entre na seção destinada ao cadastro das pesquisas da empresa.
2. **Inicie uma nova pesquisa.** Informe um *Nome* interno, descritivo e fácil de localizar.
3. **Defina as associações.** Marque somente os contextos que serão usados para rastrear e segmentar a coleta.
4. **Adicione as perguntas.** Escolha o tipo adequado, escreva o enunciado e configure opções, limites, obrigatoriedade, ocultação ou lógica condicional quando aplicável.
5. **Organize o formulário.** Use quebras de seção e os comandos *Mover para cima* / *Mover para baixo* para ajustar a ordem.
6. **Pré-visualize.** Use *Pré-Visualizar Formulário* para interagir com o questionário e validar a experiência antes da publicação.
7. **Publique para iniciar a coleta.** A publicação bloqueia a estrutura para edição e, no material de origem, é uma transição não reversível.

> **Antes de publicar:** revise título, descrição, perguntas, opções, seções e condições. Depois que a pesquisa passa a **Publicada**, toda essa estrutura fica bloqueada para edição.

## 3. Tipos de perguntas e respectivas regras

| Tipo | Uso e parametrização comprovados |
|---|---|
| Texto Curto | Resposta dissertativa breve. |
| Texto Longo | Texto livre para observações ou comentários detalhados. |
| Única Escolha | Seleção de uma opção entre rótulos configurados. |
| Múltipla Escolha | Seleção de várias opções; aceita limites numéricos mínimo e máximo de itens. |
| Lista Suspensa | Seleção a partir de opções configuráveis exibidas em lista. |
| Escala | Modelos NPS, CSAT, CES, Concordância e Nota de 0 a 10. Permite configurar mínimo, máximo, rótulos das extremidades e faixas numéricas com cores. |
| Data | Escolha de uma data, com possibilidade de delimitar data mínima e máxima. |
| Data e Hora | Escolha de data e horário, também sujeita à restrição de período configurada. |
| Quebra de Seção | Separador visual com cabeçalho para agrupar perguntas em blocos temáticos ou etapas. |

### 3.1. Escalas

A escala pode representar modelos matemáticos prontos e também receber parametrização visual. Os limites mínimo e máximo determinam o intervalo aceito; os rótulos das extremidades podem explicar a leitura, como “Péssimo” e “Excelente”; e as faixas numéricas podem ser associadas a cores, formando um semáforo visual para o respondente.

### 3.2. Regras transversais às perguntas

| Regra | Comportamento |
|---|---|
| Obrigatória | Impede a submissão do formulário enquanto a pergunta não estiver respondida. |
| Oculta do formulário | A pergunta não é renderizada para o cliente e pode guardar metadados preenchidos internamente por automações. |
| Lógica condicional | Mantém a pergunta oculta e só a exibe quando condições baseadas em respostas anteriores são atendidas. |
| Limites de múltipla escolha | Define a quantidade mínima e máxima de opções que podem ser selecionadas. |
| Restrição de período | Limita o intervalo permitido em perguntas de data ou data e hora. |
| Ordenação | Move perguntas verticalmente para cima ou para baixo. |

> **Validação no formulário:** a interface web impede o envio quando uma pergunta obrigatória está vazia ou quando a quantidade escolhida não respeita os limites configurados para múltipla escolha.

## 4. Ciclo de vida, respostas e ações de gerenciamento

A listagem central mostra o resumo e o status de cada pesquisa. O status controla tanto a edição quanto a aceitação de novas respostas.

| Status | Edição e coleta | Ações relacionadas |
|---|---|---|
| Rascunho | Permite edição total e ainda não recebe respostas. | Editar e Publicar. |
| Publicada | Está ativa e pronta para receber respostas; a estrutura fica bloqueada. | Visualizar Configurações e Fechar. |
| Fechada | Não aceita novas respostas e invalida links ainda não usados. | Visualizar Configurações e Arquivar. |
| Arquivada | Vai para o histórico e deixa a listagem ativa; formulário definitivamente inativo. | Visualizar Configurações; dados preservados para consulta. |

### 4.1. Ações disponíveis na listagem

- **Visualizar Configurações:** consulta em modo leitura das perguntas, opções e lógicas de pesquisas publicadas, fechadas ou arquivadas.
- **Transformar em WhatsApp Flow:** exporta a estrutura em JSON compatível com o WhatsApp Flow para reproduzir a pesquisa na plataforma da Meta.
- **Pré-Visualizar Formulário:** simula a interface e permite testar as perguntas.
- **Resumo:** apresenta um panorama estatístico, incluindo taxa de resposta por vínculo.
- **Relatório Consolidado:** exibe, em tabela, as respostas individuais recebidas.
- **Duplicar:** copia a estrutura e salva a cópia como rascunho.
- **Excluir:** remove a pesquisa e, se houver respostas, apaga definitivamente o formulário e todos os dados coletados.

> **Ações críticas:** mudanças no ciclo de vida exigem, no material de origem, a digitação exata de palavras de segurança com diferenciação entre maiúsculas e minúsculas (*case-sensitive*). A exclusão é irreversível.

## 5. Gerar e distribuir links externos

O elemento **Gerar Link de Pesquisa** cria uma URL única para preenchimento externo. O fluxo armazena essa URL em uma variável de saída; depois, é necessário usar essa variável na mensagem enviada ao cliente.

1. **Adicione o elemento Gerar Link de Pesquisa** à URA ou ao fluxo de automação.
2. **Selecione a pesquisa publicada** que deverá receber a resposta.
3. **Configure a validade em dias.** O prazo mínimo comprovado no material é de **1 dia**.
4. **Defina o nome da variável de saída.** Ela receberá a URL única gerada.
5. **Envie a variável ao cliente** em uma etapa posterior do fluxo, por exemplo em uma mensagem do canal disponível.
6. **Opcionalmente, selecione uma automação pós-resposta** para iniciar outra tratativa quando o formulário web for submetido.

### 5.1. Limites e expiração do link

| Regra | Efeito |
|---|---|
| Uso único | Cada link aceita uma única submissão. Novo acesso depois do envio retorna “Link já utilizado”. |
| Validade configurável | Links não respondidos expiram automaticamente ao ultrapassar o prazo definido. |
| Prazo mínimo | A validade configurada deve ser de pelo menos 1 dia. |
| Pesquisa fechada | Links pendentes são invalidados e novos links não podem ser gerados. |

> **Limite documentado:** as fontes informam limites de seleção em múltipla escolha e as regras de validade e uso único dos links. Elas **não informam** um teto global de perguntas, respostas ou links emitidos; por isso, este guia não estabelece esses números.

## 6. Uso em URAs e fluxos de automação

Além da coleta externa por link, os blocos do módulo registram respostas obtidas no atendimento, preenchidas por agentes ou produzidas por processamento de Inteligência Artificial.

| Elemento | Finalidade comprovada | Entrada ou resultado relevante |
|---|---|---|
| Gerar Link de Pesquisa | Cria a URL externa, única e temporária. | Grava o link em uma variável de saída e pode vincular uma automação pós-resposta. |
| Submeter Resposta de Pesquisa | Registra respostas coletadas por outros canais. | Mapeia variáveis do fluxo para as perguntas da pesquisa. |
| Completar Resposta de Pesquisa | Complementa perguntas ocultas de uma resposta. | Recebe a referência da resposta e valores, literais ou variáveis, para os campos ocultos. |
| Processar com IA | Analisa um contexto conforme instruções baseadas nas perguntas da pesquisa. | Pode estruturar a saída em JSON, para posterior extração, armazenamento em variáveis e mapeamento na submissão. |

### 6.1. Padrão assíncrono: enviar link e tratar a resposta

1. Gere o link e armazene a URL na variável de saída configurada.
2. Envie a URL ao cliente pelo canal escolhido.
3. Aguarde a submissão no formulário web; não mantenha a execução original bloqueada.
4. Na pesquisa, configure uma **Automação Pós-Resposta**.
5. Use, no novo fluxo, as variáveis de contexto e de respostas para decidir e executar as tratativas seguintes.

### 6.2. Padrão síncrono: coletar e submeter no próprio fluxo

1. Faça as perguntas durante a URA, atendimento ou automação e guarde cada valor em uma variável.
2. Adicione **Submeter Resposta de Pesquisa**.
3. Selecione a pesquisa e mapeie cada pergunta para a variável correspondente.
4. Submeta o conjunto; a resposta passa a compor os relatórios independentemente de ter vindo de link ou submissão direta.

### 6.3. Padrão com IA comprovado no material

1. Adicione **Processar com IA** e forneça o contexto aplicável, como o histórico do atendimento.
2. Instrua a IA com base nas perguntas configuradas na pesquisa.
3. Estruture o resultado, por exemplo como JSON de chave e valor.
4. Extraia e armazene os dados em variáveis do fluxo.
5. Mapeie as variáveis em **Submeter Resposta de Pesquisa**.

> **Dados gerados por IA:** o material comprova a possibilidade técnica de análise e submissão, mas não declara que o resultado seja infalível. Trate o mapeamento como dado processado, valide o JSON esperado e não o apresente como resposta direta do cliente quando não foi o cliente quem respondeu.

## 7. Variáveis e contexto pós-resposta

Quando uma pesquisa enviada por link é respondida, a automação configurada é executada de forma assíncrona. O contexto do link — como chat, contato, ticket ou fila — é injetado no novo fluxo como variáveis.

| Variável ou padrão | Conteúdo comprovado |
|---|---|
| `survey_form_response_id` | Identificador da resposta submetida; a captura do material orienta usar essa variável para acessar a resposta. |
| `survey_q_<id>` | Valor bruto da resposta da pergunta cujo ID numérico incremental ocupa `<id>`. |
| `survey_q_<id>_label` | Rótulo amigável correspondente à resposta da pergunta. |

> **Uso recomendado:** use o valor bruto para condições e integrações; use o sufixo `_label` quando a saída precisar ser legível por pessoas. O ID pertence à pergunta gerada, portanto confirme o mapeamento após duplicar ou reconstruir uma pesquisa.

### 7.1. Completar perguntas ocultas

O bloco **Completar Resposta de Pesquisa** foi projetado para enriquecer uma resposta com dados que não aparecem no formulário. O material mostra o mapeamento de um valor literal ou variável para cada pergunta oculta e informa que vínculos com valor vazio são ignorados em tempo de execução.

1. Identifique a resposta que será complementada, usando a referência disponível no fluxo.
2. Selecione a pesquisa ou resposta correspondente no elemento.
3. Mapeie somente as perguntas ocultas necessárias para os valores do contexto.
4. Aplique o elemento antes de depender desses metadados em relatórios ou passos posteriores.

## 8. Automação pós-resposta

A automação pós-resposta é opcional e executada imediatamente depois que o cliente envia o formulário web. Como é assíncrona, ela constitui um fluxo separado da automação que gerou e enviou o link.

### 8.1. Exemplos de tratativas suportadas pela arquitetura documentada

- ramificar o processo conforme uma resposta bruta;
- usar o rótulo amigável em uma mensagem ou registro;
- recuperar o contexto injetado do vínculo da pesquisa;
- complementar campos ocultos com dados disponíveis no novo fluxo;
- encaminhar os dados estruturados para passos subsequentes da automação.

> **Separação importante:** responder ao formulário não retoma a execução original que enviou o link; a fonte descreve o disparo de uma automação assíncrona específica. Modele a continuação do processo nesse fluxo pós-resposta.

## 9. Resumo, relatório consolidado e dashboard

Em **Painel e Indicadores › Pesquisas**, respostas recebidas por link externo e por submissão direta podem ser acompanhadas em tempo real.

### 9.1. Indicadores gerenciais

| KPI | Leitura |
|---|---|
| Total de respostas recebidas | Volume de submissões registradas. |
| Taxa de resposta (%) | Relação entre emissão e retorno apresentada pelo dashboard. |
| Volume de links emitidos | Quantidade de links gerados para a pesquisa. |
| Tempo médio de preenchimento | Duração média do preenchimento informada pelo painel. |

### 9.2. Filtros e visualizações

- **Filtros:** Fila, Atendente, Contato e Período, conforme as associações estabelecidas na criação.
- **Visões gráficas:** Barras, Medidor, Faixas, Rosca, Tabelas e Rankings de Opções.
- **Resumo:** panorama estatístico, incluindo taxa de resposta por vínculo.
- **Relatório Consolidado:** tabela com as respostas individuais recebidas até o momento.

> **Leitura consistente:** defina as associações antes de publicar. Os filtros do dashboard dependem do contexto vinculado à pesquisa; sem esse desenho, a segmentação gerencial fica limitada ao que foi efetivamente registrado.

## 10. Boas práticas operacionais

### 10.1. Antes da publicação

- Use um nome interno que identifique objetivo, público ou momento da jornada.
- Escolha as associações que serão necessárias nos filtros e nas automações posteriores.
- Use quebra de seção para questionários com blocos temáticos.
- Marque como obrigatórias somente as perguntas realmente necessárias; a obrigatoriedade bloqueia o envio.
- Teste limites de múltipla escolha, intervalos de data, rótulos, cores e lógica condicional na pré-visualização.
- Revise tudo antes de publicar, porque a estrutura publicada não pode ser alterada no ciclo documentado.

### 10.2. Na distribuição e nas automações

- Informe claramente o objetivo da pesquisa ao enviar o link.
- Configure uma validade compatível com o tempo esperado de resposta e lembre que cada link só aceita uma submissão.
- Não reutilize a mesma URL para mais de uma pessoa ou tentativa.
- Diferencie variáveis brutas de rótulos amigáveis ao construir condições e mensagens.
- Use perguntas ocultas apenas para metadados necessários e mantenha o mapeamento auditável.
- Ao usar IA, valide o formato de saída antes do bloco de submissão.

### 10.3. Ao enviar pelo WhatsApp

No **Manual de Uso fornecido**, pesquisas de feedback vinculadas a uma transação ou interação específica aparecem como caso de uso de template de utilidade. O mesmo material alerta que pesquisas sem contexto de uma interação recente podem ser tratadas como spam, recomenda opt-in explícito e orienta usar URL completa do domínio do negócio, sem encurtadores. Essas regras pertencem ao material de origem e devem ser reconfirmadas com as políticas vigentes da Meta antes de novos disparos.

### 10.4. Encerramento e retenção

- Use **Fechar** quando a coleta tiver terminado; respostas existentes permanecem disponíveis.
- Arquive somente depois do fechamento, quando a pesquisa precisar sair da lista ativa.
- Prefira **Duplicar** para criar uma nova edição sem alterar a pesquisa publicada.
- Reserve **Excluir** para casos em que a remoção definitiva do formulário e das respostas seja intencional.

## 11. Checklist de implantação

1. **Objetivo definido:** determine se a coleta será NPS, CSAT, CES ou formulário customizado.
2. **Contexto definido:** selecione as associações necessárias para rastreabilidade e filtros.
3. **Formulário validado:** teste tipos, obrigatoriedade, limites, condições e perguntas ocultas.
4. **Distribuição escolhida:** decida entre link externo, coleta no fluxo ou processamento com IA.
5. **Variáveis mapeadas:** registre a variável do link e os IDs das perguntas usados no pós-resposta.
6. **Pós-resposta configurada:** se necessário, selecione o fluxo assíncrono e valide o contexto recebido.
7. **Publicação consciente:** publique somente depois da pré-visualização e da revisão final.
8. **Relatórios conferidos:** valide KPIs, filtros por associação e respostas no consolidado.
9. **Encerramento planejado:** defina quando fechar, arquivar ou duplicar a pesquisa.

> **Fontes deste capítulo:** “Módulo de Pesquisas” — inclusive páginas de interface recuperadas por OCR — e “Manual de Uso [Parceiro Habilis]”, ambos do acervo fornecido. Afirmações de versão e políticas externas foram mantidas explicitamente no contexto do material de origem.

---

# Suporte Visual Remoto

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/suporte-visual-remoto.html*

**Resumo.** Apoio ao atendimento com inteligência visual e realidade aumentada: o cliente clica em um link e a câmera abre, sem instalar aplicativos. O agente enxerga o equipamento, desenha na tela do cliente e resolve à distância o que antes exigia visita técnica.

> **O que é:** o **Suporte Visual Remoto** (também chamado de *Habilis Suporte*) é uma videochamada assistida — “muito mais que uma videochamada”. Durante a sessão, o agente vê ao vivo a cena do cliente (o roteador, o painel da máquina, a vitrine, o dispositivo médico) e pode marcar, apontar e congelar a imagem para orientar. É um recurso de apoio ao atendimento: ele não substitui o atendimento por texto ou voz, e sim acrescenta uma camada visual a ele.

*Figura: Do convite por link até a gravação auditável: o cliente não instala nada e o supervisor mantém poder de cancelamento.*

---

## 1. Conceito e para que ele existe

Muitas demandas de suporte têm uma **causa física** que nenhum acesso remoto tradicional resolve: um cabo de rede na porta errada, um LED piscando de um jeito específico, um código de erro no display, um parafuso faltando na montagem de um móvel, uma vitrine fora do padrão da campanha. Ferramentas de acesso remoto a computador são inúteis nesses casos — e mandar um técnico ao local (“truck roll”) é caro e lento.

O Suporte Visual Remoto ataca exatamente esse ponto: coloca a **câmera do cliente** a serviço do agente, com recursos que aplicativos de reunião comuns não oferecem. Conforme o material de origem, a proposta é *“não apenas ver, é resolver”* — reduzir visitas improdutivas, acelerar o diagnóstico e aumentar a taxa de resolução no primeiro contato.

> **Argumento central do recurso:** “Reduza em até 30% as visitas improdutivas. Se o técnico não precisa ir, o lucro da mensalidade aumenta.” Esse enquadramento é voltado ao segmento de provedores (ISP), onde o custo de enviar um técnico é apontado, no material de apoio ao parceiro, como o maior ofensor de lucro.

---

## 2. Licenciamento e cobrança

O modelo comercial do recurso é o ponto mais importante para quem vai dimensionar o uso ou revender a solução. Conforme a documentação oficial do fornecedor:

| Aspecto | Como funciona |
|---|---|
| Base de cobrança | A licença é contada por sessões simultâneas. Isso significa que o limite é a quantidade de videochamadas acontecendo ao mesmo tempo — e não a quantidade de agentes cadastrados na instância. |
| Efeito prático | Uma equipe pode ter muitos atendentes habilitados; o que se conta em um dado instante é quantas sessões de suporte visual estão ativas. Se o limite contratado de sessões simultâneas for atingido, novas sessões aguardam até que uma seja encerrada. |
| Licença incluída (parceiros) | Na versão 10.1, quando o recurso foi lançado, as instâncias de parceiro passaram a ter 1 licença incluída. Licenças adicionais seguem a política comercial do fornecedor. |

> **Não confunda “agentes” com “sessões”:** habilitar o recurso para 20 atendentes não consome 20 licenças. O que consome é ter 20 videochamadas de suporte visual acontecendo simultaneamente. Dimensione o plano pela **concorrência real** do seu time, não pelo tamanho do quadro.

---

## 3. Como o cliente acessa (sem instalar nada)

O acesso é o diferencial de adoção do produto. O cliente **não baixa aplicativo, não cria conta e não faz login**: ele recebe um **link único** — normalmente enviado pelo WhatsApp — clica e a câmera abre.

### 3.1. Botão do WhatsApp x link de texto: a diferença técnica que importa

Há uma distinção técnica que o agente precisa conhecer antes de escolher como enviar o convite:

| Forma de envio | Como a câmera abre | Suporta o Zoom do agente? |
|---|---|---|
| Botão do WhatsApp | A câmera abre em um navegador embutido (o navegador interno do próprio aplicativo WhatsApp). | Não. O navegador embutido não suporta a função de Zoom do agente. |
| Link de texto | O cliente copia/abre o link em um navegador completo (Chrome, Safari, Edge etc.). | Sim. Em navegador completo, o agente tem acesso à função de Zoom. |

> **Implicação operacional:** se o atendimento depende de **zoom** (ler uma etiqueta minúscula, um código de erro, um número de série), **prefira enviar o link como texto**, e não como botão do WhatsApp. Pelo botão, a sessão funciona, mas o agente perde a ampliação.

> **Sobre a qualidade da imagem:** o produto inclui o **congelamento (Freeze)** — pausa o vídeo para analisar detalhes em alta definição. Mesmo sem o Zoom, o agente pode congelar e analisar o quadro. A descrição abaixo do Zoom é técnica; conforme o material de origem, a diferença está no navegador que hospeda a sessão.

---

## 4. Recursos do produto

O conjunto de recursos é o que separa o Suporte Visual Remoto de um simples app de reunião:

| Recurso | Descrição |
|---|---|
| Zero instalação | Acesso por link único, sem login e sem aplicativo instalado no dispositivo do cliente. |
| Realidade aumentada | O agente desenha na tela do cliente, usa setas e apontador laser para guiar visualmente cada passo. |
| Congelamento (Freeze) | Pausa o vídeo para analisar detalhes com alta definição sem depender da estabilidade momentânea da transmissão. |
| Auditoria e compliance | Tudo é gravado e atrelado ao atendimento e ao CRM, com relatórios de gestão para supervisão e auditoria. |

> **Ferramentas visuais do agente em resumo:** desenho (caneta), setas e laser. Somadas ao freeze, elas permitem conduzir o cliente passo a passo — “aperte este botão”, “conecte o cabo nesta porta”, “use este parafuso” — sem que o cliente precise descrever o que vê.

---

## 5. Leitura de texto na tela (OCR) e IA avançada

Além das ferramentas visuais, o recurso pode contar com **OCR** — leitura automática de texto presente na imagem que o cliente transmite (por exemplo, um código de erro ou um número de série capturado pela câmera).

> **Dois pré-requisitos obrigatórios para o OCR:**
>
> - A **chave do Google** precisa estar cadastrada na instância;
> - O pacote de **IA Avançada** precisa estar contratado.
>
> Sem os dois, o OCR não funciona — os demais recursos visuais (desenho, laser, freeze, gravação) seguem disponíveis independentemente disso.

> **Contexto de IA na plataforma:** os comunicados oficiais registram o **OCR para imagens recebidas** entre as funções de **IA Básica** (desabilitado por padrão), e a consulta a catálogo/produtos com “Perguntar ao produto” entre as funções condicionadas à **IA avançada** habilitada. Ao associar OCR ao Suporte Visual, o material de origem exige chave do Google *e* pacote de IA Avançada.

---

## 6. LGPD: Termos de Uso e aceite obrigatório

Como a sessão envolve **imagem ao vivo do cliente** e **gravação**, o produto trata o tema com uma trava explícita de conformidade:

> **Antes de o cliente abrir a câmera é obrigatória a configuração e o aceite dos “Termos de Uso”**, em que o cliente **concorda com as condições** do atendimento — **inclusive com a gravação da sessão**.

Na prática, isso significa que:

- Os **Termos de Uso precisam estar configurados** na plataforma antes de o recurso ser usado com clientes.
- O cliente **precisa aceitar** os termos — é o aceite que habilita a abertura da câmera e a gravação.
- A gravação, por sua vez, é a base da **auditoria e compliance**: fica atrelada ao atendimento e ao CRM.

> **Enquadramento para o cliente:** a gravação não é só obrigação legal — é o que garante um **registro visual do que foi orientado e avalizado**. Em sinistros, garantias e disputas, esse registro vale ouro. “Auditoria e compliance” é, ao mesmo tempo, exigência e recurso de valor.

---

## 7. Supervisão durante a sessão

O supervisor não precisa estar na chamada para exercer controle. Durante a sessão de suporte remoto, ele:

- Pode **visualizar um indicador de status** da sessão em andamento;
- Tem o poder de **cancelar (derrubar)** a sessão que estiver em curso.

> **O supervisor não entra na chamada:** o papel dele na sessão é de *observação de status e cancelamento* — ele **não participa da videochamada** falando com o cliente. O controle de supervisão é sobre a existência e a continuidade da sessão, não sobre o diálogo com o cliente.

Os **relatórios de gestão** que acompanham as gravações complementam esse controle: além do painel em tempo real, a supervisão pode auditar o que foi gravado, atrelado ao atendimento e ao CRM.

---

## 8. Limitações e restrições conhecidas

Restrições confirmadas pela documentação oficial do fornecedor:

| Restrição | Impacto operacional |
|---|---|
| Não é possível transferir o atendimento enquanto a sessão de suporte remoto (vídeo) estiver em andamento. | Enquanto a videochamada está ativa, a transferência do atendimento fica bloqueada. Encerre a sessão de suporte visual antes de transferir o atendimento para outra fila ou agente. |
| Zoom indisponível pelo botão do WhatsApp | Ao abrir pelo botão, a sessão roda em navegador embutido sem a função de Zoom do agente. Use link de texto quando a ampliação for necessária. |
| OCR depende de dois pré-requisitos | Sem a chave do Google cadastrada e o pacote de IA Avançada contratado, a leitura de texto na tela não funciona. |
| Sessões simultâneas limitadas pela licença | A concorrência de videochamadas é limitada pelo número de licenças de sessão simultânea contratadas; não pela quantidade de agentes. |
| Aceite dos Termos de Uso é pré-condição | Sem aceite, a câmera não deve ser aberta. É trava de LGPD, não opcional. |

> **Regra de ouro:** a transferência e a sessão de vídeo são mutuamente exclusivas. Planeje o atendimento para que, quando houver necessidade de transferir, a sessão de suporte visual já tenha sido encerrada.

---

## 9. Onde o recurso aparece na plataforma

Na configuração das filas, o Suporte Visual Remoto aparece na aba de **Recursos Adicionais**, sob o rótulo **“Assistência/Suporte Remoto”**. Essa aba é onde se habilitam os recursos extras do canal, ao lado de *Catálogo e Produtos*, *API e Webhooks* e *Configurações de IA*.

Conforme o material de origem, a mesma lógica vale para a **fila Webchat v2**, cuja configuração é organizada em **Configurações Gerais e SLAs**, **Mensagens** e **Recursos Adicionais** — esta última concentrando *Catálogo e Produtos*, *API e Webhooks*, *Configurações de IA* e *Assistência/Suporte Remoto*.

> **Onde habilitar, resumindo:** Configurações › Filas › (editar a fila) › aba **Recursos Adicionais** › **Assistência/Suporte Remoto**. É na fila que o recurso fica disponível para os atendimentos daquele canal.

---

## 10. Comparativo com WhatsApp e apps de reunião (Meet)

O material oficial traz um comparativo direto entre o Habilis Suporte e aplicativos genéricos de videochamada:

| Recurso | Habilis Suporte | WhatsApp / Meet |
|---|---|---|
| Acesso | Link único (sem login) | Requer App / Conta |
| Apontador Laser / Desenho | Sim (nativo) | Não |
| Congelar Vídeo (HD) | Sim | Não |
| Gravação Integrada | Sim (automática) | Manual |
| Relatórios de Gestão | Sim | Não |

Os pontos decisivos, na leitura do material: a **ausência de atrito no acesso** (link único, sem conta) e a **integração nativa com o atendimento e o CRM** — a gravação não fica solta num aplicativo de terceiros, ela pertence ao registro do atendimento.

> **Leitura honesta do comparativo:** a superioridade listada é em relação a apps de reunião genéricos. O valor do produto, dentro do AtenderBem, está na combinação de *ferramentas visuais nativas* + *gravação automática vinculada ao atendimento/CRM* + *relatórios de gestão* — coisas que uma chamada de WhatsApp não entrega de forma integrada.

---

## 11. Casos de uso por segmento

O material de apoio ao parceiro mapeia nichos e casos de uso típicos. Cada segmento tem uma “dor” específica e um argumento de venda correspondente.

| Segmento | Cenário / dor | Casos de uso | Argumento de venda |
|---|---|---|---|
| Provedores de Internet (ISP) | O custo de enviar um técnico (“truck roll”) é o maior ofensor de lucro. | Diagnóstico físico (verificar se o cabo de fibra está bem conectado ou dobrado antes de agendar visita); status dos LEDs (o cliente não sabe dizer qual pisca — o agente vê e identifica); pré-instalação (avaliar a infraestrutura interna da casa para decidir qual material levar, evitando retorno). | “Reduza em até 30% as visitas improdutivas.” |
| Seguradoras e proteção veicular | Burocracia e fraude em sinistros são gargalos imensos. | Vistoria prévia virtual (cliente mostra o estado do carro antes de fechar o seguro, guiado pelo agente); sinistro de pequena monta (agente avalia o dano na hora, fotografa e inicia a indenização); residencial (avaliação de vazamentos ou danos elétricos para autorizar o serviço de emergência correto). | “Agilize a regulação do sinistro e evite fraudes com registros visuais geolocalizados e gravados.” |
| Varejo de móveis e e-commerce | Devoluções por erro de montagem ou uso destroem a margem (logística reversa). | Montagem assistida (o suporte mostra exatamente qual parafuso usar com a caneta laser, ao vivo); validação de avarias (o produto chegou arranhado? se for pequeno, oferece desconto na hora, evitando devolução). | “Derrube a taxa de devolução (RMA). Transforme um cliente frustrado em fã ajudando-o a usar o produto.” |
| Indústria e fabricantes de máquinas | Máquina parada é dinheiro perdido; técnicos especialistas são caros e escassos para viajar. | Suporte nível 2 (operador aponta o celular e o engenheiro sênior desenha na tela qual válvula abrir); treinamento on-the-job (guiar novos funcionários na operação de painéis complexos); validação de peças (identificar visualmente a quebra para enviar a reposição exata). | “Diminua o downtime do cliente. Seu especialista atende 10 fábricas por dia sem sair da mesa.” |
| Assistência técnica e climatização | Técnicos chegam sem a peça certa ou são chamados para erros simples de configuração. | Triagem técnica (identificar o código de erro no display antes da visita); configuração remota (ensinar o cliente a limpar o filtro ou mudar o modo de operação sem visita); mentoria técnica (técnico júnior em campo compartilha vídeo com o supervisor para problemas complexos). | “Aumente o First Time Fix Rate garantindo que o técnico já saia com a peça certa.” |
| Saúde, farmacêuticas e home care | Pacientes com dúvidas sobre dispositivos médicos ou tratamentos complexos em casa. | Dispositivos médicos (suporte na configuração de CPAP, medidores de glicose ou bombas de infusão); aplicação care medicamentos (orientação visual para preparo de injetáveis); home care (cuidador mostra ao médico a evolução de uma ferida para triagem remota). | “Humanização e segurança. Garanta a aderência ao tratamento reduzindo erros de aplicação.” |
| Suporte de TI e helpdesk | Ferramentas de acesso remoto são inúteis quando o problema é físico (cabos) ou sem internet. | A “camada física” (identificar cabos desconectados ou em portas erradas e guiar o reparo); periféricos (docking stations, monitores e impressoras); “mãos remotas” no data center (guiar reset de servidores ou verificação de alertas físicos). | “Complemente seu acesso remoto. Quando o software não conecta, nossa plataforma vê o escritório.” |
| Varejo, franquias e VM | Gerentes regionais perdem dias viajando apenas para verificar padrões visuais. | Visual merchandising (validação remota da vitrine e da disposição conforme a campanha); manutenção predial (validar lâmpadas queimadas ou danos estruturais antes de acionar manutenção); suporte ao PDV (resolver travamentos de impressoras e caixas visualizando o erro na hora). | “Onipresença para sua supervisão. Audite 20 lojas em um único dia reduzindo custos.” |

> **Como usar isso na prática:** o próprio material recomenda fazer uma *cópia do material de apoio ao parceiro*, personalizar com a identidade visual e ofertar o recurso. Os oito nichos acima são o roteiro de prospecção — cada um tem dor, caso de uso e argumento prontos.

---

## 12. Passo a passo operacional de uma sessão

Fluxo recomendado para conduzir um atendimento com Suporte Visual Remoto, do convite ao encerramento:

1. **Preparar a conformidade:** garanta que os **Termos de Uso** estão configurados na plataforma. Sem isso, não é possível exigir o aceite do cliente — e sem aceite a câmera não deve ser aberta (LGPD).
2. **Confirmar o recurso na fila:** verifique se a fila do atendimento tem a **Assistência/Suporte Remoto** habilitada na aba **Recursos Adicionais**.
3. **Convidar o cliente:** envie o **link único**. Se a leitura de detalhes finos for necessária, envie como **link de texto** (e não pelo botão do WhatsApp) para preservar a função de **Zoom** do agente.
4. **Colher o aceite:** o cliente deve aceitar os **Termos de Uso**, concordando inclusive com a **gravação**. Só então a câmera abre.
5. **Conduzir a orientação:** use **desenho, setas e apontador laser** para guiar; use **freeze** para analisar detalhes em HD; use **Zoom** (quando aberto por link de texto) para ampliar.
6. **Supervisão em paralelo:** o supervisor acompanha o **indicador de status** e pode **cancelar** a sessão se necessário — sem entrar na chamada.
7. **Encerrar antes de transferir:** se o caso exigir transferência, **finalize a sessão de vídeo primeiro** — a transferência fica bloqueada enquanto a sessão está em andamento.
8. **Auditar depois:** a sessão fica **gravada e atrelada ao atendimento e ao CRM**, disponível nos **relatórios de gestão** para conferência, treinamento e respaldo.

---

## 13. FAQ — Perguntas frequentes

### Q1. Como o recurso é cobrado?

Por **sessões simultâneas**. O limite é a quantidade de videochamadas de suporte visual ocorrendo ao mesmo tempo — não a quantidade de agentes cadastrados. Na versão 10.1, as instâncias de parceiro passaram a ter 1 licença incluída.

### Q2. O cliente precisa instalar algo?

Não. O acesso é por **link único, sem login e sem aplicativo**. O cliente clica no link (tipicamente no WhatsApp) e a câmera abre.

### Q3. Por que o Zoom do agente não aparece?

Provavelmente a sessão foi aberta pelo **botão do WhatsApp**, que usa um **navegador embutido** sem suporte à função de Zoom. Envie o convite como **link de texto** para que o cliente abra em um navegador completo, onde o Zoom funciona.

### Q4. Posso transferir o atendimento durante uma sessão de suporte remoto?

Não. **Não é possível transferir o atendimento enquanto a sessão de suporte remoto (vídeo) estiver em andamento.** Encerre a sessão de vídeo antes de transferir.

### Q5. O que é o congelamento (Freeze) e por que ele é importante?

É a pausa do vídeo para analisar detalhes em **alta definição**. Ele permite examinar um quadro específico com calma, sem depender da fluidez da transmissão no momento — útil para ler códigos, identificar peças e registrar evidências.

### Q6. O OCR (ler texto na tela do cliente) funciona sempre?

Não. Ele exige **a chave do Google cadastrada** e o **pacote de IA Avançada contratado**. Sem os dois, o OCR não está disponível. Os demais recursos visuais (desenho, laser, freeze, gravação) funcionam independentemente disso.

### Q7. É necessário aceite do cliente para gravar?

Sim. Antes de o cliente abrir a câmera, é **obrigatória** a configuração e o **aceite dos Termos de Uso**, em que o cliente concorda com as condições — **inclusive a gravação da sessão**. É exigência de LGPD.

### Q8. O supervisor participa da chamada?

Não. Durante a sessão, o supervisor pode **visualizar um indicador de status** e **cancelar (derrubar)** a sessão em andamento — mas **não entra na chamada** para falar com o cliente.

### Q9. O que fica registrado de uma sessão?

Tudo é **gravado e atrelado ao atendimento e ao CRM**, com **relatórios de gestão**. Esse é o pilar de *auditoria e compliance* do recurso: além de orientar ao vivo, ele deixa um registro auditável do que foi orientado.

### Q10. Onde habilito o recurso para uma fila?

Em **Configurações › Filas › (editar a fila) › Recursos Adicionais › Assistência/Suporte Remoto**. A mesma aba existe na fila Webchat v2, ao lado de Catálogo e Produtos, API e Webhooks e Configurações de IA.

### Q11. Qual a diferença real em relação a WhatsApp/Meet?

No comparativo oficial: **acesso por link único (sem login)** contra app/conta exigidos; **laser e desenho nativos**; **congelar vídeo em HD**; **gravação integrada automática** (contra gravação manual); e **relatórios de gestão** — itens que apps de reunião genéricos não oferecem.

### Q12. Em que setores o recurso tem apelo imediato?

ISP (truck roll), seguradoras e proteção veicular, varejo de móveis/e-commerce, indústria e fabricantes de máquinas, assistência técnica e climatização, saúde/farmacêuticas/home care, suporte de TI/helpdesk e varejo/franquias/visual merchandising. Ver a seção 11 para dor, casos e argumento de cada um.

> **Veja também:** o resumo na seção 12 de Configurações e o detalhamento da fila Webchat v2 no capítulo 9 da mesma página, onde o recurso aparece na aba de Recursos Adicionais.

---

# Suporte Operacional

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/suporte-operacional.html*

**Resumo.** Playbook prático para conduzir o atendimento do primeiro contato ao encerramento, com investigação objetiva, comunicação clara e equilíbrio emocional.

> **Como usar:** as seções 1 a 7 são procedimentos operacionais. As seções 8 e 9 tratam de habilidades humanas. Empatia não substitui diagnóstico; diagnóstico não substitui cuidado na comunicação.

## 1. Fluxo geral do atendimento

1. **Acolha e leia tudo.** Confirme que recebeu a solicitação e identifique o resultado que o cliente esperava.
2. **Faça a triagem.** Determine escopo, impacto, abrangência, urgência e possibilidade de contorno.
3. **Colete evidências.** Registre horários, identificadores, telas, mensagens de erro, sequência de ações e testes já feitos.
4. **Reproduza ou delimite.** Diferencie fato observado, hipótese e informação ainda não confirmada.
5. **Resolva ou escale.** Se estiver dentro da sua autonomia, oriente e valide. Se depender de outro time, encaminhe com contexto completo.
6. **Mantenha o cliente informado.** Diga o que está sendo feito e qual é o próximo ponto de atualização possível, sem inventar prazo.
7. **Registre e encerre.** Documente causa ou conclusão, solução, evidências, impacto, responsáveis e pendências.

> **Sem promessas improvisadas:** prazos de retorno, resolução ou disponibilidade só devem ser informados quando confirmados pelos canais e políticas vigentes. Os tempos internos citados neste playbook não criam SLA para o cliente.

## 2. Triagem: entender antes de agir

### 2.1 Perguntas mínimas

| Dimensão | O que descobrir | Pergunta útil |
|---|---|---|
| Resultado esperado | O que o cliente tentava fazer | “Qual resultado você esperava obter?” |
| Comportamento observado | O que aconteceu de fato, sem interpretação | “O que aparece na tela ou no status?” |
| Início e frequência | Quando começou e se é contínuo ou intermitente | “Quando ocorreu pela primeira vez? Acontece sempre?” |
| Abrangência | Uma pessoa, canal, instância, operação ou vários clientes | “Quem mais está afetado?” |
| Impacto | Processo parado, degradado ou com alternativa | “Qual etapa da operação ficou impedida?” |
| Mudança recente | Configuração, versão, integração, credencial ou rotina alterada | “Algo mudou antes do problema começar?” |
| Contorno | Se existe caminho alternativo seguro | “Há outra forma de concluir essa operação agora?” |

### 2.2 Classificação prática

- **Incidente amplo:** sinais semelhantes em vários clientes, instâncias, servidores ou canais.
- **Falha pontual:** problema restrito a um contexto identificável, sem evidência de abrangência maior.
- **Dúvida de uso:** comportamento compatível com configuração ou funcionamento esperado, ainda que cause confusão.
- **Solicitação de alteração:** exige mudança de configuração, produto, banco de dados, servidor ou processo.

> **Alta demanda:** não classifique apenas pela quantidade de chats. Considere complexidade, impacto, tempo de investigação e idade dos atendimentos. Mantenha interação com todos e priorize o que realmente bloqueia a operação.

## 3. Coleta de evidências

### 3.1 Pacote mínimo de diagnóstico

| Evidência | Como registrar | Cuidado |
|---|---|---|
| Data e hora | Momento do erro e fuso, quando relevante | Evite “agora há pouco” ou “ontem” |
| Identificadores | ID do ticket, instância, atendimento, mensagem ou operação | Inclua somente o necessário |
| Passo a passo | Ação, tela, campo, comando e resultado de cada etapa | Não pule o passo que dispara o erro |
| Mensagem de erro | Texto integral, código e status | Não parafraseie se puder copiar exatamente |
| Captura de tela | Tela inteira ou recorte com contexto suficiente | Oculte dados pessoais e segredos |
| Vídeo curto | Fluxo completo até o comportamento inesperado | Evite expor conversas, credenciais ou terceiros |
| Logs e URLs | Trecho relevante, horário, origem e endereço afetado | Não compartilhe tokens, senhas ou chaves |
| Testes realizados | Teste, resultado e ambiente utilizado | Separe o que foi testado do que é hipótese |

### 3.2 Sequência de coleta

1. Peça uma descrição objetiva do que deveria acontecer e do que aconteceu.
2. Confirme ambiente, canal, usuário ou instância afetada sem solicitar credenciais.
3. Registre data, hora, abrangência e frequência.
4. Solicite a evidência menos invasiva capaz de confirmar o comportamento.
5. Faça testes seguros e anote cada resultado.
6. Antes de anexar ou encaminhar, revise se há dados pessoais, conversas privadas, tokens ou senhas expostos.

## 4. Comunicação de incidente: 4Q + 1S

Estruture o relato interno antes de envolver liderança ou outro time. Seja direto, completo e analítico: descreva fatos, impacto e providências sem alarmismo.

| Bloco | Conteúdo | Exemplo genérico |
|---|---|---|
| O quê? | Descrição clara do comportamento | “Mensagens permanecem com status pendente.” |
| Como? | Contexto, fluxo, sistemas e evidências | “Ocorre em envios agendados; há registros entre 09:00 e 10:00.” |
| Por quê? | Impacto, risco ou causa provável, identificada como hipótese | “A operação de cobrança está atrasada; a causa ainda está em análise.” |
| Quem? | Clientes, parceiros, instâncias ou regiões afetadas | “Três instâncias confirmadas; abrangência total ainda não determinada.” |
| Sugestão | Próximo passo ou contorno sujeito a validação | “Validar a fila de processamento e avaliar um canal alternativo.” |

### 4.1 Modelo para canal interno ou CRM

> **Identificação:** ticket, data/hora, responsável pelo registro, canal afetado e status. **O que aconteceu:** fato observado. **Como aconteceu:** fluxo, ambiente e evidências. **Por que importa:** impacto e risco, sem exagero. **Quem foi afetado:** abrangência confirmada e ainda desconhecida. **O que já foi feito:** testes, contornos e resultados. **Próximos passos sugeridos:** ação, time adequado e validação necessária. **Anexos:** logs, imagens, vídeo, URLs e IDs sanitizados. **Acompanhamento:** para quem foi escalado, cliente informado, recorrência e tarefa relacionada.

### 4.2 Atualização ao cliente

1. Reconheça o impacto confirmado: “Entendi que esta etapa da operação ficou bloqueada.”
2. Informe o estado real: “Estamos verificando os registros e a abrangência.”
3. Diga o próximo passo: “O próximo passo é validar o processamento com a equipe responsável.”
4. Se houver um horário de atualização realmente confirmado, informe-o. Caso contrário, diga por qual canal haverá novidade, sem criar prazo.
5. Quando houver mudança de status, comunique-a mesmo que a solução final ainda não esteja disponível.

## 5. Suporte visual remoto

Use suporte visual quando a descrição verbal não basta, sobretudo para camada física, LEDs, cabos, periféricos, peças, montagem ou inspeção visual. O recurso pode abrir por link, sem instalação, e oferece desenho, setas, apontador, congelamento da imagem e registro vinculado ao atendimento.

### 5.1 Quando usar — e quando parar

| Use para | Não prossiga quando |
|---|---|
| Confirmar cabo, porta, LED, código de erro ou dano visível | A imagem puder expor senha, documento, conversa privada ou pessoa sem necessidade |
| Guiar uma ação simples com seta, desenho ou laser | A ação oferecer risco físico, elétrico, mecânico ou operacional |
| Congelar o vídeo para analisar um detalhe | O cliente não estiver confortável ou autorizado a mostrar o ambiente |
| Preparar visita ou separar peça correta | For necessária decisão especializada fora da competência do agente |

### 5.2 Roteiro seguro

1. Explique por que a visualização ajudará e confirme que o cliente concorda em iniciar.
2. Oriente a não mostrar documentos, telas privadas, credenciais ou pessoas.
3. Peça que enquadre primeiro o equipamento e o entorno, sem tocar em nada.
4. Use setas, desenho ou apontador para uma instrução por vez; confirme antes de avançar.
5. Use o congelamento para ler detalhes sem exigir que o cliente mantenha o aparelho imóvel.
6. Interrompa diante de risco ou incerteza e escale para o profissional adequado.
7. Registre o que foi observado, a orientação dada e o resultado; trate gravações conforme a política vigente.

> **Limite:** suporte visual é ferramenta de triagem e orientação, não autorização automática para procedimentos de risco. Não presuma consentimento, retenção ou finalidade de uma gravação; confirme as regras vigentes.

## 6. Escalonamento e transferência

### 6.1 Quando escalar

- Há impacto amplo, crítico ou crescente.
- O caso é recorrente ou a solução aplicada não se sustenta.
- A ação necessária está fora da autonomia, acesso ou competência do agente.
- Há dependência de produto, engenharia, contrato, financeiro, segurança ou outra área.
- O cliente menciona cancelamento, medida jurídica ou exposição pública.
- O tom permanece em escalada mesmo após reconhecimento, clareza e tentativa adequada de encaminhamento.

### 6.2 Passagem sem perda de contexto

1. Preencha o relato 4Q + 1S e anexe evidências sanitizadas.
2. Indique impacto, abrangência, status e o que já foi testado.
3. Registre explicitamente o responsável ou time que recebeu o caso.
4. Informe ao cliente que o caso foi encaminhado, quem dará continuidade quando isso estiver definido e como será a comunicação.
5. Ao transferir o chat, use o resumo automático se o recurso estiver disponível e revise o texto; acrescente informações relevantes que tenham faltado.
6. Ao receber uma transferência, apresente-se, confirme que leu o contexto e evite fazer o cliente repetir tudo.

> **Escalar não é “passar o problema”.** O agente mantém a responsabilidade pelo registro e pela comunicação até existir uma transferência de responsabilidade claramente confirmada.

## 7. Registro, acompanhamento e encerramento

### 7.1 Estado do atendimento

Se as etiquetas abaixo estiverem ativas no ambiente, use-as de modo coerente com o estágio real do caso:

| Situação | Registro sugerido na fonte | Quando aplicar |
|---|---|---|
| Investigação em curso | Em análise | Após o atendimento inicial, enquanto ocorre verificação |
| Dependência do cliente | Informação Solicitada | Quando uma informação necessária já foi pedida |
| Dependência de alteração | Aguardando Alteração | Quando outra pessoa ou equipe precisa executar uma mudança |
| Conclusão apresentada | Análise Concluída | Quando a análise terminou e o resultado foi informado |

### 7.2 Inatividade e continuidade

O material de práticas internas registra contatos após 30 minutos, uso de mensagem padrão após 1 hora e encerramento após 2 horas de inatividade em determinados chats. Também descreve regras específicas para Webchat e reabertura de conversas da API oficial.

> **Referência operacional sujeita a atualização:** confirme automações, janela do canal, mensagens cadastradas e política atual antes de aplicar esses tempos. Eles são controles internos e não devem ser apresentados como SLA ao cliente.

### 7.3 Checklist de encerramento

1. Confirme se todas as perguntas do cliente foram respondidas.
2. Registre diagnóstico ou conclusão; se a causa não foi confirmada, declare isso sem transformar hipótese em fato.
3. Documente solução, contorno, testes finais e resultado observado.
4. Informe ao cliente o que foi feito e, quando aplicável, como evitar ou identificar nova ocorrência.
5. Revise anexos e remova dados sensíveis desnecessários.
6. Atualize etiqueta, status, responsável, recorrência e vínculos com tarefa ou backlog.
7. Execute a automação de encerramento adequada e preencha o formulário, se esse fluxo estiver ativo no ambiente.
8. Se houver pendência real, não marque como concluído: registre dono, próximo passo e forma de acompanhamento.
9. Antes de encerrar, verifique se uma transferência por novo assunto exige registrar primeiro a demanda já concluída.

## 8. Cliente nervoso: desescalar antes de resolver

Raiva, ansiedade e impaciência costumam sinalizar perda de controle, pressão de prazo ou histórico ruim. Isso ajuda a escolher a resposta, mas não justifica agressão. Reconheça a experiência sem assumir culpa técnica ainda não apurada.

### 8.1 Sequência humana

1. **Ouça.** Leia a mensagem inteira e confirme o problema com suas palavras.
2. **Reconheça.** Nomeie o impacto concreto: atraso, operação parada, repetição ou incerteza.
3. **Lamente o transtorno.** Um pedido de desculpas pela experiência não equivale a admitir uma causa não investigada.
4. **Resolva.** Faça a pergunta ou ação que realmente destrava o caso.
5. **Avise.** Se depender de acompanhamento, explique o próximo passo e como virá a atualização.
6. **Diagnostique.** Em casos graves ou recorrentes, registre a causa e a prevenção depois de estabilizar a conversa.

### 8.2 Linguagem que reduz tensão

| Evite | Prefira | Por quê |
|---|---|---|
| “Você precisa se acalmar.” | “Entendo a frustração. Vou organizar os próximos passos com você.” | Reconhece sem confrontar |
| “Isso não é bug.” | “Entendo que o comportamento causou confusão. Vou explicar o que ocorre e as opções.” | Informa sem invalidar |
| “Aguarde.” | “Estou verificando os registros. O próximo passo é validar a origem do erro.” | Dá contexto em vez de silêncio |
| “Isso não é com o suporte.” | “Esse ponto depende de outra equipe; vou encaminhar o contexto completo.” | Preserva continuidade |
| “Isso é simples.” | “Vou te guiar uma etapa por vez.” | Não minimiza a ansiedade |
| “Como assim não funcionou?” | “Me descreva o que ocorreu depois desse passo.” | Investiga sem culpar |

> **Em texto:** escreva a empatia de forma explícita, use mensagens curtas e separe reconhecimento, ação e próximo passo. A ausência de resposta pode parecer desinteresse; mantenha presença sem inventar novidade.

## 9. Inteligência emocional do agente

### 9.1 Pausa antes de enviar

Quando uma mensagem acionar irritação, defesa ou pressa, pare por alguns segundos. Reconhecer a própria emoção evita transferi-la ao cliente.

| Habilidade | Aplicação no suporte |
|---|---|
| Autoconsciência | Perceber impaciência, tensão e respostas secas antes do envio |
| Autorregulação | Pausar, reler e escolher uma resposta calma em vez de reagir |
| Motivação | Manter qualidade mesmo em demandas repetitivas ou de alto volume |
| Empatia | Considerar contexto e impacto sem presumir nem concordar com agressões |
| Habilidade social | Comunicar com clareza, presença, respeito e próximos passos |

### 9.2 Revisão de 30 segundos

- Minha resposta está clara para quem lê pela primeira vez?
- Respondi todas as perguntas feitas?
- Há alguma frase ríspida, defensiva ou condescendente?
- Estou afirmando algo que ainda é apenas hipótese?
- Reconheci a situação antes de apresentar a solução?
- O cliente sabe o que acontece a seguir?
- Se citei horário ou prazo, ele está realmente confirmado?
- Como eu receberia esta mensagem no lugar do cliente?

> **Regra de equilíbrio:** valide a emoção, não a agressividade. Não personalize a raiva do cliente, não responda na mesma intensidade e peça apoio quando perceber que perdeu a neutralidade necessária para conduzir o caso.

### 9.3 Fontes internas consultadas

- Práticas Suporte.
- Política de comunicação de problemas — modelo 4Q + 1S.
- Playbook de Inteligência Emocional no Suporte.
- Framework de suporte a cliente nervoso.
- Workshop de Inteligência Emocional no Suporte Técnico.
- Suporte Visual Remoto.

---
