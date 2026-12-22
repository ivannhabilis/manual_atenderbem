# Manual Omnichannel — Configurações & Admin

> Tema 8 de 9 do Manual Omnichannel (AtenderBem / Habilis). Texto extraído das páginas publicadas em https://ivannhabilis.github.io/manual_atenderbem/ (o HTML equivalente traz as capturas de tela; este arquivo traz o conteúdo escrito).
> Capítulos neste arquivo: 12. Cada capítulo é uma página do site com o mesmo nome.

## Capítulos

- Configurações — https://ivannhabilis.github.io/manual_atenderbem/configuracoes.html
- Extensões (Micro-Frontends & SDK) — https://ivannhabilis.github.io/manual_atenderbem/extensoes.html
- Extensões: Criar, Publicar e Instalar — https://ivannhabilis.github.io/manual_atenderbem/extensoes-criar-publicar-instalar.html
- Extensões: Bastidores do Projeto — https://ivannhabilis.github.io/manual_atenderbem/extensoes-bastidores.html
- Extensões: Tour Guiado (Nível 2) — https://ivannhabilis.github.io/manual_atenderbem/extensoes-tour-guiado.html
- Webapps: páginas do fornecedor dentro do atendimento — https://ivannhabilis.github.io/manual_atenderbem/webapps.html
- Tour Guiado no Sistema Inteiro — Planejamento — https://ivannhabilis.github.io/manual_atenderbem/tour-guiado-planejamento.html
- Gerenciador e Automatizador de Backups — https://ivannhabilis.github.io/manual_atenderbem/backups.html
- Mural de Novidades (comunicados) — https://ivannhabilis.github.io/manual_atenderbem/mural-de-novidades.html
- Novidades da Versão 14.2 — https://ivannhabilis.github.io/manual_atenderbem/novidades-14-2.html
- Novidades das Versões 14.3 e 14.4 — https://ivannhabilis.github.io/manual_atenderbem/novidades-14-4.html
- Links de Compartilhamento (raw.githack) — https://ivannhabilis.github.io/manual_atenderbem/links-compartilhamento.html

---

# Configurações

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/configuracoes.html*

**Resumo.** Área administrativa da plataforma: filas, usuários, pausas, campanhas, automações e mais.

*Figura: Menu lateral de Settings com as categorias administrativas.*

## 1. Categorias de configuração

O menu **Settings** reúne as seguintes áreas:

- 🏷️
  **Queues** — filas de atendimento.
- 👤
  **Users** — usuários/agentes.
- ☕
  **Breaks** — pausas.
- 📣
  **Campaigns** — campanhas.
- 📞
  **Auto-dialer** — discador automático.
- 📝
  **Surveys** — pesquisas de satisfação.
- 🤖
  **Assistants** — assistentes.
- 🤝
  **CRM and Tasks** — ajustes de CRM e tarefas (submenu).
- 👥
  **Contacts** — configurações de contatos (submenu).
- ⚙️
  **Automation** — automações (submenu).
- 📁
  **Records** — registros (submenu).
- 🏷️
  **Labels** — rótulos (submenu).
- 👥
  **Groups** — grupos (submenu).
- 🎫
  **Ticket** — configurações completas de tickets (classificações, motivos, SLA, campos e automações — ver guia detalhado).
- 📊
  **Custom Reports** — relatórios personalizados.
- ⚡
  **Productivity Monitoring** — monitoramento de produtividade (submenu).
- 🧾
  **Audit Log** — log de auditoria.
- 🌐
  **General** — configurações gerais.
- 🔌
  **Extensões** — gerenciamento de micro-frontends e integrações customizadas (ver guia detalhado).

## 2. Exemplo: Filas (Queues)

A tela de **Queues** permite cadastrar e gerenciar as filas de atendimento.

*Figura: Tela de Filas com botões de API Documentation e Add, e grade de filas.*

### Recursos da tela

- **API Documentation** — acesso à documentação da API.
- **Add** — adiciona uma nova fila.
- **Search** — busca dentro da grade.

### Colunas da grade de filas

| Coluna | Descrição |
|---|---|
| ID | Identificador da fila. |
| Queue | Nome da fila. |
| WhatsApp Number | Número de WhatsApp vinculado. |
| Name | Nome associado. |
| Number | Outro campo numérico. |
| Type | Tipo da fila. |
| Server | Servidor associado. |
| Last modified | Data da última modificação. |
| Functions | Ações (editar/excluir). |

> **Veja também:** o Carrinho Sincronizado com CRM é habilitado na configuração da fila (campos `syncedcart*`, `localcatalogenabled` e `productgroups`). Consulte o capítulo dedicado para o guia completo de ativação.

> **Observado:** no ambiente de exemplo, a lista de filas estava vazia (“No data”), ou seja, nenhuma fila havia sido cadastrada ainda.

## 4. Usuários (Users)

A tela de **Users** gerencia as contas da equipe. No topo, três contadores resumem a equipe (ex.: 17 / 8 / 23) e há o botão **Add** para incluir usuários.

*Figura: Lista de usuários com tipo (Administrator, Supervisor, Agent) e ações.*

### Colunas da grade

| Coluna | Descrição |
|---|---|
| Name | Nome completo (com avatar de iniciais). |
| User | Login / nome de usuário. |
| Sector | Setor (ex.: Financeiro). |
| Position | Cargo. |
| Type | Tipo: Administrator, Supervisor ou Agent. |
| Created On | Data/hora de criação da conta. |
| ID | Identificador do usuário. |
| Functions | Ações: calendário, chave (permissões), perfil, excluir. |

> **Observado:** a base de exemplo continha 48 usuários, com perfis como Administrator (admin, gerente, Suporte Habilis, etc.), Supervisor (supervisor, Athyanielly, robson-supervisor) e Agent (ivann, Mobile01, teste, julia, entre outros).

## 5. Relatório de Pausas (Break Report)

Em **Reports › Break Report**, há um relatório de tempo de pausa por agente. O filtro **Period** define o recorte.

*Figura: Break Report com colunas por tipo de pausa (Lanche da manhã, Almoço, etc.) e Total.*

A grade lista cada agente e, para cada tipo de pausa cadastrado, o tempo acumulado no período:

- **Available** e **Logged in** — tempo disponível e logado.
- **Lanche da manhã**, **Almoço**, **Lanche da tarde** — pausas padrão.
- **Conferência de medidas com os colaboradores**, **Visita externa** — pausas operacionais.
- **teste**, **testando2**, **testeteste**, **Fim expediente** — pausas personalizadas/do ambiente.
- **Total** — soma do tempo de pausa.

## 6. Central de Ajuda (Help)

*Figura: Widget de suporte aberto pelo ícone Help, com opções de atendimento e base de conhecimento.*

O ícone **Help** (ponto de interrogação) abre um widget de suporte à direita da tela, com a mensagem “Olá! Como podemos ajudá-lo hoje?” e opções:

- **Iniciar atendimento** — inicia um atendimento por chat.
- **Buscar ajuda** — consulta a base de conhecimento.
- Abas **Início**, **Ajuda** e **Chat** na parte inferior.

## 7. Grupos de Acesso (permissões por perfil)

O **Grupo de Acesso** é um recurso transversal do sistema: conecta usuários a funcionalidades de forma controlada, garantindo que cada colaborador visualize e interaja apenas com as informações pertinentes à sua função. Pode ser configurado em diversas funções do sistema.

> **Nota para administradores:** as restrições *não* afetam a visão do administrador. Administradores são membros automáticos de todos os grupos e possuem acesso a todas as funcionalidades.

### Configuração

Além de definir os membros no momento da criação do grupo, é possível gerenciá-los posteriormente pelo campo **“Grupos de acesso”** nas configurações individuais de cada usuário (ver a seção *Usuários*, acima).

### Onde os Grupos de Acesso são aplicados

| Área | Como funciona | Observações e exceções |
|---|---|---|
| Etiquetas de Chat (Tags) | Define quem pode aplicar a etiqueta. | Impede apenas a aplicação por quem não é membro — não impede a visualização. Se o usuário receber um atendimento com etiqueta de um grupo ao qual não pertence, a etiqueta continuará visível para ele. |
| Funil no CRM | Determina quais usuários podem utilizar um funil específico. | Se nenhum grupo for selecionado, o funil fica invisível para todos os usuários comuns — acessível apenas para administradores. |
| Mensagens Pré-Definidas | Com grupo definido, apenas membros veem a resposta rápida na lista de envio. | Ideal para organizar a comunicação por equipes (ex.: Suporte, Vendas), evitando poluição visual. Se nenhum grupo for selecionado, a mensagem fica visível para todos. |
| Agenda de Contatos | Aqui o recurso é chamado de “Grupo de Contatos” e segmenta a base de clientes, definindo quais usuários acessam determinados contatos. | Exceção: se o usuário tiver a permissão “Acesso a todos os contatos” ativa, verá a agenda completa independentemente do grupo configurado. |
| Relatórios Personalizados | Define quem pode visualizar e consumir os dados de um relatório. | Segurança: se nenhum grupo for selecionado, o acesso é exclusivo para Superadmins. |

## 8. Horário de Atendimento

A partir da **versão 13**, o sistema conta com um módulo próprio de **Horário de Atendimento**. Ele substitui a montagem de expediente dentro da URA/fluxos (“Tabela de Horário”) por um cadastro centralizado, que considera datas especiais e feriados.

> **Integração com o resto do sistema:** o módulo é aplicado em *Configurações* (nova seção **“Horários”** dentro de “Cadastros” para a parametrização geral), no cadastro de *usuários* (Agentes e Supervisores) e nas *configurações das filas*. Nos *Fluxos de Automação*, ganha variáveis e um elemento específico.

### Os dois pilares

- **Feriados** — determina os feriados únicos ou anuais considerados pelo sistema.
- **Horário de Atendimento** — define o expediente padrão e o comportamento esperado em datas especiais e feriados.

Ao vincular um Horário de Atendimento condizente com a atividade de um colaborador ou de uma fila, o sistema passa a aplicar automaticamente o expediente definido.

### Cadastro de Feriado

| Campo | Descrição |
|---|---|
| Nome | Nome do feriado que está sendo cadastrado. |
| Data | Dia do feriado. O sistema não permite mais de um feriado para o mesmo dia. |
| Tipo | Nível do feriado: Municipal, Estadual, Nacional ou outro. |
| Recorrente (repete todo ano) | Se ativado, determina a repetição anual a partir do momento em que foi cadastrado. |
| Ativo | Disponível na lista: indica se aquele feriado deve ou não ser considerado pelo sistema. |

### Cadastro de Horário

| Campo / aba | Descrição |
|---|---|
| Nome | Nome do expediente criado (pode ser definido por setor, por exemplo). |
| Descrição (opcional) | Explicação de para que serve o horário criado. |
| Mensagem para clientes (opcional) | Mensagem padrão exibida quando o cliente entra em contato fora do expediente. |
| Aba “Semanal” | Define os horários por dia da semana para o expediente padrão, em período único ou dividido. Após definir o horário de um dia, o sistema oferece a opção de reaplicar os períodos em outros dias. / Observações: os períodos não podem se sobrepor e os horários devem seguir ordem cronológica. |
| Aba “Feriado” | Determina a configuração usada caso o dia atual seja feriado. Chave “Aberto em feriados”: se desativada, não há expediente no dia e só se configura a mensagem fora do horário; se ativa, além da mensagem é possível configurar o horário de funcionamento a ser seguido nos feriados. |

### Lista e funções do horário

- **Ativo** — indica se o Horário de Atendimento está ativo. Desativado, ele não é exibido para seleção nas configurações das filas e dos usuários.
- **Datas Especiais** — acrescenta datas com exceção no expediente que não são feriados (ex.: Dia da Mulher ou aniversário da empresa). Ao definir a data, o sistema exibe as mesmas opções de configuração dos feriados.
- **Visualizar Calendário** — análise visual, por mês, de como os dias de expediente estão definidos, com cores diferentes por tipo de data.
- **Testar Configuração** — testa, com base no dia e horário informados, se o sistema considerará o expediente aberto ou fechado.

### Prioridade do sistema (expediente)

1. **Data Especial** — se houver data especial criada para o dia atual, ela é considerada acima de qualquer outra configuração.
2. **Feriado** — se não houver data especial e o dia for feriado, aplica-se a configuração definida para feriados.
3. **Horários de Atendimento** — se não houver feriado nem data especial, consideram-se os horários diários padrão.

### Vínculo em filas e usuários

| Onde | Como definir | Prioridade |
|---|---|---|
| Filas | Na aba “Configurações” da fila, selecione o horário desejado no campo “Horário de Atendimento” e salve. | 1. Horário de Atendimento definido na fila; 2. Tabela de Horário da Fila; 3. Tabela de Horários da URA. |
| Usuários (Agentes e Supervisores) | Nas configurações gerais do usuário, selecione e salve o Horário de Atendimento que o sistema deve considerar para o seu login. | 1. Horário de Atendimento definido no usuário; 2. Tabela de Horário do Usuário (determina o expediente em que o usuário é autorizado a logar). |

### Horário de Atendimento nas automações

Na criação de URAs e fluxos de automação é possível aplicar o Horário de Atendimento com um elemento próprio — sem a complexidade do antigo elemento “Tabela de Horário”. Basta configurar o elemento com o **ID do Horário de Atendimento** desejado: o sistema valida automaticamente dias e datas para o momento atual e direciona o fluxo para **“Aberto”** ou **“Fechado”**.

Para montar um fluxo único que atenda a todos os casos fora de horário, use as variáveis exclusivas da aba “Horário de Atendimento”. Com `bh_reason_label` ou `bh_reason` é possível obter o motivo do fechamento (data especial, feriado etc.) e ramificar caminhos diferentes dentro do mesmo fluxo.

## 9. Fila Webchat v2

A versão 2 reformula a infraestrutura do canal Webchat da plataforma, com maior controle de comportamento, ferramentas de integração para dados autenticados e integração nativa com fluxos e URA.

### Principais inovações

- **Identificação direta de clientes** — transmissão de parâmetros (ID, Nome e atributos customizados) direto pelo script do site, eliminando atendimentos anônimos para usuários logados.
- **Migração transparente entre canais** — links seguros que transferem atendimentos do WhatsApp ou de outros canais para o Webchat, mantendo o vínculo do contato.
- **Cartões dinâmicos com auto-atualização (WebCards)** — atualização em tempo real de Cartões de Informação já enviados na tela do cliente, sem reenviar mensagens.
- **Recursos avançados na URA** — botões de resposta rápida, questionários em formulário único e fluxos encadeados (Flows) com captura de variáveis.
- **Suporte a PWA** — transforma o chat em aplicativo web progressivo instalável no dispositivo do usuário.

### Criando uma nova fila Web Chat

1. No menu principal do sistema, acesse **Filas**.
2. Clique no botão **+ Adicionar**.
3. No campo **Tipo**, selecione **Web Chat**. Todas as novas filas já são criadas nativamente na arquitetura da Versão 2.
4. Defina o nome da fila e confirme a criação.

> A maioria das abas da fila Webchat compartilha a mesma lógica de configuração dos demais canais, com pequenas variações de disponibilidade: **Configurações Gerais e SLAs** (distribuição, limites e prazos), **Mensagens** (modelos e avisos, exceto pesquisa de qualidade) e **Recursos Adicionais** (Catálogo e Produtos, API e Webhooks, Configurações de IA e Assistência/Suporte Remoto).

### Parâmetro crítico: “Abrir atendimento automaticamente”

Localizado na aba **Configurações**, define o momento exato em que um atendimento de Webchat é iniciado e influencia diretamente o volume de atendimentos gerados.

| Opção | Comportamento no sistema | Cenário de uso |
|---|---|---|
| Sim | Abre a sessão e o protocolo no painel assim que o visitante acessa e carrega a página web. Eventos de navegação e mudança de URL geram registros no histórico. | Monitoramento ativo de visitantes e abordagem proativa imediata. |
| Não (recomendado) | O atendimento só é criado no sistema quando o visitante efetivamente envia uma mensagem. | Evita sobrecarga na fila e geração de atendimentos “fantasmas” por simples navegação. |

### Personalização do App Web

A aba **Configurações do App Web** concentra as definições visuais, interativas e de marca do widget de chat:

| Módulo | Propriedades configuráveis | Detalhamento e boas práticas |
|---|---|---|
| Aparência | Inicialização automática (On/Off); enviar eventos de navegação; exibir balão de abertura; iniciar atendimento na abertura; título do cabeçalho e subtítulo; temas e cores (cor primária e fundo do chat); imagem de fundo opcional. | Define a identidade visual da janela de conversa. Atenção: se for injetar dados personalizados do cliente via JavaScript, mantenha a Inicialização automática desativada. |
| Botão de Acesso | Tipo de ícone (ícones prontos, até 2 letras ou emoji); formato (redondo, quadrado com bordas retas ou arredondadas); tamanho do botão e intensidade de sombra; animação de atenção (pulsar); mensagem de convite (CTA). | Personaliza o botão flutuante. A Mensagem de Convite permite balões chamativos (ex.: “Precisa de ajuda com seu pedido?”) com tempo de exibição, atraso e opção de dispensa manual (x). |
| App (PWA) | Habilitar instalação como aplicativo; nome do app, descrição e cores do tema; ícones, favicons e splash screens. | Permite instalar o Webchat como Progressive Web App independente no celular ou computador. |
| Perfil da Empresa | Logotipo (formato quadrado/JPG recomendado); descrição do perfil; telefone de contato e website; links de redes sociais. | Informações exibidas no modal institucional quando o usuário clica no ícone de informação no cabeçalho do chat. |

#### Imagem de fundo do chat

Na aba **Aparência** é possível trocar a cor lisa do fundo da conversa por uma imagem, no mesmo espírito do papel de parede do WhatsApp e do Telegram. A imagem aparece atrás das mensagens; enquanto ela não existe, segue valendo a cor definida em **Fundo do chat**.

- **Formatos e limite:** PNG, JPG, WEBP ou GIF, até 5 MB. Imagens com mais de 1920 px de largura são reduzidas no envio.
- **Modo de exibição:** em *Cobrir a área*, a imagem ocupa todo o fundo e é recortada nas bordas quando a proporção da tela é diferente da da imagem; em *Repetir em mosaico*, ela é repetida no tamanho original, indicada para padrões e texturas.
- **Suavizar a imagem:** cobre a foto com a cor **Fundo do chat** na intensidade escolhida, para o texto das mensagens continuar legível sobre a imagem.

O envio mostra a barra de progresso e libera os botões para **trocar** ou **remover** a imagem; sem nenhuma enviada, o bloco indica *Sem imagem*. A troca só passa a valer para os visitantes depois de **salvar a fila**.

**Boa prática:** use imagens com contraste baixo (texturas leves, gradientes suaves) e mantenha **Suavizar a imagem** acima de zero. Fundos com muita informação ou cores saturadas competem com os balões e prejudicam a leitura das mensagens.

### Integração via SDK

Na aba **Integração (SDK)** fica a biblioteca JavaScript para inserir no site e controlar o chat programaticamente. O script básico vai antes do fechamento da tag `</body>`:

```
<script type="module">
  (function (d) {
    window.omniChatQueueId = 155; // Substitua pelo ID da sua fila
    var s = d.createElement('script'); s.async = true;
    s.src = 'https://w-a-tend.online/webchat.min.js';
    (d.head || d.body).appendChild(s);
  })(document);
</script>
```

Para identificar usuários logados e evitar cadastros anônimos, desligue a **Inicialização automática** no painel e injete os dados antes de inicializar:

```
<script>
  (function boot() {
    if (!window.omniChat || !window.omniChat.configLoaded) return setTimeout(boot, 50);

    // Identificação do usuário logado
    window.omniChat.clientId = "cliente-42";
    window.omniChat.clientName = "João da Silva";

    // Metadados adicionais em formato JSON (disponíveis para URA e variáveis)
    window.omniChat.clientData = JSON.stringify({ plano: 'ouro', pedido: 12345 });

    // Inicia e renderiza o chat na página
    window.omniChat.initialize();
  })();
</script>
```

### Métodos principais do SDK

| Método / propriedade | Ação executada |
|---|---|
| `window.omniChat.show()` | Abre e exibe a janela do chat na tela. |
| `window.omniChat.hide()` | Oculta ou fecha a janela do chat. |
| `window.omniChat.viewState` | Retorna o estado da janela ( `'opened'` ou `'closed'` ). |
| `window.omniChat.initialize()` | Monta e conecta o chat. Necessário apenas quando a Inicialização automática está desligada. |
| `window.omniChat.destroy()` | Remove o elemento de chat da página. |

### Elementos específicos para URA e automações

- **Enviar Mensagem com Botões** — botões de resposta rápida no corpo do chat, com tratamento estruturado da resposta para ramificação de menus.
- **Solicitar Permissão de Notificações** — card que pede permissão para alertas no navegador, avisando o cliente sobre atualizações mesmo com o site em segundo plano. *Em iOS (iPhone), as notificações dependem da instalação do Webchat via PWA.*
- **Enviar Formulário** — dispara um formulário cadastrado no sistema, com suporte a valores pré-preenchidos como sugestão.
- **Enviar Fluxo de Formulário** — envia etapas/questionário sequencial; o Fluxo de Formulário deve ser criado antes em `Configurações › Cadastros › Fluxos de Formulário`.
- **Enviar Cartões de Informação (WebCard)** — ao usar o prefixo `webcard_` nas variáveis do modelo (ex.: `{{webcard_nome}}` ), qualquer alteração posterior dessa variável na URA atualiza o card já exibido, sem gerar novas mensagens.
- **Gerar Link de Migração para Webchat** — cria uma URL única salva em `{{webchat_migration_link}}`; ao abrir o link, o sistema associa o contato existente ao novo canal.
- **Enviar Mensagem com Produtos** — catálogo de produtos para o cliente; a apresentação de mais de um produto no modo *Carrossel* é exclusiva do WebChat V2.
- **Enviar Pedido (Order)** — ordem de compra detalhada com itens, subtotal, descontos, frete e link de pagamento, criando um painel de resumo no topo do chat.
- **Atualizar Status do Pedido** — muda a etapa do pedido em tempo real (ex.: “Recebemos seu pagamento”, “Preparando pedido”, “Concluído”).

> **Tratamento assíncrono de formulários:** o formulário é enviado e a URA prossegue; as respostas são capturadas pelo Gatilho de Mensagem configurado com o tipo *Resposta de flow*. Os valores preenchidos ficam disponíveis no padrão `{{message_flow_<ID_DO_CAMPO>}}` (ex.: `{{message_flow_90bd3ec03}}`).

### Guia rápido de implementação

1. **Criar a fila:** em Filas › + Adicionar, selecione **Web Chat** e defina “Abrir atendimento automaticamente” = **Não**.
2. **Customizar o layout:** em Configurações do App Web, personalize cores, ícone do botão, CTA e perfil institucional.
3. **Integrar no site:** insira o script na página HTML e, se houver autenticação, injete `clientId`, `clientName` e `clientData` antes de chamar `initialize()`.
4. **Construir a URA/fluxos:** configure blocos de mensagens, botões, formulários com gatilho *Resposta de flow* e cartões dinâmicos com prefixo `webcard_`.

## 10. Painel de Instâncias (parceiros e revenda)

Quando um novo parceiro é configurado, é definido um **arquivo de configuração base** com as informações dele e um **ID**. Esse ID é usado como referência nas instâncias dos clientes, definindo a relação entre eles e reunindo-as no **Painel de Instâncias**.

A cada instância criada, o sistema usa a referência do ID e repassa para a instância cliente as configurações associadas ao parceiro — ou seja, o painel é o ponto único de gestão das instâncias de uma mesma base de configuração.

### Exclusão da instância do parceiro

- As instâncias dos clientes **continuam existindo e recebendo atualizações**, mas deixam de estar disponíveis em um painel para serem configuradas e alteradas.
- A solução é **migrá-las** para outro painel existente ou criar um novo painel em uma nova instância para gerenciá-las.
- Ao colocá-las em um painel já existente, elas passarão a receber a configuração do respectivo parceiro dono daquele painel.

> **Atenção:** migrar instâncias para outro painel implica herdar a configuração do parceiro daquele painel. Planeje a migração antes de excluir a instância do parceiro.

## 11. Pacote de Customização (marca e identidade visual)

O pacote de customização permite aplicar a identidade visual do parceiro/cliente ao sistema: logos e paleta de cores.

### Logos

| Posição | Formato | Observações |
|---|---|---|
| Logo Header (Dashboard) | `.SVG` | Localizado no canto superior esquerdo, sobre a barra de header no topo da tela de Dashboard. O logo fica sobre um fundo branco. |
| Logo Página Login | `.SVG` | Fica na tela de login, acima dos campos de Usuário e Senha. O logo fica sobre fundo com a cor principal — se a cor for escura, recomenda-se gerá-lo em branco. |
| Ícone / Favicons | `.ICO` e `.PNG` | Conjunto de tamanhos para favicon e ícones do app. Atenção: o logo não pode infringir direitos de terceiros. |

Formatos `.PNG` gabaritados para ícone: 16×16, 32×32, 64×64, 72×72, 96×96, 128×128, 144×144, 152×152, 192×192, 384×384 e 512×512 px.

### Configuração de cores

Sete variáveis controlam o tema da interface:

| Variável | Aplicação |
|---|---|
| `headerColor` | A cor de fundo do cabeçalho. |
| `headerFgColor` | A cor da fonte dos ícones do cabeçalho. |
| `headerSelectedColor` | A cor de fundo do ícone selecionado no cabeçalho. |
| `primaryColor` | A cor de fundo da aba/botão selecionado. |
| `primaryFgColor` | A cor da fonte de alguns botões de ação, como o atualizar em relatórios e o adicionar na agenda de contatos. |
| `primaryBgColor` | A cor de fundo clara da aba não selecionada. |
| `headerAlertColor` | A cor da bolinha de alerta quando há notificação ou novo atendimento. |

- `primaryColor` costuma receber a cor principal do parceiro.
- Se a cor do parceiro for escura, recomenda-se fonte clara no header — e vice-versa, sempre preservando o contraste entre `headerColor` e `headerFgColor`.
- `headerSelectedColor` é normalmente um tom mais claro que o header; `headerAlertColor` costuma ser uma cor de destaque em relação ao header.

> **Exemplos do pacote:** os valores vistos no material de customização (`headerColor #3D1B6F`, `primaryBgColor rgba 127, 9, 182 / 1`, `headerAlertColor #FF3C78`, entre outros) são *amostras de demonstração do parceiro*, não padrões obrigatórios do sistema.

## 12. Suporte Visual Remoto

O **Suporte Visual Remoto** é um recurso de apoio ao atendimento com inteligência visual e realidade aumentada — “muito mais que uma videochamada”. O cliente clica em um link (por exemplo, no WhatsApp) e a câmera abre, **sem instalar aplicativos**. O agente enxerga a cena do cliente ao vivo e conduz a resolução desenhando na tela, apontando com laser e congelando o vídeo.

- **Zero instalação** — acesso por link único, sem login e sem app.
- **Realidade aumentada** — o agente desenha na tela do cliente e usa setas e apontador laser para guiar.
- **Congelamento (Freeze)** — pausa o vídeo para analisar detalhes em alta definição.
- **Auditoria e compliance** — tudo gravado e atrelado ao atendimento e ao CRM, com relatórios de gestão.

Pontos-chave que definem o uso e a operação: a cobrança é por **sessões simultâneas** (não por quantidade de agentes; instâncias de parceiro têm 1 licença incluída desde a v10.1); o convite pelo **botão do WhatsApp** abre a câmera em navegador embutido **sem a função de Zoom** — para ampliar, envie o **link de texto**; **não é possível transferir o atendimento durante a sessão de vídeo**; o **OCR** exige chave do Google cadastrada e pacote de **IA Avançada**; o cliente precisa **aceitar os Termos de Uso** (inclusive a gravação) antes de a câmera abrir (LGPD); e o supervisor acompanha um **indicador de status** e pode **cancelar a sessão**.

O recurso aparece na aba **Recursos Adicionais** da fila (inclusive da Webchat v2) como *Assistência/Suporte Remoto*.

> **Capítulo completo:** veja o guia dedicado Suporte Visual Remoto com licenciamento, acesso e diferença técnica do botão do WhatsApp, recursos, OCR e IA avançada, LGPD, supervisão, limitações, comparativo com WhatsApp/Meet, os oito segmentos com casos de uso e argumento de venda, passo a passo operacional e FAQ.

---

# Extensões (Micro-Frontends & SDK)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/extensoes.html*

**Resumo.** Integração avançada, barramento de eventos em tempo real e SDK de desenvolvimento para acoplar aplicativos externos ao AtenderBem.

> **Arquitetura de Micro-Frontends:** O AtenderBem implementa uma arquitetura baseada em sandboxing (via iframes isolados e Web Workers em segundo plano) que permite a incorporação de aplicativos web de terceiros. Essas aplicações se integram perfeitamente às telas de chat, CRM e cadastros usando o barramento de comunicação do SDK `omni`.

## 1. Visão Geral e Conceitos Básicos

A funcionalidade de **Extensões** (localizada administrativamente no path `/base/config/extensioninstalls`) resolve o clássico problema de silos de software em centrais de atendimento. Em vez de forçar o agente de suporte ou vendas a alternar entre o AtenderBem e um ERP/CRM corporativo externo (gerando cliques repetitivos e lentidão), a plataforma permite embutir telas e automações personalizadas no fluxo de trabalho.

A comunicação ocorre através de um protocolo bidirecional seguro, em que o AtenderBem (o "Host") expõe APIs de leitura e escrita e envia notificações de eventos do sistema, e a extensão (o "Guest") responde e executa ações de interface.

*Figura: Fluxo de encapsulamento e integração segura por trás das extensões de tela.*

---

## 2. Central de Gerenciamento (/base/config/extensioninstalls)

É a tela destinada aos administradores da instância para homologar e parametrizar as extensões de produção. A grade de controle reúne as seguintes colunas:

- **Instalação:** O rótulo amigável (label) atribuído à extensão.
- **Extensão:** O identificador exclusivo textual (extid) que mapeia o aplicativo.
- **Estado:** Status ativo ou inativo da extensão ("Habilitada" ou "Desabilitada").
- **Avisos:** Erros de manifesto ou dependências ausentes na instância.
- **Entrega:** Critérios de público-alvo (audiência) e permissões de quem poderá visualizar o recurso.
- **Canal:** Estado do barramento de comunicação e segurança da extensão.
- **Verificado em:** Data e hora da última validação e atualização do manifest.

### Ações Administrativas Disponíveis

| Operação | Descrição Técnica | Efeito Prático |
|---|---|---|
| Add (Adicionar) | Dispara o diálogo de instalação exigindo a URL pública do `manifest.json`. | Realiza a leitura remota via fetch, valida o JSON, mapeia as contribuições e inclui a extensão na grade como ativa. |
| Edit (Configurar) | Abre o formulário de edição de variáveis de ambiente. | Permite que o administrador preencha segredos, chaves de API externas e tokens exigidos por aquela extensão específica. |
| Toggle (Habilitar/Desabilitar) | Chama o serviço interno `admin.setEnabled(id, boolean)`. | Garante o desligamento de segurança imediato de qualquer script ou iframe da extensão em todas as sessões ativas de agentes. |
| Refresh Manifest (Sincronizar) | Executa `admin.refreshManifest(id)`. | Força uma requisição de bypass de cache para ler novamente o `manifest.json` hospedado no servidor do fornecedor, atualizando versões e caminhos de tela. |
| Rotate Token (Rotacionar) | Executa `admin.rotateToken(id)`. | Rotaciona a chave de criptografia exclusiva usada pelo Webhook e barramentos da extensão. Alerta: o token anterior para de funcionar de imediato. |
| Reset Breaker (Rearmar Disjuntor) | Chama `admin.resetChannelBreaker(id)`. | Rearma o fusível de segurança contra abuso de chamadas. Se uma extensão gerar requisições descontroladas ou loops, o AtenderBem desliga o barramento daquele canal. Esta ação o reativa. |
| Remove (Remover) | Exclui o registro e desinstala o plugin. | Elimina permanentemente a extensão da instância do cliente, limpando seus dados associados e retirando seus botões das telas. |

---

## 3. O SDK Global: Objeto `omni`

Quando o AtenderBem cria o iframe de uma extensão, ele injeta automaticamente na janela global um SDK sob a variável `window.omni`. Todas as APIs retornam **Promises**, facilitando o encadeamento via `async/await`.

Abaixo está a documentação profunda de todas as APIs disponíveis no SDK, separadas por namespace operacional:

### 3.1. Sessão & Metadados (`omni.session`)

Permite à extensão mapear onde está executando e quem a está operando.

- `omni.session.getUser()` Leitura Retorna dados do agente logado na sessão ativa. **Retorno:** `Promise<{ id: number, name: string, type: string, email: string, queues: number[], groups: number[] }>`
- `omni.session.getPermissions()` Leitura Retorna os privilégios administrativos e operacionais do usuário. **Retorno:** `Promise<{ isAdmin: boolean, isSupervisor: boolean, isSuperAdmin: boolean, flags: object }>`
- `omni.session.getLocale()` Leitura Devolve o idioma e a formatação regional ativa na conta do agente (padrão BCP 47). **Exemplo:**
  ```
  const locale = await omni.session.getLocale(); // Retorna "pt-BR"
  ```
- `omni.session.getTheme()` Leitura Informa se o sistema está em modo claro ou escuro e fornece os tokens de cor da marca corporativa (primária, secundária, fundos). **Retorno:** `Promise<{ mode: "light" | "dark", tokens: Record<string, string> }>`
- `omni.session.getInstance()` Leitura Informa o nome e domínio do cliente, permitindo segmentar comportamentos no ERP. **Retorno:** `Promise<{ name: string, domain: string, hostVersion: string, viewVersion: string }>`

### 3.2. Navegação (`omni.nav`)

Permite navegar e ler parâmetros da URL do sistema sem forçar um recarregamento (SPA).

- `omni.nav.getRoute()` Leitura Lê o path e os parâmetros da rota principal em que o agente se encontra. **Retorno:** `Promise<{ path: string, params: object, query: object }>`
- `omni.nav.navigate(rota)` UI Redireciona o AtenderBem para outra rota interna (ex: abrir o Kanban de Tickets). **Argumentos:** `rota: string | string[]` (ex: `["/base", "ticketspanel"]` )
- `omni.nav.openFullscreen(contributionId)` UI Abre uma contribuição de tela cheia declarada no manifest da própria extensão.

### 3.3. Gestão de Chats (`omni.chats`)

Este é o núcleo das integrações de atendimento, fornecendo acesso direto aos chats.

- `omni.chats.getSelected()` Leitura Obtém detalhes do atendimento que está atualmente aberto e focado na tela do atendente. **Retorno:** `Promise<ChatObject>` contendo ID, fila, usuário, canal de origem, protocolo e o objeto completo de contato (nome, telefone).
- `omni.chats.select(chatId)` UI Força o AtenderBem a focar e abrir a janela de chat do ID especificado.
- `omni.chats.get(chatId)` Leitura Lê dados completos de um chat específico (mesmo que não esteja aberto na tela).
- `omni.chats.listMine()` Leitura Lista todos os chats ativos sob custódia do próprio agente.
- `omni.chats.getMessages(chatId)` Leitura Retorna o histórico de mensagens trocadas no chat especificado.
- `omni.chats.sendMessage(chatId, opts)` Escrita Envia uma mensagem (texto ou mídia) em nome do agente no chat. **Argumentos:** `chatId: number`, `opts: { text: string, fileId?: number }`
- `omni.chats.transfer(chatId, opts)` Escrita Transfere o atendimento ativo para outro atendente ou fila de espera. **Argumentos:** `opts: { queueId?: number, userId?: number }`

### 3.4. Catálogo & Carrinho de Compras (`omni.cart`)

API extremamente robusta para e-commerce integrado e envio de links de catálogo do WhatsApp.

- `omni.cart.get(opts?)` Leitura Lê os itens presentes no carrinho de compras do chat ativo ou de outro chat visível. **Retorno:** `Promise<{ total: number, items: Array<{ productId: number, name: string, price: number, qty: number, discount?: number }> }>`
- `omni.cart.add(productId, opts)`, `omni.cart.setQuantity(productId, qty, opts)`, `omni.cart.remove(productId, opts)` e `omni.cart.mutate(ops, opts)` Escrita Corrigido na versão 1.1.0 da demo: `mutate` não recebe `{ ops: [...] }`; ela recebe a lista de operações como primeiro argumento. Para evitar erro de assinatura, a demo passou a usar `cart.add`, `cart.setQuantity` e `cart.remove` diretamente, mantendo também um orçamento local independente quando o atendimento não possui carrinho sincronizado. **Exemplo correto:** `await omni.cart.add(1201, { qty: 1 })` ou `await omni.cart.mutate([{ op: "add", productId: 1201, qty: 1 }])`.
- `omni.cart.sendCartMessage(opts)` Escrita Dispara um link direto do carrinho interativo no WhatsApp do cliente com um botão "Ver Meu Carrinho". **Argumentos:** `opts: { bodyText?: string, buttonText?: string }`
- `omni.cart.setFreight(valor)` Escrita Seta o valor de frete na unidade da moeda da transação.
- `omni.cart.convert()` Escrita Fecha o carrinho e gera um pedido formal ou oportunidade vitoriosa.

### 3.5. Formulários Dinâmicos (`omni.forms`)

Permite acionar interfaces nativas de captura de dados sem precisar desenhar o HTML.

- `omni.forms.openDynamic(opts)` UI Abre um modal nativo e desenha um formulário interativo completo na hora, baseado na definição do JSON fornecido. O AtenderBem gerencia a validação de obrigatoriedade e devolve as respostas estruturadas ao fechar. **Tipos de campos suportados:** **Exemplo de chamada estruturada:**
  | Código | Tipo | Descrição |
  |---|---|---|
  | 1 | Texto simples | Input de texto padrão. |
  | 2 | Área de texto | Textarea para parágrafos. |
  | 3 | Inteiro | Input numérico de inteiros. |
  | 4 | Decimal | Input de ponto flutuante/dinheiro. |
  | 20 | Título | Elemento visual para organizar seções. |
  | 22 | Imagem | Exibe uma imagem a partir de uma URL ou URI Base64. |
  ```
  const formData = await omni.forms.openDynamic({
    name: "Cadastro de Faturamento",
    fields: [
      { id: "lbl_header", label: "Dados Fiscais", type: 20 },
      { id: "cnpj", label: "CNPJ da Empresa", type: 1, required: true, width: 6 },
      { id: "ie", label: "Inscrição Estadual", type: 1, required: false, width: 6 }
    ]
  });
  if (formData) {
    console.log("CNPJ:", formData.cnpj);
  }
  ```

### 3.6. CRM & Oportunidades (`omni.crm`)

Fornece integração profunda com o módulo de vendas.

- `omni.crm.create(dados)` Escrita Cria uma oportunidade de venda no funil do CRM. **Campos obrigatórios:** `pipelineId` e `title`. **Campos aceitos:** `stageId, description, value, recurrentvalue, freight, expectedclosedate, contacts, products, formsdata`. **Regra crítica:** `contactId` só pode ser enviado quando for um número real. A versão 1.1.0 da demo agora testa `chat.contactId`, `chat.contact.id` e campos equivalentes antes de incluir esse campo no payload. Se o contato não tiver ID numérico, a oportunidade é criada sem vínculo rígido de contato, mas com telefone e descrição preenchidos.
- `omni.crm.changeStage(id, stageId)` Escrita Move a oportunidade para outra etapa do funil.
- `omni.crm.win(id)` / `omni.crm.lose(id)` Escrita Fecha a oportunidade marcando-a como Ganha ou Perdida.

### 3.7. Interface com o Usuário (`omni.ui`)

Permite emitir alertas, toasts e controlar modais do Host.

- `omni.ui.toast(opts)` UI Exibe uma pequena notificação flutuante de sucesso/erro no canto da tela do atendente. **Argumentos:** `opts: { msg: string }`
- `omni.ui.confirm(opts)` UI Abre um diálogo nativo de pergunta com botões configuráveis (ex: "Faturar" e "Cancelar"). **Retorno:** `Promise<boolean>` (true se o usuário clicar no botão OK).
- `omni.ui.alert(opts)` UI Abre uma caixa de diálogo nativa com mensagem de aviso e botão de fechar.
- `omni.ui.loading(boolean)` UI Ativa ou desativa o indicador global de carregamento do AtenderBem, bloqueando a tela contra cliques duplicados enquanto processa a chamada no ERP.

### 3.8. Recursos Adicionais de Integração

- `omni.http.request(opts)` Escrita Realiza uma requisição HTTP externa através do proxy do Host, eliminando erros de CORS no navegador. **Limitações e Segurança:**
  - Bloqueia IPs privados (10.x, 172.x, 192.168.x) e loopback (127.x) para segurança interna.
  - Tamanho máximo da resposta: 5 MB.
  - Limite de taxa (Rate Limit): 30 requisições por minuto por instalação de extensão e usuário.
- `omni.storage.get(key)` / `omni.storage.set(key, val)` Local Salva dados persistentes (Key-Value) no navegador de forma totalmente isolada (namespaceada automaticamente por extensão e usuário).
- `omni.channel.publish(topic, data)` / `omni.channel.subscribe(topic)` Local Barramento de publicação e subscrição de tópicos em tempo real para sincronização instantânea.

---

## 4. Catálogo de Eventos em Tempo Real

O Host dispara eventos para os iframes e Workers sempre que há uma mudança de estado no sistema. Para se registrar, o aplicativo usa `omni.on("nomeDoEvento", (dados) => {... })`. O catálogo completo de eventos homologados é composto por:

| Área | Eventos Disponíveis | Dados Enviados no Callback |
|---|---|---|
| Sessão & UI | `localeChanged`, `themeChanged` | O novo locale ativo (ex: "pt-BR") ou o tema de cores atualizado. |
| Painel de Atendimento | `chatPanelOpened`, `chatPanelClosed`, `chatListChanged` | Sinalizações de abertura/fechamento do painel do agente e atualizações de novas mensagens na fila. |
| Conversas | `messageSent` | Objeto contendo ID do chat, remetente, mensagem e carimbo de data/hora. |
| CRM Oportunidades | `opportunityOpened`, `opportunityCreated`, `opportunityUpdated`, `opportunityStageChanged`, `opportunityWon`, `opportunityLost` | Informações completas do lead alterado, incluindo ID, valor, etapa de destino e canal vinculado. |
| Tickets (Help Desk) | `ticketOpened`, `ticketCreated`, `ticketUpdated`, `ticketStatusChanged` | Metadados do ticket, equipe designada, prioridade, SLA e estágio. |
| Tarefas de Equipe | `taskCreated`, `taskUpdated`, `taskDone` | Status da tarefa do agente, prazo de entrega e responsável. |
| Base de Contatos | `contactOpened`, `contactCreated`, `contactUpdated` | ID do contato alterado, nome, telefone e campos extras de faturamento vinculados. |

---

## 5. Ambiente de Desenvolvimento e Testes: O "Ensaio"

Desenvolver extensões diretamente no ambiente de produção de uma central de atendimento é perigoso. Para mitigar esse risco, o AtenderBem traz um módulo inovador no path **`/base/extensions-editor`** chamado **Ensaio (Trial Run)**:

1. **Rascunho de Desenvolvimento:** O programador cria seu manifest e arquivos de tela localmente ou em uma CDN de desenvolvimento.
2. **Emissão do Link de Ensaio:** No editor, ele fornece a URL de teste e gera um link temporário exclusivo de Ensaio, válido por algumas horas.
3. **Teste em Sessão Real:** Quem abrir este link especial passa a carregar o rascunho da extensão no lugar da versão homologada de produção.
4. **Ambiente Real:** Ao contrário de um ambiente simulado estático, o Ensaio roda sob sessões reais do agente, visualizando atendimentos reais, CRM real e permissões reais, garantindo fidelidade de 100% nos testes.
5. **Indicador de Segurança:** Durante toda a execução do Ensaio, uma faixa de alerta amarela proeminente é renderizada no topo do painel do agente com a mensagem de que um teste real de extensão está em curso naquela aba. Ela some instantaneamente ao expirar ou revogar o token de preview.

---

## 6. Estudo de Caso Prático: Assistente de Vendas & ERP (exemplo)

Para guiar a implementação na prática, criamos e disponibilizamos uma extensão real e funcional hospedada e homologada diretamente no CDN do GitHub Pages para uma instância de demonstração.

### 6.1. Dados da Extensão de Exemplo

- **Nome:** Assistente de Vendas & ERP (exemplo)
- **Manifesto (URL pública):** `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/ext/exemplo-vendas/manifest.json`
- **Código-fonte (HTML/JS):** `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/ext/exemplo-vendas/index.html`
- **Observação de cache:** a URL acima é a de distribuição; `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/ext/exemplo-vendas/manifest.json`

### 6.2. Estrutura do Manifesto de Instalação (manifest.json)

```
{
  "manifestVersion": 1,
  "id": "exemplo.vendas",
  "version": "1.1.0",
  "name": "Assistente de Vendas & ERP (exemplo)",
  "description": "Extensão homologada para automação de vendas, gerenciamento de carrinhos e sincronização de pedidos com o ERP corporativo.",
  "contact": "suporte@exemplo.com",
  "contributions": [
    {
      "id": "sales_panel",
      "type": "chatPanel",
      "title": {
        "pt-BR": "Assistente de Vendas ERP",
        "en": "Sales ERP Assistant"
      },
      "icon": "fal/shopping-cart",
      "url": "index.html"
    }
  ]
}
```

### 6.3. Passo a Passo para Instalação Prática no AtenderBem

1. Acesse o painel com perfil de administrador.
2. Navegue até o menu de **Configurações › Extensões** (ou digite diretamente a URL: `https://sua-instancia.atenderbem.com/base/config/extensioninstalls` ).
3. Clique no botão **Add** (Adicionar).
4. No formulário de inclusão, preencha a URL pública do manifesto de exemplo: `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/ext/exemplo-vendas/manifest.json`
5. Clique em Salvar. O sistema irá consultar a URL, validar as permissões de barramento, carregar o ícone de carrinho e exibir a extensão na grade como **Habilitada**.
6. Abra a tela de atendimentos do agente em `/base/agentchat`. Selecione qualquer chat ativo.
7. No painel lateral direito, selecione a nova aba **Assistente de Vendas ERP**. A interface desenhada pelo nosso arquivo HTML/JS será renderizada perfeitamente, isolada de forma segura e se conectando instantaneamente ao atendimento em curso.

### 6.4. Revisão de Qualidade da Demo v1.1.0

A primeira versão da demo serviu para validar instalação, mas revelou detalhes críticos do SDK em ambiente real. A versão **1.1.0** corrigiu esses pontos para uso em treinamento:

- **Altura do painel:** foi adicionado `omni.ui.resize()` com `ResizeObserver`, chamadas atrasadas e polling leve. Isso reduz o espaço em branco porque o iframe informa ao Host a altura real do conteúdo após cada renderização, clique, log e mudança de lista.
- **Carrinho:** a demo agora mantém um **orçamento local persistente** dentro do painel. O usuário pode adicionar, incrementar, decrementar e remover produtos sem que um produto apague o outro. Quando o atendimento possui carrinho sincronizado, a extensão também tenta espelhar as ações no carrinho nativo.
- **Assinatura correta do SDK:** `omni.cart.mutate` espera `mutate(ops, opts)`, não `mutate({ ops })`. A demo passou a preferir `cart.add`, `cart.setQuantity` e `cart.remove`.
- **Formulário dinâmico:** `omni.forms.openDynamic` espera o formulário diretamente, com `fields` na raiz. A versão anterior enviava `{ formulario: {...} }`, por isso o Host retornava “O formulário precisa de fields”.
- **CRM/contactId:** a demo só envia `contactId` se o contato possuir ID numérico real. Quando o atendimento vem apenas com dados parciais, a oportunidade é criada com telefone e descrição, sem quebrar o fluxo.
- **Funil demo:** a extensão carrega os funis disponíveis por `omni.crm.listPipelines()`, prioriza nomes contendo “demo”, “extensão” ou “trein”, e usa o primeiro funil acessível como fallback. Se não houver nenhum funil com nome de treinamento, o administrador deve criar um funil real no CRM com esse nome para padronizar a capacitação.

### 6.5. Resultado Validado em Produção (Teste Real)

A demo v1.1.0 foi testada em um atendimento real, com chat aberto, e os comportamentos abaixo foram confirmados nesse ambiente:

- Handshake do SDK `omni` concluído com sucesso e identificação da instância.
- Leitura do chat ativo selecionado (ID real) e exibição no painel “Cliente ativo”.
- Orçamento local com múltiplos produtos sem perda de estado, com incremento/decremento e remoção.
- Formulário dinâmico fiscal aberto com `fields` na raiz, sem o erro de “fields vazio”.
- Seletor de funil CRM carregando os funis acessíveis da instância.
- Criação de oportunidade demo sem quebra por `contactId` inválido (só envia quando numérico).
- Painel ocupando a área reservada de forma adequada, com redimensionamento automático do iframe.

Estado operacional da demo para treinamento: **APROVADA PARA USO**. A extensão é a base oficial de capacitação da equipe no módulo de Extensões.

---

## 7. FAQ — Perguntas Frequentes (Módulo de Extensões)

### Q1. Qual é a tecnologia por trás do isolamento das extensões?

As extensões de tela rodam dentro de um elemento `<iframe>` seguro com políticas de `sandbox` estritas e Content Security Policy (CSP) injetadas de forma dinâmica. Os scripts de background opcionais são executados em `Web Workers` isolados da thread principal do DOM do AtenderBem, impedindo que falhas de script travem o fluxo do atendente.

### Q2. Como as extensões superam os problemas de segurança de requisições externas (CORS)?

Requisitar dados de um ERP externo diretamente pelo JavaScript do navegador costuma ser bloqueado por políticas de segurança de CORS. O AtenderBem resolve isso oferecendo o método `omni.http.request`, que atua como um proxy reverso seguro. O navegador fala com o servidor do AtenderBem, e o servidor faz a requisição final para a API do ERP, permitindo uma comunicação limpa livre de CORS.

### Q3. O que é o "disjuntor" (Circuit Breaker) e como rearmá-lo se a extensão cair?

O AtenderBem implementa uma proteção de sistema contra loops de código ineficientes. Se uma extensão instalada exceder 30 requisições por minuto por usuário, ou devolver uma quantidade massiva de erros de rede consecutivos, o barramento de comunicação é cortado preventivamente ("Desligado pelo disjuntor"). Para reativá-lo após correções no código, o administrador deve acessar `/base/config/extensioninstalls` e clicar em **Reset Breaker (Rearmar Canal)**.

### Q4. Onde os dados gravados por `omni.storage` ficam armazenados fisicamente?

Os dados persistidos via `omni.storage.set()` são salvos localmente na base do navegador do agente de suporte. Os registros são totalmente isolados e criptografados sob uma chave contendo o prefixo da extensão, impedindo de forma absoluta que uma extensão de terceiros acesse dados armazenados por outra.

### Q5. Qual é a diferença entre um teste de "Ensaio" e a ativação direta de produção?

A ativação de produção (Add) habilita o módulo de forma definitiva para todos os agentes selecionados no filtro de visibilidade da empresa. O "Ensaio" (Trial Run) gera uma credencial de bypass temporária. Apenas as pessoas que clicarem no link de Ensaio verão a versão experimental da extensão, permitindo homologação em tempo real sem expor o restante da equipe.

### Q6. Como funcionam as permissões de público-alvo (Audience) em uma extensão?

Durante a instalação ou edição da extensão no AtenderBem, o administrador pode amarrar a visibilidade da extensão a grupos visuais ou perfis de usuários específicos. Por exemplo, o "Assistente de Faturamento ERP" pode ser exposto exclusivamente para agentes do setor "Financeiro", enquanto o "Assistente de Logística" fica visível apenas para a equipe de "Expedição".

### Q7. Uma extensão pode atuar de forma invisível/plano de fundo?

Sim. O manifesto aceita a contribuição do tipo `backgroundWorker`. Esse recurso não exibe nenhum iframe na tela do atendente; em vez disso, executa um worker silencioso que fica monitorando barramentos de eventos (como `messageSent` ou `ticketStatusChanged`) para registrar logs em bancos externos ou acionar webhooks em tempo real de forma invisível.

### Q8. O AtenderBem aceita arquivos locais ou a extensão precisa ser hospedada externamente?

O manifesto deve residir em uma URL acessível pela plataforma, mas os arquivos de interface (como HTML, CSS e JavaScript) podem ser servidos a partir de qualquer servidor web seguro do cliente ou CDN (como o GitHub Pages, servidores VPS locais, ou CDN Cloudflare). Toda a renderização final ocorre de forma segura no lado do cliente.

### Q9. O que são os "warnings" de dependência (missingrequireslabels) exibidos no AtenderBem?

Se a extensão necessitar de recursos exclusivos do sistema para rodar (por exemplo, acesso ao módulo de CRM ou ao catálogo integrado de produtos do WhatsApp) e esses recursos estiverem desativados na licença corrente da empresa no AtenderBem, a plataforma listará avisos preventivos na grade de configurações para sinalizar o bloqueio dessas APIs.

### Q10. Como o tema escuro do AtenderBem é repassado para a extensão?

Ao mudar de modo (claro/escuro) no menu do AtenderBem, o Host dispara imediatamente o evento de sistema `themeChanged` para todos os iframes ativos de extensões. O SDK capta e repassa esses dados para o callback registrado no JavaScript da extensão, permitindo ao desenvolvedor alterar as variáveis de estilos CSS na hora.

### Q11. É seguro trafegar chaves e segredos de API nas URLs das extensões?

Não. Nenhuma chave secreta ou token de banco de dados do ERP deve ser gravado diretamente no código JavaScript do iframe. Em vez disso, o desenvolvedor declara as credenciais necessárias no manifesto e o administrador preenche essas variáveis na tela de configurações da extensão (Config). Essas variáveis de configuração do AtenderBem são trafegadas de forma segura por canais criptografados no handshake (`omni.ready`).

### Q12. Qual é a versão mínima exigida do Host para usar Extensões?

A funcionalidade requer o AtenderBem Host na versão `1.40.0` ou superior. Caso a extensão declare a tag `minHostVersion` no arquivo de manifesto e a versão da central de atendimento seja anterior, a plataforma registrará um alerta de incompatibilidade e poderá impedir a execução dos barramentos.

### Q13. Como fechar ou redimensionar um painel de extensão de forma programática?

Para fechar um modal ou um painel aberto pela extensão, chame o método `omni.ui.close()`. Para ajustar a altura do iframe de forma responsiva baseado em transições visuais internas do seu HTML, use o método `omni.ui.resize(alturaEmPixels)`.

### Q14. O que acontece com a extensão se a internet do agente de atendimento cair?

O AtenderBem detecta a perda de conectividade e entra em modo offline. O iframe da extensão permanece na tela, mas chamadas de API como `omni.http.request` ou mutações do carrinho falharão de forma imediata. O barramento de eventos é re-estabelecido automaticamente assim que a conexão de rede do agente for restaurada.

### Q15. Onde encontrar suporte e atualizações técnicas do SDK de extensões?

Dúvidas adicionais e homologações de segurança de novos plugins de canais podem ser esclarecidas diretamente com a equipe corporativa de engenharia de software e canais no e-mail `suporte@atenderbem.com.br`.

---

# Extensões: Criar, Publicar e Instalar

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/extensoes-criar-publicar-instalar.html*

**Resumo.** O ciclo de vida completo das extensões em uma plataforma **whitelabel**: quem desenvolve, quem instala, como publicar, como distribuir para várias instâncias e como desfazer. Explicação com telas reais e o fluxo passo a passo.

> **Resumo em uma frase:** "*criar a extensão*" e "*instalar a extensão*" são dois papéis, em duas telas, com duas permissões — e o aplicativo criado é **global** (mora num servidor central), enquanto cada instalação é **local** (uma por empresa/instância).

## 1. Por que isso confunde tanto

A funcionalidade de Extensões separa deliberadamente três coisas que, no dia a dia, parecem uma só:

#### 1. AUTORAR

Escrever a extensão (manifest + telas). Tela: **Editor de Extensões**. Quem: o *desenvolvedor* (perfil Administrador).

→

#### 2. INSTALAR

Entregar a extensão nesta empresa. Tela: **Extensões Instaladas**. Quem: *somente superusuário*.

→

#### 3. DISTRIBUIR

Entregar em várias empresas de uma vez. Local: **painel do parceiro**. Quem: *parceiro*.

Quem só tem o perfil **Administrador** vê apenas a etapa 1. A etapa 2 (o botão "instalar") pertence ao **superusuário** — e isso é garantido no servidor, não apenas escondido na tela: a chamada direta à API de instalação devolve *403 Proibido*, inclusive para leitura.

## 2. O que é global e o que é local

Pense numa **loja de aplicativos**: o aplicativo existe uma vez só na loja (global); instalado no seu aparelho e no meu, são duas instalações diferentes (locais).

| Peça | Onde vive | É… |
|---|---|---|
| O aplicativo (manifest + arquivos) | Servidor central do produto (CDN) | Global — um identificador único no sistema inteiro |
| O identificador ( `fornecedor.extensao` ) | No manifest, congelado na 1ª publicação | Global e imutável |
| A instalação (quem recebe, com qual configuração) | Dentro de cada empresa/instância | Local — uma por instância, independente |

A mesma extensão instalada em duas instâncias são **duas instalações separadas**, com configuração, público e dados separados.

## 3. Quem pode fazer o quê

| Ação | Onde | Quem |
|---|---|---|
| Criar, editar e publicar a extensão | Editor de Extensões (Configurações › Extensões) | Administrador — ou Supervisor com a permissão de editar extensões |
| Instalar, configurar, habilitar, desabilitar e remover | Extensões Instaladas | Somente superusuário (perfis internos 98 e 99) |
| Operar várias instâncias de uma vez (em lote) | Painel do parceiro | Quem tem acesso de parceiro |

> **Atenção:** um Administrador comum **não vê** a tela de extensões instaladas, não instala, não remove e não enxerga nem edita as chaves locais. Se ele tentar abrir a URL diretamente, é redirecionado. Isso é proposital: quem escreve o código não é necessariamente quem decide o que roda na empresa.

## 4. Onde fica o editor (a tela de quem cria)

No menu **Configurações**, o item **Extensões** fica no fim da lista.

*Figura: Figura 1 — Menu **Configurações**: o item **Extensões** (Editor) aparece no fim, ao lado de Geral e Log de Auditoria.*

O editor lista as extensões autoradas **nesta** instância. Cada linha mostra o nome, o identificador, a versão que está no canal de *dev* e a cota de versões publicadas.

*Figura: Figura 2 — **Editor de Extensões**: botão *Nova extensão*, e uma extensão de exemplo com o identificador e a versão publicada.*

> **Importante:** o editor é uma tela de *desenvolvimento*. Ele precisa estar habilitado na instância para que Administradores o utilizem.

## 5. Criar a extensão (o que é preciso)

Uma extensão é apenas isto:

- **1 arquivo de identidade** — o `manifest.json`;
- **1 ou mais arquivos de tela** — normalmente um `index.html` (com HTML/CSS/JS).

Manifesto mínimo, comentado:

```
{
  "manifestVersion": 1,
  "id": "fornecedor.extensao",        // identificador GLOBAL: minúsculas, números e hífen;
                                       // exatamente um ponto. Congela na 1ª publicação.
  "version": "1.0.0",                  // Semver estrito X.Y.Z; na publicação tem de ser
                                       // MAIOR que a última publicada.
  "name": "Minha Extensão",
  "description": "O que ela faz.",
  "author": { "name": "Nome do autor" },   // ATENÇÃO: author é OBJETO, não texto solto.
  "contributions": [                       // ONDE a extensão aparece:
    { "id": "painel",
      "type": "chatPanel",                 // abinha no painel lateral do atendimento
      "title": { "pt-BR": "Meu Painel" },
      "url": "index.html" },               // o arquivo TEM de existir na versão
    { "id": "menu",
      "type": "topMenu",                   // item na barra superior
      "title": { "pt-BR": "Minha Extensão" },
      "presentation": { "mode": "dialog", "size": "lg" },
      "url": "index.html" }
  ]
}
```

> **Kit pronto:** existe um kit para você começar copiando, no repositório, em `ext/kit-extensao-exemplo/` (manifesto + tela + guia passo a passo). Serve de ponto de partida e pode ser instalado direto pela URL pública do manifesto.

Os tipos mais usados de ponto de encaixe:

| Tipo | Onde aparece |
|---|---|
| `chatPanel` | Aba no painel lateral do atendimento |
| `topMenu` | Ícone/item na barra superior (visível para todos os perfis) |
| `mainNav` | Item na navegação principal |
| `chatMenu`, `msgMenu` | Menus dentro do atendimento / da mensagem |
| `cartAction`, `cartFooterAction` | Botões no painel de carrinho do atendimento |
| `callAction` | Ação em uma chamada de telefonia |

> **Regra de ouro:** todo arquivo citado no manifest (`url`, `icon` e `worker`) tem de existir de fato na versão. Se citar e não existir, a publicação é recusada. E o `icon` é um **arquivo da extensão** (ex.: `assets/icone.svg`), **não** o nome de um ícone do sistema.

## 6. O fluxo completo (do zero ao uso)

1. **Criar** a extensão — nasce um rascunho (o único estado editável).
2. **Escrever** o manifest e os arquivos da tela.
3. **Conferir** — o sistema aponta cada erro antes de publicar.
4. **Publicar** — a versão vira *imutável* e é enviada ao servidor central (CDN). Publicar **não** coloca em uso.
5. **Apontar o canal** — *dev* (teste) ou *prod* (produção). **Só isto liga a versão.**
6. **Obter a URL pública do manifest** — é o endereço que se entrega para quem vai instalar.
7. **Instalar** na instância — informando a URL, a configuração e *para quem* entregar.
8. **Conferir** na tela do usuário-alvo.

> **Sobre os "ponteiros" (dev/prod):** publicar cria a versão; apontar decide quem a usa. É por isso que atualizar uma extensão **não exige reinstalar nada**: o fornecedor publica a nova versão e move o ponteiro de produção. O *rollback* é mover o ponteiro de volta — nada é apagado.

## 7. Instalar na instância (a tela de quem entrega)

A instalação exige três decisões:

| Decisão | O que é |
|---|---|
| Qual manifest | A URL de `prod` (para valer) ou `dev` (para testar) |
| Com qual configuração | Campos que a própria extensão pede (ex.: uma chave de API). Campos marcados como secret são cifrados e nunca retornam em leitura. |
| Para quem | O filtro de público: por tipo de usuário, por pessoa, por fila ou por grupo |

> **Duas armadilhas do filtro:** (1) um filtro de inclusão **vazio significa NINGUÉM** — não significa "todos"; (2) se você não informar filtro algum, o sistema aplica o padrão (todos os tipos de usuário). Por segurança, o recomendado é instalar primeiro com um público **restrito** (só você ou uma fila de teste), conferir, e só então abrir para a equipe.

A entrega é **imediata**: quem cai no filtro passa a ver a extensão sem precisar recarregar a página.

## 8. Como a extensão aparece para o usuário

Um item de barra superior aparece como um ícone novo, ao lado dos ícones nativos do sistema.

*Figura: Figura 3 — O item de extensão (`topMenu`) aparece como um ícone próprio na barra superior.*

Ao clicar, a tela da extensão abre num diálogo — isolada num quadro próprio (por segurança) e já conectada à sessão do atendente.

*Figura: Figura 4 — A extensão em execução: ela lê a sessão do usuário (quem está logado, versão do sistema) e reage ao atendimento selecionado.*

## 9. Distribuir para outras instâncias

Como a plataforma é **whitelabel**, cada cliente possui a sua própria instância (com identidade visual e endereço próprios). A extensão, porém, é um artefato **global**:

- o aplicativo é publicado uma única vez, num endereço público, com um identificador único no sistema;
- qualquer outra instância instala o **mesmo** aplicativo, colando essa URL na sua tela de extensões instaladas;
- cada instalação permanece independente: configuração, público, chave e dados próprios;
- para levar a extensão a muitas instâncias de uma vez, usa-se o **painel do parceiro** (gestão remota, individual ou em lote).

> **Atualização sem reinstalar:** quando o autor publica uma versão nova e move o ponteiro de produção, *todas* as instalações que consomem aquela URL passam a receber a versão nova automaticamente. O canal de produção costuma levar alguns minutos para propagar (cache de borda); o canal de *dev* é imediato.

## 10. Desfazer: desabilitar, remover, apagar

| Ação | O que acontece | Reversível? |
|---|---|---|
| Desabilitar a instalação | A extensão sai do ar na hora, mas configuração, filtros e chave são preservados | Sim — reabilitar |
| Remover a instalação | Apaga configuração local, segredos e chave; os usuários deixam de receber | Não |
| Apagar a extensão | Remove o aplicativo inteiro (todas as versões) do servidor central | Não — e afeta outras instâncias que a tenham instalado |

> **Atenção:** remover a instalação é diferente de apagar a extensão. Apagar a extensão **não** remove automaticamente as instalações que existiam — é preciso removê-las também, senão elas ficam apontando para algo que não existe mais. E apagar a extensão tem alcance externo: instâncias de outros clientes que a usavam passam a exibir "extensão indisponível".

## 11. Armadilhas e boas práticas

- **`author` é objeto** ( `{"name": "..."}` ), não texto solto.
- **`icon` é arquivo** da extensão, não nome de ícone do sistema.
- **A 1ª publicação congela o identificador.** Escolha bem o `id`: depois só dá para mudar apagando e recriando.
- **Filtro vazio = ninguém.** Nunca deixe o filtro de inclusão vazio esperando "todos".
- **Teste no canal *dev*** antes de mover o ponteiro de produção.
- **Instale primeiro para um público restrito**; é HTML de terceiro rodando na sessão dos seus atendentes.
- **Segredos vão na configuração** da instalação, nunca escritos no código da tela.
- **Versão publicada é imutável.** Para corrigir algo publicado, crie uma versão nova a partir dela (clonar) — não tente editar.

## 12. Perguntas frequentes

### O Administrador consegue criar a extensão?

Sim — criar, editar e publicar é papel do Administrador (no Editor de Extensões). O que ele não faz é *instalar* na instância.

### E se a empresa não tiver um superusuário acessível? Só resta instalar via integração (API/MCP)?

Na prática, sim: a instalação é do superusuário. Não havendo um login de superusuário na instância, a instalação é feita pela integração de configuração (MCP/API), que opera exatamente com esse perfil, ou pelo painel do parceiro.

### A extensão que eu criei fica só na minha instância?

O aplicativo é global (fica num servidor central); as instalações é que são locais. Outra instância instala o mesmo aplicativo informando a URL do manifest.

### Para atualizar a extensão, preciso reinstalar em cada empresa?

Não. Basta publicar a versão nova e mover o ponteiro de produção. Todas as instalações que usam aquela URL recebem a atualização automaticamente.

### Instalei, mas a extensão não aparece para mim. Por quê?

Quase sempre é o público-alvo. Verifique se o seu usuário casa com o filtro (tipo de usuário, pessoa, fila ou grupo). Lembre-se: filtro de inclusão vazio não entrega para ninguém. E alguns pontos de encaixe só existem em certas telas (por exemplo, a aba de painel de atendimento só aparece para quem atende chats).

---

# Extensões: Bastidores do Projeto

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/extensoes-bastidores.html*

**Resumo.** Como este material foi produzido: as fontes de verdade, o método de investigação, o teste do ciclo de vida, as armadilhas encontradas e as regras de ouro. Serve como roteiro reaproveitável para entender e documentar qualquer módulo da plataforma.

> **Por que existir esta página:** o módulo de Extensões junta, sob um único nome, três papéis diferentes (criar, instalar, distribuir). A confusão é natural. Este capítulo mostra *como* desmontamos essa confusão — método, provas e tropeços —, para que o mesmo caminho sirva a outros assuntos.

## 1. O ponto de partida

A dúvida que originou tudo: um usuário **Administrador** enxerga a tela de *Extensões*, um **superusuário** enxerga a tela de *Extensões instaladas*, e sem um acesso de superusuário na própria instância ficava a pergunta: *como o Administrador cria as extensões?*

A resposta não estava em nenhum lugar só. Foi preciso cruzar várias fontes — e provar fazendo.

## 2. As fontes de verdade (a ordem importa)

1. **A instância ao vivo.** A única fonte que não mente. Consultamos a API de configuração da própria plataforma e descobrimos *quem* o chamador é (um perfil interno de superusuário) — o que explica por que a integração consegue fazer o que o Administrador não consegue.
2. **A lista de ferramentas da plataforma.** Ao separá-las por assunto, ficou evidente que existem **duas famílias**: uma de *autoria* (editor) e outra de *instalação*. Só esse fato já provava que criar e instalar são coisas distintas.
3. **A interface gráfica real.** Entrar como Administrador e olhar os menus mostrou que o item *Extensões* abre o **editor**; tentar abrir a tela de instalações resulta em **redirecionamento** — não é "escondido", é proibido.
4. **A documentação que o produto carrega dentro de si.** A aplicação web baixa no navegador o próprio manual do desenvolvedor. Ali está a frase decisiva: a administração de extensões é **exclusiva de superusuário**, e um Administrador comum recebe **403** inclusive para leitura.
5. **Os dados reais.** O que já existia na instância (extensões no editor, instalações, ponteiros) confirmou o modelo: um mesmo aplicativo, várias instalações independentes.

> **Método:** nunca decidir por uma fonte só. Quando a documentação, a interface e os dados concordam, o entendimento está firme; quando divergem, é ali que mora a pegadinha.

## 3. O modelo mental que resolve a confusão

Pense numa **loja de aplicativos**: o aplicativo existe uma vez só na loja (**global**); cada aparelho que instala tem a sua cópia, com os seus dados (**local**).

| Papel | Tela | Quem |
|---|---|---|
| Autorar (criar/publicar) | Editor de Extensões | Administrador |
| Instalar (configurar/ligar/remover) | Extensões Instaladas | Somente superusuário |
| Distribuir em várias empresas | Painel do parceiro | Parceiro |

O que é **global**: o aplicativo e o seu identificador único. O que é **local**: a instalação (público, configuração, chave e dados). A mesma extensão instalada em duas empresas são duas instalações separadas.

## 4. O teste do ciclo de vida (do zero ao uso)

Para não ficar na teoria, executamos a vida inteira de uma extensão de exemplo, com provas em cada etapa:

1. **Completar o rascunho** — gravar o arquivo de tela e o manifesto.
2. **Publicar** a versão — o artefato vai para o CDN e fica imutável.
3. **Apontar o canal de teste** (dev) e instalar para um público restrito.
4. **Conferir na tela** — aqui surgiu a primeira lição: um painel de atendimento só aparece para quem atende chats.
5. **Acrescentar um item de barra superior** (visível para todos) — nova versão, novo ponteiro, e o item apareceu.
6. **Apontar produção** — o endereço público passou a servir a versão nova.
7. **Desmontar** — remover a instalação e apagar a extensão (com a lição de que apagar a extensão não remove as instalações).

*Figura: Figura 1 — Criando a extensão no editor: Nome, Identificador (opcional, com o aviso de que fica *imutável* após a primeira publicação) e Descrição.*

*Figura: Figura 2 — As versões de uma extensão: o **rascunho** (único estado editável), as versões **publicadas** (imutáveis) e o **marcador do canal** (aqui, *DEV*) indicando onde o ponteiro aponta.*

## 5. Armadilhas do produto

**Filtro vazio = ninguém.** Uma lista de inclusão vazia não significa "todos". Sintoma: instala e não aparece para ninguém, sem erro.

**Filtro restrito demais.** Instalar "só para um usuário" é ótimo para testar — mas quem não casa com o filtro simplesmente não vê a extensão (foi o que aconteceu com um usuário do tipo Agente).

**Aparece só em certas telas.** Um painel de atendimento não existe para quem não atende chats. Para demonstração, use um item de barra superior.

**O identificador global congela na 1ª publicação.** Escolha bem o `id` (`fornecedor.extensao`): mudar depois = apagar e recriar.

**`author` é objeto, não texto.** `{ "name": "..." }`. Texto solto é recusado.

**`icon` é arquivo, não nome de ícone do sistema.** Ou aponte para um arquivo da extensão, ou omita (gera aviso, não erro).

**Todo `url` citado tem de existir.** Arquivo ausente = publicação recusada.

**Publicar não coloca no ar.** Publicar congela a versão; *apontar o ponteiro* (dev/prod) é que coloca em uso.

**Versão publicada é imutável.** Para corrigir, clone para uma versão nova (o número sobe sozinho).

**Remover instalação exige confirmação explícita.** Sem ela, a operação só devolve um aviso.

**Apagar a extensão não remove as instalações.** Elas podem ficar órfãs — remova-as também. E apagar tem **alcance externo**: afeta outras empresas que a instalaram.

**Segredos só são protegidos se declarados.** Envie apenas as chaves que o manifesto declara; campos do tipo *secret* voltam sempre mascarados.

## 6. Armadilhas da infraestrutura

**Produção tem cache (~15 min).** O correto é testar no canal de *dev* (imediato) e só depois mover produção.

**Exclusão da CDN não é instantânea sem "purge".** Após apagar a extensão, os arquivos somem na hora, mas o manifesto pode continuar respondendo por alguns minutos, por cache de borda.

**Falso positivo de CORS.** Um verificador pode acusar "sem permissão de acesso" quando a requisição não manda a origem. Confirme com uma chamada que envie a origem antes de acreditar no erro.

## 7. Armadilhas do projeto do manual

**O cabeçalho e o índice são gerados por script.** Editar à mão é perdido na próxima execução: registre a página na lista do script e rode-o.

**Adicionar uma página muda muitos arquivos.** O cabeçalho aparece em todas as páginas, então uma entrada nova regrava o site inteiro. É esperado.

**O repositório é público.** Nunca cite nome de instância de cliente — nem em texto, nem em imagem.

**Capturas precisam ser "PII-safe".** A ferramenta não fotografa a barra de endereço, mas o conteúdo pode vazar dados. Revise cada imagem antes de publicar.

## 8. Tropeços que cometemos (para você não repetir)

- **Procurar a coisa errada no teste.** Um item de extensão é um *link*, não um botão: procurar botão dá "não existe" e leva a conclusão errada. Quando o teste dá negativo, desconfie primeiro do teste.
- **Achar que "não apareceu" era falha da extensão.** Era o filtro de público.
- **Publicar sem ter salvado o manifesto.** Sempre confira se o passo anterior deu certo antes de seguir.
- **Esquecer a confirmação na remoção.** Ler a mensagem de erro resolve — ela diz exatamente o que falta.
- **Deixar o conteúdo de exemplo duplicar** numa captura. Revise a saída antes de fotografar.

## 9. Como o material foi feito

1. **Estudo do estilo** — replicar a estrutura e as classes das páginas existentes.
2. **Redação** — problema, papéis, conceitos, fluxo, armadilhas, dúvidas comuns.
3. **Capturas reais** — automação do navegador, recortes precisos, sem dado sensível.
4. **Registro no menu** — lista do script, card na página inicial, README.
5. **Geração** — executar o script que reescreve o cabeçalho, cria o índice e atualiza a busca.
6. **Verificação** — abrir localmente, conferir imagens, busca e âncoras.
7. **Publicação** — commitar e enviar (push).

> **Guia avulso:** para quem não consegue abrir este site, o mesmo conteúdo foi condensado num **arquivo HTML único e autossuficiente** (imagens embutidas), que funciona até sem internet.

## 10. Como testamos (método reaproveitável)

1. **Verificações estáticas:** todo link/imagem aponta para arquivo existente? Há dependência externa indevida? Toda página recebeu o menu? A busca indexou?
2. **Teste funcional:** subir um servidor local e abrir num navegador de verdade — card na página inicial, imagens, busca por palavra, clique no índice, item ativo no menu.
3. **Teste decisivo:** abrir o guia avulso com a *rede desligada*.
4. **Encerrar o servidor de teste** — não deixar processo pendurado.

## 11. Regras de ouro

**Separe os três papéis:** quem cria, quem instala, quem distribui. Nunca misture.

**Teste em dev; só depois mova prod.**

**Filtro nunca vazio; confira sempre para quem está entregando.**

**Instale primeiro para um público restrito** — é código de terceiro rodando na sessão do atendente.

**Publicar = congelar. Apontar = colocar no ar. Rollback = mover o ponteiro.**

**Atualizar não exige reinstalar:** publique e aponte.

**No manual:** rode o gerador, nunca cite instância, revise capturas, sempre commite e envie.

---

# Extensões: Tour Guiado (Nível 2)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/extensoes-tour-guiado.html*

**Resumo.** Um tour que roda **dentro do próprio produto**: escurece a tela, destaca o elemento real e explica cada passo — do menu de configurações até os selos de versão da extensão. É o complemento prático do guia escrito.

> **Os três níveis de documentação:** (1) o *guia escrito* (passo a passo, arquivo único, funciona offline); (2) o **tour guiado**, que executa sobre a tela real — esta página; (3) um assistente que validaria o manifesto enquanto se digita (projeto futuro).

## 1. O que é (e o que não é)

O tour é um pequeno programa que você anexa à página do produto enquanto navega. Ele:

- **aponta** para os elementos reais, um a um, na ordem certa;
- **navega** por você (abre o menu de configurações, entra no editor);
- explica **as pegadinhas** no momento em que elas aparecem na tela.

**É 100% somente-leitura.** O tour não cria, não publica, não instala e não apaga nada. No máximo abre um formulário de criação — que você pode fechar sem preencher.

## 2. Como executar

Há duas formas. A primeira é a mais simples e funciona em qualquer navegador.

### Opção A — pelo console (recomendada)

1. Abra a instância e faça login.
2. Abra o **console do navegador** (tecla `F12` → aba *Console* ).
3. Cole o conteúdo do arquivo `assets/tour-extensoes.js` e pressione *Enter*.
4. O tour começa sozinho. Navegue com **Próximo / Anterior**, pelas **setas do teclado** ou saia com **Esc**.

### Opção B — como favorito (bookmarklet)

Crie um favorito no navegador com este endereço (nomeie-o como “Tour Extensões”):

```
javascript:(function(){var s=document.createElement('script');s.src='https://raw.githack.com/ivannhabilis/manual_atenderbem/4456adb/assets/tour-extensoes.js?v='+Date.now();document.body.appendChild(s);})()
```

Depois, com o sistema aberto, basta clicar no favorito. Se o navegador remover o começo `javascript:` ao colar, crie o favorito manualmente e cole o texto no campo *URL*.

> **Se a sua instância tiver uma política de segurança (CSP) restritiva**, a opção B pode ser bloqueada: nesse caso use a opção A (o código colado no console não sofre essa restrição).

## 3. Os 10 passos do tour

**1. O ponto de partida** Destaca o menu *Configurações* na barra superior.

**2. O item Extensões** O item, no fim do menu, que abre o **Editor**.

**3. Criar uma extensão** O botão *+ Nova extensão*.

**4. O formulário e a pegadinha do identificador** *Nome*, *Identificador* e *Descrição* — e o aviso de que o identificador fica **imutável** após a primeira publicação.

**5. A lista de extensões** Cada linha e o que ela informa.

**6. Rascunho x Publicado** O selo do *rascunho* (único editável) e as versões publicadas (imutáveis).

**7. O marcador do canal** O selo *dev*: **publicar não põe no ar — apontar o canal é que põe**.

**8. Atualizar sem reinstalar** A cota de versões e o fluxo de atualização/rollback.

**9 e 10. Encerramento** O que é seu (criar/publicar) e o que é do superusuário — e por que, na prática, **alterar uma instalação exige o MCP**.

*Figura: Figura 1 — O tour destacando o botão *+ Nova extensão* (passo 3/4).*

*Figura: Figura 2 — O tour destacando a linha da extensão (passo 5).*

*Figura: Figura 3 — O tour explicando o marcador de canal (passo 7). Publicar congela; apontar coloca em uso.*

## 4. Como funciona (notas técnicas)

- **Não altera nada no servidor.** Tudo acontece no seu navegador e desaparece quando você sai (Esc ou o botão ✕).
- **Localiza os elementos pelos textos e classes reais** da tela (ex.: o rótulo *Configurações*, a linha da lista, os selos *rascunho* e *dev* ).
- **Não rastreia nada** e não envia dados para fora.
- **Se a política de segurança da instância mudar** ou algum rótulo da tela for alterado numa versão futura, um passo pode não encontrar o elemento: nesse caso o tour *avisa na hora* (“não encontrei este elemento nesta tela”) em vez de apontar errado.
- **A camada do tour não bloqueia os cliques**: você continua podendo operar a tela normalmente por baixo do destaque.

## 5. Depois do tour

Para **criar de verdade**, siga o capítulo Extensões: Criar, Publicar e Instalar ou abra o guia guiado avulso (arquivo único, funciona offline). Para copiar um ponto de partida que já funciona, use o kit em `ext/kit-extensao-exemplo/`.

> **Lembrete importante:** criar e publicar é papel do Administrador. **Instalar** (e alterar o que está instalado) é do **superusuário** — e como o parceiro/cliente não tem esse acesso na própria instância, na prática isso é feito pelo **MCP** (integração de configuração) ou pelo painel do parceiro.

---

# Webapps: páginas do fornecedor dentro do atendimento

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/webapps.html*

**Resumo.** Uma página web completa, escrita por um parceiro, que o cliente abre por um botão na conversa e que enxerga os dados daquele atendimento por uma chave temporária. Este capítulo cobre o editor, o manifest, as permissões, a publicação em CDN, o registro na instância e o SDK que roda na página.

> **Nome do módulo.** Aqui **webapp** é sempre essa página do fornecedor. O “app web” do catálogo de produtos e as extensões do painel são outros módulos, com outro editor, outro manifesto e outro SDK: um manifesto de um é recusado pelo outro.

## O que é um webapp

Um webapp é um `index.html` e os arquivos que ele carrega, publicados por um parceiro e abertos pelo **cliente final** no navegador do próprio celular. Nada roda no painel do agente: o atendente não instala nem abre nada.

O que transforma uma página comum em webapp é a **chave temporária do atendimento**. Quando um fluxo envia o link, ele sai no endereço da própria instância e leva uma chave válida só para aquele atendimento. Com ela a página lê e altera o contato, as oportunidades e o carrinho daquele cliente e dispara automações — sempre no contexto daquele atendimento, nunca em outro. Sem nenhuma permissão e sem automação, o webapp é só uma página: nenhuma chave é gerada.

| Aspecto | Extensão do painel | Webapp |
|---|---|---|
| Onde roda | Dentro do painel, no navegador do agente | Na página do cliente final, no navegador dele |
| Quem usa | Agentes e supervisores | O cliente do atendimento |
| Poder | As permissões de quem está logado | Só o que a chave do atendimento permite, e nada além do concedido |
| SDK | `omni` | `omniWebapp`, injetado na publicação |
| Editor | Configurações › Extensões | Configurações › Webapps |
| Instalação | Configurações › Extensões instaladas | Configurações › Webapps instalados |
| Quem pode | Administrador do painel ou supervisor com permissão de editar extensões | Editor ligado na instância; quem registra e habilita é o superusuário (perfis 98 e 99) |

## Quem faz o quê

| Papel | Responsabilidade |
|---|---|
| Parceiro (instância com o editor ligado) | Cria o webapp em Configurações › Webapps, grava os arquivos, declara no manifest o que a página precisa, testa na prévia e publica. |
| Administrador da instância (98 e 99) | Registra o webapp em Configurações › Webapps instalados colando a URL do manifest, decide o que conceder (o padrão é nada) e a quais automações a página pode chamar. |
| Fluxo de atendimento | O elemento Enviar webapp gera uma chave nova e manda a mensagem com o botão. |
| Cliente final | Toca no botão e usa a página. |

O editor e a administração são telas diferentes, com permissões diferentes: uma pessoa pode escrever e publicar o webapp sem conseguir registrá-lo na instância, e o contrário também vale. A liberação do editor é um controle próprio da instância, separado do restante do recurso de webapps — dá para ter o editor disponível sem nenhum webapp instalado, e um webapp instalado sem que o editor esteja liberado para o operador. Uma instalação criada pela gestão remota nasce **desabilitada** e só funciona depois que alguém a revisa e habilita na tela.

## Casos de uso

Um webapp vale a pena quando o cliente precisa **fazer** algo que o chat sozinho não resolve: escolher um horário, corrigir um dado, montar um pedido, consultar um status. Os cinco casos abaixo são os mais comuns; cada linha diz o que a página usa do SDK e o que precisa ser declarado no manifest.

| Caso | O que o cliente faz | O que a página usa | O que declarar |
|---|---|---|---|
| Autoagendamento | Escolhe data e horário de uma visita técnica ou instalação. | `contact.get` e `automations.run` (listar horários e gravar o agendamento). | `contact: read`, `runsAutomations` e os dois apelidos. |
| Confirmação de cadastro | Revisa nome, e-mail e endereço e corrige o que estiver errado. | `contact.get` e `contact.update`. | `contact: read` e `write`, só nos campos que a tela edita. |
| Carrinho assistido | Monta o pedido com os produtos do catálogo e converte em oportunidade. | `cart.get`, `cart.add`, `cart.set` e `cart.convert`. | `cart: write` e `opportunities: read`. |
| Consulta de pedido | Vê o status da oportunidade e o histórico do pedido. | `opportunities.list` e `opportunities.get`. | `opportunities: read`. |
| Enriquecimento de endereço | Informa o CEP e recebe o endereço completo para confirmar. | `contact.update` e uma automação que consulta o CEP. | `contact: write` e `runsAutomations` com o apelido da consulta. |

> **Quando não vale usar webapp.** Se a resposta é só texto ou um botão de escolha, um elemento de mensagem resolve. Se o cliente precisa apenas confirmar algo, um template aprovado já faz. O webapp entra quando há formulário, cálculo, consulta a sistema externo ou várias etapas — e sempre do lado do cliente, nunca no painel do agente.

*Figura: A lista em *Configurações › Webapps*. O estado inicial é vazio e o botão **Novo webapp** fica no topo à direita.*

## O caminho completo, em oito passos

1. **Criar.** Em *Configurações › Webapps*, clique em **Novo webapp**: nome, identificador no formato `fornecedor.webapp` (minúsculas, números e hífen, exatamente um ponto) e descrição opcional. O sistema cria o webapp e um rascunho `0.1.0` com um `index.html` de exemplo.
2. **Escrever os arquivos.** A árvore à esquerda lista a versão; o editor abre o arquivo. O texto é salvo sozinho cerca de um segundo depois de você parar de digitar ( `Ctrl+S` salva na hora). Dá para criar, renomear e excluir arquivos e pastas e enviar arquivos ou uma pasta inteira do computador.
3. **Declarar o manifest.** É onde o webapp diz o que é e o que pede: página de entrada, permissões, automações, duração do link e campos de configuração.
4. **Testar na prévia.** A prévia abre a página numa moldura isolada, em três larguras. Sem atendimento ela abre sem chave; com um atendimento seu e aberto dá para gerar um link de teste, que é somente leitura e vale 60 minutos.
5. **Verificar e publicar.** **Verificar** mostra o mesmo relatório da publicação sem enviar nada. **Publicar** confere o manifest, injeta o SDK nos HTML, envia os arquivos à CDN e congela a versão.
6. **Apontar produção.** Publicar não coloca a versão em uso: **Usar em produção** (ou **Usar em desenvolvimento**, para instâncias de teste) é que move o ponteiro.
7. **Entregar a URL do manifest.** Com a produção apontada, a lista oferece o botão de copiar a URL pública do manifest de produção.
8. **Registrar e habilitar.** O administrador cola a URL em *Webapps instalados*, revisa o que a página pede, concede o mínimo e habilita. A partir daí o elemento **Enviar webapp** consegue usá-la nos fluxos.

> **Publicar não é colocar no ar.** São quatro estados independentes: rascunho (editável), versão publicada (imutável, na CDN), versão em produção ou desenvolvimento (o ponteiro) e instalação habilitada nesta instância. Falta de qualquer um deles deixa o cliente sem a página.

*Figura: O formulário **Novo webapp**: nome livre, identificador no formato `fornecedor.webapp` e descrição opcional. O identificador é imutável depois da primeira publicação.*

*Figura: **Verificar** mostra o mesmo relatório da publicação sem enviar nada: arquivos conferidos, tamanho e os avisos do SDK.*

## Exemplo completo: agendamento de instalação

Este é o caminho inteiro com um caso real: o cliente recebe um botão no WhatsApp e escolhe quando quer receber a visita técnica. São três artefatos — o manifest, a página e o contrato das automações — e nenhum deles depende de código no painel.

1. **Crie o webapp.** Em *Configurações › Webapps*, clique em **Novo webapp** e informe o nome e o identificador `exemplo.agendamento`. O rascunho `0.1.0` nasce com um `index.html` mínimo.
2. **Declare o manifest.** Troque o conteúdo do manifest pelo bloco abaixo. As duas automações ainda não existem: o apelido é o que liga a página ao fluxo, e o administrador faz essa ligação na instalação.
3. **Escreva a página.** Troque o `index.html` pelo exemplo. O SDK é injetado na publicação — não há `<script>` do SDK para colocar.
4. **Verifique e publique.** **Verificar** precisa dizer que está pronta; **Publicar** envia os arquivos e congela a versão.
5. **Aponte produção e instale.** Use **Usar em produção**, copie a URL do manifest e registre em *Webapps instalados*, ligando cada apelido à automação correspondente.
6. **Use no fluxo.** No editor de automação, inclua o elemento **Enviar webapp** apontando para a instalação. É ele que gera a chave e manda o botão.

### O manifest

```
{
  "manifestVersion": 1,
  "kind": "webapp",
  "id": "exemplo.agendamento",
  "version": "1.0.0",
  "name": "Agendamento de instalação",
  "description": "O cliente escolhe o horário da visita e o fluxo grava a tarefa no CRM.",
  "entry": "index.html",
  "requires": ["crm"],
  "permissions": { "contact": "read" },
  "runsAutomations": true,
  "automations": [
    { "alias": "listar_horarios", "label": "Listar horários livres" },
    { "alias": "agendar_instalacao", "label": "Agendar instalação" }
  ],
  "session": { "ttlMinutes": 60 }
}
```

### A página

```
<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Agendar instalação</title>
</head>
<body>
  <main>
    <h1>Agendar instalação</h1>
    <p id="cliente">Carregando…</p>
    <div id="horarios"></div>
    <p id="resultado" hidden></p>
  </main>

  <script>
    omniWebapp.ready(async (session) => {
      const contato = await omniWebapp.contact.get();
      document.querySelector('#cliente').textContent =
        'Olá, ' + (contato.name || 'cliente') + '. Escolha um horário:';

      const lista = await omniWebapp.automations.run('listar_horarios', {});
      const horarios = (lista.result && lista.result.slots) || [];

      const box = document.querySelector('#horarios');
      for (const slot of horarios) {
        const botao = document.createElement('button');
        botao.textContent = slot.label;
        botao.onclick = async () => {
          botao.disabled = true;
          const run = await omniWebapp.automations.run(
            'agendar_instalacao', { slotId: slot.id }, { waitMs: 15000 }
          );
          const saida = document.querySelector('#resultado');
          saida.hidden = false;
          saida.textContent = run.status === 'finished' && run.result && run.result.ok
            ? 'Agendado para ' + run.result.data + '. Protocolo ' + run.result.protocolo + '.'
            : 'Não foi possível agendar. Escolha outro horário.';
        };
        box.appendChild(botao);
      }
    });
  </script>
</body>
</html>
```

### O contrato das automações

| Apelido | Recebe em `webapp_payload` | Devolve em `webapp_response` |
|---|---|---|
| `listar_horarios` | `{}` | `{ "slots": [ { "id": "2026-11-20T09:00", "label": "20/11 às 9h" } ] }` |
| `agendar_instalacao` | `{ "slotId": "2026-11-20T09:00" }` | `{ "ok": true, "data": "20/11/2026 09:00", "protocolo": "AG-1042" }` |

> **Valide o payload.** O que chega em `webapp_payload` é dado digitado pelo cliente. Confira o formato antes de gravar no contato, montar uma URL ou usar como alvo de busca. E não devolva em `webapp_response` nada que o cliente não possa ver.

## O editor: arquivos, rascunho e envio

Cada webapp tem **um rascunho** e até cinco versões publicadas. O rascunho é o único estado editável; versão publicada não aceita escrita, nem pelo editor, nem pela API. Para mexer numa versão já publicada, use **Nova versão a partir desta**: o sistema cria um rascunho com o próximo número livre e uma cópia dos arquivos.

*Figura: O editor: à esquerda a árvore de arquivos da versão (aqui um único `index.html`), à direita o código. As abas do topo levam ao **Manifest**, ao **Verificar**, à **Prévia** e à **Documentação**; **Publicar** fica à direita.*

| O que | Regra |
|---|---|
| Arquivos por versão | 300 |
| Pastas por versão | 100 |
| Tamanho de um arquivo | 4 MiB armazenados (um binário de até 3 MiB, que o sistema guarda em base64) |
| Tamanho da versão | 32 MiB no total |
| Caminho | 191 caracteres, 10 níveis de pasta, 100 caracteres por nome |
| Caracteres do nome | letras sem acento, números, ponto, hífen, sublinhado, `@` e `~` |
| Prefixo reservado | `__omni/` — é do sistema, não grave nada nele |
| Tipo de conteúdo | Sai da extensão do arquivo; não existe campo de mimetype |
| Binários | Imagem, fonte, `wasm`, áudio, vídeo e PDF vão em base64, marcados como binários |
| Versões publicadas por webapp | 5 |

O envio de uma pasta descarta `node_modules`, arquivos ocultos e pastas de sistema, e remove a pasta raiz comum (um `dist/`, por exemplo). Arquivos `.zip` não são aceitos: envie os arquivos ou a pasta.

> **Não inclua o SDK.** Na publicação o sistema acrescenta um `<script>` síncrono no início do `<head>` de cada HTML, antes de qualquer linha sua, entre os comentários `omni-webapp:begin` e `omni-webapp:end`. Um HTML que já traz esse bloco é recusado, e o que você lê no editor é sempre o seu código, sem o bloco.

## O manifest: campos, permissões e slots

O manifest é um JSON por versão e é validado em dois lugares: o formulário do editor confere enquanto você digita, e o servidor confere de novo ao salvar e ao publicar. Quem manda é o servidor — os dois usam a mesma lista de códigos, no fim desta seção.

*Figura: O manifest em formulário: **Identificação** (identificador, versão, nome, descrição, autor, página de entrada, ícone, recursos exigidos e versão mínima), **Comunicação com o atendimento** e **Duração do link**. A aba `{ } JSON` edita o mesmo conteúdo em texto.*

```
{
  "manifestVersion": 1,
  "kind": "webapp",
  "id": "acme.pedidos",
  "version": "1.0.0",
  "name": "Pedidos ACME",
  "description": "Consulta e confirma o pedido do cliente durante o atendimento.",
  "entry": "index.html",
  "requires": ["crm"],
  "permissions": { "contact": "read", "opportunities": "read", "cart": "write" },
  "runsAutomations": true,
  "automations": [{ "alias": "confirmar_pedido", "label": "Confirmar pedido" }],
  "session": { "ttlMinutes": 60 },
  "config": [{ "key": "loja", "label": "Loja", "type": "string", "default": "matriz" }]
}
```

| Campo | Regra |
|---|---|
| `manifestVersion` | Obrigatório: o número `1`. |
| `kind` | Obrigatório: exatamente `"webapp"`. |
| `id` | Obrigatório, `fornecedor.webapp` ( `^[a-z0-9-]+\.[a-z0-9-]+$` ), igual ao identificador do webapp. Fica imutável depois da primeira publicação. |
| `version` | Obrigatório, semver `X.Y.Z`. Ao publicar precisa ser maior que todas as versões já usadas, inclusive as excluídas. |
| `sdk` | Opcional, texto de 1 a 20 caracteres. O servidor grava aqui `{version, sha256}` do SDK usado ao publicar: não escreva essa forma à mão. |
| `name` | Obrigatório, até 80 caracteres. |
| `description` | Opcional, até 500 caracteres. |
| `author` | Opcional: `name` (até 120) e `url` (http ou https). É informação declarada, não verificada. |
| `icon` | Opcional: um arquivo da versão ( `assets/icone.svg` ). Nome de ícone do sistema não vale. |
| `entry` | Obrigatório: o arquivo `.html` ou `.htm` que abre o webapp, gravado na versão. |
| `minHostVersion` | Opcional, semver. Se for maior que a versão da instância, sai um aviso. |
| `requires` | Opcional: até 20 nomes de recurso, até 40 caracteres cada. Oportunidades e carrinho dependem do CRM: declare `"crm"`. |
| `permissions` | Níveis por recurso: `contact`, `opportunities` e `cart`, cada um `none`, `read` ou `write`. |
| `runsAutomations` | `true` ou `false` (padrão `false` ). |
| `automations` | Slots de automação: até 20 itens `{alias, label, description?}`. |
| `session` | `{ "ttlMinutes": 5 a 1440 }`, o teto de vida do link; sem valor, 1440. |
| `config` | Até 30 campos de configuração, públicos para o cliente final. |

Os caminhos de `entry` e `icon` são relativos à versão, sem barra no início e sem `\`. O prefixo `v/1.2.0/` que aparece nos manifests publicados é aceito e removido. O manifest inteiro não pode passar de 256 KiB.

### Permissões: o declarado é o teto

`write` inclui `read`. Recurso desconhecido é descartado com aviso; nível fora da lista é erro. Nada declarado e `runsAutomations` falso significa **página simples**: nenhuma chave é gerada e o link sai sem chave.

> **Três valores, um resultado.** O *declarado* é o que o manifest pede; o *concedido* é o que o administrador aprova na instalação (o padrão é nada); o *efetivo* é o menor dos dois, calculado a cada chamada no servidor. Uma versão nova que peça mais não ganha nada sozinha: fica como permissão pendente até alguém aprovar.

### Slots de automação

Opcional, e exige `runsAutomations: true`. Cada slot é `{alias, label, description?}`: o `alias` (minúsculas, números e `_`, começando por letra, até 32 caracteres, único) é o nome que a página usa em `omniWebapp.automations.run()`; o `label` (até 60) aparece para o administrador e para o cliente; a `description` (até 200) é opcional. Com slots declarados, o administrador só consegue mapear aqueles apelidos; sem slots (modo aberto), ele cria os apelidos na instalação.

### Configuração: público, sem segredo

Até 30 campos `{key, label, type, options?, default?, required?, help?}`. A chave começa por letra (letras, números e `_`, até 40, única), o rótulo vai até 80 caracteres, o tipo é `string`, `number`, `boolean`, `url` ou `select` (com até 50 opções), e o valor padrão precisa combinar com o tipo. **Não existe tipo `secret`**: todo valor de configuração chega ao navegador do cliente na sessão e é visível para ele.

### Chaves que o validador recusa

`contributions`, `worker`, `embedOrigins` e `cartPricing` são chaves de extensão e dão **erro** num webapp, mesmo com valor nulo. Qualquer outra chave desconhecida vira aviso e é descartada do manifest publicado.

## Códigos do manifest

Os códigos abaixo aparecem no editor, ao salvar e ao publicar. Cada erro aponta o caminho do campo dentro do JSON.

| Código | Quando acontece |
|---|---|
| `E_NOT_OBJECT` | o manifest não é um objeto JSON |
| `E_MANIFEST_VERSION` | `manifestVersion` ausente ou diferente de 1 |
| `E_WEBAPP_KIND` | `kind` ausente ou diferente de `"webapp"` |
| `E_FOREIGN_KEY` | chave de extensão presente |
| `E_REQUIRED_FIELD` | campo obrigatório ausente ( `id`, `version`, `label` / `type` de slot ou de config) |
| `E_ID_FORMAT` | `id` fora do formato `fornecedor.webapp` |
| `E_ID_IMMUTABLE` | `id` diferente do identificador do webapp |
| `E_VERSION_FORMAT` | `version` ou `minHostVersion` que não é semver |
| `E_VERSION_DUPLICATE` | já existe versão publicada com esse número |
| `E_VERSION_NOT_GREATER` | a versão não é maior que a última publicada |
| `E_SDK` | campo `sdk` inválido |
| `E_NAME_REQUIRED` | `name` ausente ou vazio |
| `E_NAME_LENGTH` | `name` com mais de 80 caracteres |
| `E_TYPE` | tipo errado ou tamanho acima do limite em um campo genérico |
| `E_PATH_FORMAT` | `icon` ou `entry` fora da regra de caminho |
| `E_RESOURCE_MISSING` | `icon` ou `entry` apontam para arquivo que não existe na versão |
| `E_ENTRY_REQUIRED` | `entry` ausente |
| `E_ENTRY_NOT_HTML` | `entry` não termina em `.html` ou `.htm` |
| `E_PERMISSIONS` | `permissions` não é um objeto |
| `E_PERMISSION_LEVEL` | nível fora de `none`, `read` ou `write` |
| `E_RUNS_AUTOMATIONS` | `runsAutomations` não é booleano |
| `E_AUTOMATIONS` | `automations` não é lista, tem mais de 20 itens ou item que não é objeto |
| `E_AUTOMATION_ALIAS` | apelido ausente, fora do formato ou repetido |
| `E_AUTOMATIONS_REQUIRE_RUNS` | há slots com `runsAutomations` diferente de `true` |
| `E_SESSION` | `session` ou `ttlMinutes` inválidos |
| `E_ENUM` | tipo de campo de config fora da lista |
| `E_CONFIG_KEY` | chave de config ausente, inválida ou repetida |
| `E_CONFIG_OPTIONS` | `options` ausente em `select`, presente fora dele ou inválida |
| `E_CONFIG_DEFAULT` | valor padrão incompatível com o tipo |
| `E_CONFIG_SECRET_UNSUPPORTED` | tipo `secret` — não existe em webapp |
| `E_INTERNAL` | exceção inesperada ao validar |

| Aviso | O que significa |
|---|---|
| `W_UNKNOWN_KEY` | chave desconhecida na raiz, em `author`, `session`, slot ou config: foi descartada |
| `W_UNKNOWN_PERMISSION` | recurso desconhecido em `permissions`: foi descartado |
| `W_MIN_HOST_VERSION` | `minHostVersion` maior que a versão da instância |
| `W_NO_COMMUNICATION` | nenhuma permissão e nenhuma automação: página simples, sem chave |
| `W_PERMISSION_NEEDS_REQUIRES` | oportunidades ou carrinho declarados sem `"crm"` em `requires` |

## Versões, publicação e ponteiros

Ao publicar, o sistema executa quatro passos: confere o manifest com as regras de publicação (a página de entrada e o ícone existem, a versão é maior), lê todos os arquivos respeitando os tetos, acrescenta o SDK a cada HTML e envia os arquivos à CDN — recursos primeiro, o HTML por último — e só então marca a versão como publicada. O rótulo (até 255 caracteres) e as notas da versão ficam registrados no histórico.

*Figura: Cada item da lista mostra os dois ponteiros (**Produção** e **Desenvolvimento**), o rascunho atual e quantas das cinco versões já foram usadas. Ponteiro vazio significa que a versão existe, mas não está em uso.*

Se a publicação falhar no meio, a versão continua rascunho e repetir é seguro: o que já subiu é reconhecido e pulado. Dois erros exigem mudar algo no manifest: `E_CDN_KEY_EXISTS`, quando aquele número de versão já tem na CDN um arquivo com conteúdo diferente, e `E_CDN_VERSION_RETIRED`, quando o número pertence a uma versão excluída.

| Ponteiro | Para que serve |
|---|---|
| Produção | A versão que os clientes recebem: é o que o administrador instala e o que os próximos envios usam. |
| Desenvolvimento | Serve a instâncias de teste; o manifest desse canal não fica em cache. |

Mover um ponteiro **é** o rollback: nada é apagado e a versão anterior volta a valer. O manifest de produção pode ficar até 15 minutos em cache de borda, e a instância que instalou o webapp só passa a usar a versão nova depois de reconsultar o manifest ou em até 5 minutos. Permissões novas nunca se ampliam sozinhas nessa troca.

A **URL do manifest** só existe quando o ponteiro daquele canal aponta uma versão publicada — ter identificador não significa ter publicado. É esse endereço, terminado em `/manifest.json`, que se entrega ao administrador.

### Verificar a publicação

O menu de uma versão em uso traz **Verificar publicação**: ele lê da CDN o que ela realmente serve e mostra o manifest, o `Cache-Control` observado, se o HTML tem o SDK e se o endereço do SDK confere. É só leitura. Os valores esperados de cache são `public, max-age=900` para o manifest de produção, `no-store` para o de desenvolvimento e `public, max-age=0, must-revalidate` para o HTML.

> **Endereço-base mudou, publique de novo.** O endereço público de onde os webapps são servidos é configurável na instância, e os endereços do SDK ficam gravados nos HTML já publicados. Se ele mudar, as versões precisam ser republicadas.

### Excluir versão e excluir webapp

- **Versão:** só se não estiver em uso como produção ou desenvolvimento — mova o ponteiro antes. A versão publicada excluída deixa uma lápide na página dela na CDN: quem ainda tem o link vê “esta página foi removida pelo fornecedor”. A instância guarda a página em memória e confere em segundo plano a cada 6 horas, então a lápide pode demorar esse tempo mais uma visita para aparecer. O número fica queimado e não volta a ser usado.
- **Webapp inteiro:** com versões publicadas, o sistema pede para digitar o identificador. Os links já enviados passam a mostrar a mesma lápide e o webapp deixa de poder ser instalado.

## Registrar e aprovar na instância

A tela é do administrador da instância (perfis 98 e 99) e só aparece quando os webapps estão ligados: *Configurações › Webapps instalados*.

1. **Buscar o manifest.** Clique em **Instalar webapp** e cole a URL do manifest de produção. Precisa ser `https` e o manifest tem de estar hospedado na própria plataforma — webapp hospedado fora dela não é instalado. O botão **Buscar manifest** confere o manifest e a página de entrada sem gravar nada; se algo falha, o motivo aparece na faixa do diálogo.
2. **Ler a tela de aprovação.** Antes de instalar você vê, nesta ordem: quem é o webapp (identificador, origem, versão, autor declarado), onde o cliente vai abrir a página e se a entrada abre, o aviso de endereço e isolamento, o que a página poderá ler e alterar em palavras, a matriz de permissões e os campos que podem ser estreitados, o mapeamento das automações, a política de chave, a configuração pública e a frase-resumo do que está sendo concedido.
3. **Conceder o mínimo.** A matriz começa em **Sem acesso**. O botão **Conceder tudo o que o webapp declara** copia o declarado; abaixo dele ficam os estreitamentos — quais campos do contato, quais funis e campos de formulário de oportunidade, quais campos do formulário do carrinho. Combinações incomuns, como escrever no contato e ler CPF/CNPJ ao mesmo tempo, recebem aviso vermelho.
4. **Mapear as automações.** Cada apelido declarado é ligado a uma automação da instância, escolhida por número, com nome e data da última modificação à vista. Qualquer pessoa com um link válido pode disparar a automação liberada, no atendimento daquele link.
5. **Definir a política de chave.** Cada link vale N minutos contados do envio, com N limitado ao que o webapp declarou (5 a 1440). Depois do encerramento do atendimento o link continua abrindo, mas só para leitura, até o prazo acabar — o que foi concedido vale também nesse período.
6. **Habilitar.** Habilitar é ato separado da instalação e exige credencial de escopo total. A instalação nasce sem nada concedido e desabilitada; desabilitar derruba na hora todos os links já enviados, e eles não voltam ao reabilitar — é preciso enviar links novos.

| Ação | Efeito |
|---|---|
| Desabilitar | Nenhum link enviado volta a funcionar e o elemento Enviar webapp passa a recusar. A configuração e a concessão ficam preservadas. É o botão de emergência quando um fornecedor é comprometido ou a página é sinalizada por filtros de reputação — que atingiriam o domínio da instância. |
| Habilitar | Exige escopo total; é recusado enquanto o manifest não estiver em cache ou faltar recurso que ele exige. Habilitar não concede nada. |
| Revogar links | Mata os links já entregues sem desabilitar. Sem atendimento indicado, revoga todos os da instalação; com um atendimento, só os daquele atendimento. Nenhuma ferramenta mostra ou gera chave: um link novo só nasce quando o elemento roda num atendimento real. |
| Reconsultar o manifest | Rebusca o manifest no fornecedor, atualiza a versão em cache e reavalia requisitos. A concessão é recortada ao que a versão nova declara; o que ela passou a pedir a mais fica pendente de aprovação. Reabilita sozinha só a instalação que ela mesma desligou por requisito não atendido. |
| Remover | Remove configuração e concessão, revoga todos os links e faz os elementos Enviar webapp que apontam para ela falharem com `WEBAPP_NOT_FOUND` — a tela mostra em quantos fluxos isso acontece. Reinstalar gera um id novo, e os fluxos precisam ser reapontados. |

> **Concessão estreitada vale na hora.** Reduzir permissões passa a valer na próxima chamada da página, e os links já enviados continuam com o efetivo menor. Uma página que perde toda comunicação tem os links revogados.

## Como o cliente recebe o link

A instalação sozinha não envia nada: o link só é gerado pelo elemento **Enviar webapp** de um fluxo. A cada execução nasce uma chave nova, vinculada àquele atendimento e ao contato dele; o link abre no domínio da instância (o cliente vê o endereço da empresa, não o da CDN) e o texto vai com botão de URL nos canais que suportam botão, ou com o link no fim da mensagem nos demais.

O elemento recebe o número da instalação e o identificador do webapp; se os dois não corresponderem, nada é enviado. Ele também não reenvia o link quando o próprio webapp disparou aquele fluxo, e limita a 10 links por hora por atendimento e webapp. Nos canais com janela de 24 horas, janela fechada significa mensagem não enviada, com o código `WINDOW_CLOSED` — este elemento não envia modelo aprovado.

Os códigos de retorno, as variáveis de resultado e as regras por canal estão na ficha do elemento: sendWebappMessage.

## O SDK omniWebapp na página

O SDK é o `window.omniWebapp`. Ele chega injetado no HTML pela publicação e é a única porta para os dados do atendimento. O link tem esta forma:

```
https://<domínio da instância>/static/webapp/<instalação>/v/<versão>/<entrada>?s=1#k=<chave>
```

O marcador `?s=1` só serve para o SDK reconhecer um link cortado pelo aplicativo que o abriu; a chave vai no fragmento `#k=`, que o navegador não envia a servidor nenhum nem ao `Referer`. O SDK a mantém apenas em memória. Uma página aberta sem chave fica no estado `keyless`: continua sendo uma página, sem nenhuma chamada de rede.

```
omniWebapp.ready(function (session) {
  const nome = session.identity ? session.identity.displayName : 'visitante';
  document.querySelector('#ola').textContent = 'Olá, ' + nome;
  if (session.chatClosed) mostrarSomenteConsulta();
});
```

`ready(cb)` chama a função quando o início termina (inclusive sem link) e `whenReady()` devolve a mesma coisa como Promise. Se o início falhar, a função não é chamada: para isso existem o evento `error` e o estado. A sessão traz o que a página pode usar sem outra chamada:

| Campo da sessão | Conteúdo |
|---|---|
| `permissions` | O efetivo, já limitado pelo que o administrador concedeu |
| `automations` | Os apelidos liberados, com o nome de cada um |
| `config` | Os valores públicos declarados no manifest |
| `identity` | `displayName` e `numberHint`, só com permissão de contato |
| `cart` | `available` e `clientConvert` |
| `chatClosed` | Verdadeiro quando o atendimento terminou e a página está em modo consulta |
| `expiresInSec`, `locale`, `uiLocale` | Prazo restante do link e idioma das telas do SDK |

Para decidir o que mostrar, use `omniWebapp.can('cart', 'write')` e `omniWebapp.hasAutomation('confirmar_pedido')`. Antes de pedir dado sensível, confira `session.identity`: o link pode ter sido repassado, e mostrar o nome do titular é a forma de o cliente perceber isso.

### Métodos por namespace

| Namespace | Métodos |
|---|---|
| raiz | `ready`, `whenReady`, `on`, `off`, `retry`, `can`, `hasAutomation`, `storageNamespace` — mais as propriedades `version`, `apiVersion`, `state`, `mode`, `locale`, `keyless`, `error` e `instanceHost` |
| `session` | `current`, `get`, `remainingSec`, `refresh`, `end`, `scrubAddress` |
| `contact` | `get`, `update` |
| `opportunities` | `list`, `get`, `update` |
| `cart` | `get`, `ops`, `add`, `set`, `remove`, `clear`, `setForm`, `convert` |
| `automations` | `list`, `run` |
| `ui` | `setEnabled` — liga ou desliga as telas desenhadas pelo próprio SDK |

Toda chamada que fala com o servidor devolve uma Promise cujo valor é exatamente o `data` da resposta e rejeita com um erro que tem `code`, `status`, `retryable`, `attempts` e, quando faz sentido, `retryInMs`. Valores em dinheiro do carrinho vêm em **centavos inteiros**.

### Chamar uma automação

```
if (omniWebapp.hasAutomation('confirmar_pedido')) {
  const run = await omniWebapp.automations.run('confirmar_pedido', { cep: '01310-100' }, { waitMs: 8000 });
  if (run.status === 'finished' && run.result) {
    console.log(run.result);
  }
}
```

A página usa o apelido, nunca o nome nem o número do fluxo. O `waitMs` padrão é de 8 segundos (máximo 20) e representa quanto a chamada espera pela primeira volta da automação; se ela demorar mais, a resposta chega como `running`. A automação roda no atendimento real do link, com uma visão privada das variáveis daquela execução:

| Variável | Conteúdo |
|---|---|
| `webapp_payload` | O objeto que a página enviou, higienizado ( `{}` se não enviou nada) |
| `webapp_id` | O identificador do webapp (por exemplo `acme.pedidos` ) |
| `webapp_install_id` | O número da instalação |
| `webapp_alias` | O apelido pedido |
| `webapp_run_id` | Identificador único da execução |
| `webapp_response` | Escrita pelo fluxo: o resultado que volta para a página (até 32 KB) |

O `payload` chega inerte: o sistema neutraliza `{{ }}` nele e nunca o avalia. Trate `webapp_payload` como você trata o texto digitado pelo cliente — valide antes de levá-lo a uma variável do contato, a um alvo de busca de atendimento, a uma URL ou a um cabeçalho de requisição. E lembre que `webapp_response` volta para o navegador do cliente: não ponha nele o que o cliente não pode ver.

## Estados, eventos e erros do SDK

| Estado | Significado |
|---|---|
| `booting` | Iniciando: validando o endereço e falando com a instância; as chamadas esperam |
| `ready` | Pronto, com chave válida |
| `keyless` | Página aberta sem link de atendimento: só página, sem rede |
| `expired` | O link expirou ou foi revogado (terminal) |
| `closed` | O servidor recusou até a leitura (terminal). Atendimento encerrado com consulta possível não muda o estado: continua `ready` com `session.chatClosed` |
| `ended` | A própria página encerrou a sessão (terminal) |
| `error` | O início falhou; só `INSTANCE_UNAVAILABLE` se resolve com `retry()` |

Os eventos disponíveis são `ready`, `session`, `permissions`, `expiring` (120 segundos antes do fim do link), `expired`, `closed`, `ended`, `error`, `offline`, `online` e `call` — este último ao fim de cada chamada de rede, com método, caminho, status, duração e número de tentativas, sem cabeçalho, corpo nem chave.

| Código | HTTP | Repete sozinho | Quando |
|---|---|---|---|
| `BAD_REQUEST` | 400 | não | Requisição inválida: o SDK recusou o argumento antes de enviar, ou o servidor recusou o corpo |
| `UNAUTHORIZED` | 401 | não | Link inexistente, expirado ou revogado, instalação desligada ou recurso desligado — a resposta é sempre a mesma, para não dar pista |
| `PERMISSION_DENIED` | 403 | não | O webapp não tem permissão para a operação |
| `PERMISSION_REVOKED` | 403 | não | A permissão foi reduzida depois de o link ser emitido; o SDK relê a sessão uma vez |
| `TEST_KEY_READONLY` | 403 | não | Chave de teste da prévia: somente leitura |
| `FIELD_NOT_ALLOWED` | 403 | não | Campo fora da lista permitida; `details.fields` traz os recusados e nada foi gravado |
| `AUTOMATION_NOT_ALLOWED` | 403 | não | Apelido desconhecido, não liberado ou fluxo excluído |
| `CONVERT_DISABLED` | 403 | não | Nesta fila o pedido é finalizado pelo atendente |
| `NOT_FOUND` | 404 | não | Não encontrado, sem dizer o motivo |
| `METHOD_NOT_ALLOWED` | 405 | não | Verbo HTTP não permitido na rota |
| `CONTACT_NOT_LINKED` | 409 | não | O atendimento ainda não está vinculado a um cadastro de contato |
| `CART_INACTIVE` / `CART_UNAVAILABLE` | 409 | não | A fila não usa carrinho sincronizado / ainda não há carrinho no atendimento |
| `CART_LOCKED` / `CART_EMPTY` | 409 | não | Carrinho bloqueado / vazio |
| `CART_NOT_CONVERTIBLE` / `CONVERT_REFUSED` | 409 | não | O carrinho não pode ser finalizado agora / o pedido não pôde ser finalizado |
| `CONVERT_IN_PROGRESS` | 409 | não | A finalização já está em andamento; `retryInMs` sugere quando olhar de novo |
| `PRESCRIPTION_REQUIRED` | 409 | não | Há produtos que exigem receita; `details.missingPrescription` lista quais |
| `CONFLICT` | 409 | não | O carrinho mudou desde a versão informada em `expectedVersion` |
| `RUN_IN_PROGRESS` | 409 | não | Já existe execução em andamento neste atendimento para esta instalação |
| `REQUEST_IN_PROGRESS` | 409 | sim | Requisição idêntica ainda em andamento; o SDK espera e repete até 3 vezes |
| `CHAT_CLOSED` | 410 | não | Atendimento encerrado: escrita e automações recusadas; as leituras seguem valendo até a chave vencer |
| `PAYLOAD_TOO_LARGE` | 413 | não | Conteúdo grande demais |
| `UNSUPPORTED_MEDIA_TYPE` | 415 | não | O corpo precisa ser JSON |
| `VALIDATION_FAILED` | 422 | não | Dados inválidos; `details` traz campo e motivo de cada recusa |
| `RATE_LIMITED` | 429 | sim | Muitas requisições: o SDK espera `retryInMs` (até 10 s), pausa as seguintes e repete até 2 vezes |
| `AUTOMATION_THROTTLED` | 429 | não | A automação foi executada vezes demais neste atendimento |
| `INTERNAL_ERROR` | 500 | não | Não foi possível concluir; nunca é repetido em silêncio, porque a operação pode ter sido feita |
| `CHAT_NOT_LOADED` | 503 | sim | O atendimento está sendo carregado (instância acabou de iniciar) |
| `SERVICE_UNAVAILABLE` | 503 | sim | Serviço indisponível no momento |
| `AUTOMATION_SUSPENDED` | 503 | não | A automação está suspensa pela instância |
| `NO_SESSION` | — | não | Página sem link de atendimento, ou sessão já encerrada |
| `NETWORK` / `TIMEOUT` | — | sim | Falha de rede / prazo estourado (15 s; em `automations.run`, `waitMs` mais 12 s) |
| `ABORTED` / `BAD_RESPONSE` | — | não | Chamada cancelada pelo `signal` / resposta fora do envelope esperado |
| `INVALID_LINK` | — | não | Endereço que não é um link válido: chave malformada, página não aberta pela instância (por exemplo o endereço direto da CDN) ou servidor que não respondeu como uma instância |
| `LINK_INCOMPLETE` | — | não | Link cortado: tem o marcador `s=1` mas não a chave |
| `INSTANCE_UNAVAILABLE` | — | `retry()` | A instância não respondeu ou está desligada |
| `UPDATE_REQUIRED` / `SDK_REVOKED` | — | não | SDK da página antigo demais, ou revogado: a chave não é enviada |
| `UNSUPPORTED_BROWSER` | — | não | Falta `fetch` ou `Promise`, ou o navegador abriu a página sem o isolamento exigido — nesse caso o SDK interrompe a página |

### Depois do encerramento do atendimento

O link continua abrindo depois que o atendimento termina — para o cliente confirmar um dado ou responder algo —, mas em **modo consulta**, até o prazo acabar. Nesse modo o servidor recusa tudo o que muda algo com `CHAT_CLOSED` (410), e as leituras de contato e de oportunidades já vinculadas continuam funcionando. Três cuidados na página:

- Leia `session.chatClosed` no `ready` e esconda ou desabilite os botões de escrita; as permissões de escrita já chegam reduzidas a leitura.
- Trate o evento `closed`, que sai uma vez com `{ code: 'CHAT_CLOSED', readOnly: true }`. O estado continua `ready` e o SDK não desenha tela: a decisão do que mostrar é da página.
- Não espere automações nem carrinho: `session.automations` fica vazio e `session.cart.available` fica falso.

## Isolamento, armazenamento e segurança

A instância entrega a página com `Content-Security-Policy: sandbox` e **sem** `allow-same-origin`: para o navegador, cada página é um documento de origem opaca. O código do parceiro não alcança o login nem os dados do painel, o que outro webapp guardou, nem as outras páginas do próprio webapp. As chamadas da página saem com `Origin: null` e sem cookies — a lista de origens permitidas do servidor do fornecedor precisa aceitar `null` ou `*`.

| Recurso | Na página publicada |
|---|---|
| `localStorage`, `sessionStorage` | Memória temporária que o SDK instala antes do seu código: a API é a mesma, mas some ao recarregar e tem teto de 5 milhões de caracteres |
| `document.cookie` | Memória temporária (até 50 cookies); nenhum cookie é enviado a servidor |
| IndexedDB, Cache Storage, service worker | Não existem: lançam erro |
| `new Worker(url)` | Só com `blob:`, porque um arquivo da página é de outra origem |
| `BroadcastChannel`, `window.opener` | Não conversam com outras páginas; o SDK zera `window.opener` |
| Arquivos da página | Só por caminho relativo; cada arquivo que não é `.html` chega por redirecionamento à CDN, que o navegador guarda por 1 hora |
| Requisições aos próprios arquivos | São entre origens diferentes: só `GET` e `HEAD`, cabeçalhos simples mais `content-type` e `authorization` |
| Política de conteúdo própria | `'self'` bloqueia os seus arquivos, porque eles vêm da CDN: se precisar de política, liste também a origem da CDN |
| Quadro para outra página do webapp | Não carrega; use `srcdoc`, `blob:` ou `fetch` com `innerHTML` |
| Outra página `.html` da versão | Abre com o SDK, mas sem a chave: cada página é um documento novo. O que depende do atendimento fica numa página só, com roteador por hash |
| Permissões do navegador (câmera, microfone, localização, área de transferência) | As já concedidas à instância não valem para a página; o navegador pergunta de novo |

### O que cada nível de permissão permite

`write` nunca é cheque em branco, porque quem segura a chave é o cliente. As listas são fixas no servidor e tudo é filtrado por lista branca: campo fora dela simplesmente não existe para a página.

| Recurso | `read` | `write` |
|---|---|---|
| Contato | Nome, e-mail, telefone, data de nascimento e endereço; CPF/CNPJ, campos livres e campos extras só se o administrador liberar | Somente campos de perfil que não identificam a pessoa (nome, e-mail, nascimento, endereço); o telefone nunca é alterado; CPF/CNPJ só se estiver vazio e liberado; consentimento e opt-outs ficam fora |
| Oportunidades | As oportunidades abertas ou congeladas deste cliente, nos funis e campos que o administrador marcar | Só os campos de formulário que o administrador liberar |
| Carrinho | Itens, preços, descontos já aplicados, totais e os campos de formulário liberados | Adicionar, alterar e remover itens, preencher o formulário liberado e, só se a fila permitir que o cliente finalize, finalizar o pedido; nunca frete, desconto nem nota interna |
| Automações | Lista os apelidos liberados | Executa os apelidos liberados, no atendimento real, e recebe `webapp_response` de volta |

### A chave temporária

- Formato opaco, gerada a cada envio, nunca um JWT; o servidor guarda só o resumo dela.
- Vale para **um** atendimento, fixado na criação. Encerrado o atendimento, ela não morre: continua valendo até o prazo, em modo consulta. Se o atendimento for reaberto, ganha número novo e a chave antiga nunca passa para ele.
- Prazo absoluto por instalação (padrão 24 horas, de 5 a 1440 minutos). O que ela pode fazer é avaliado ao vivo, não fica gravado nela.
- Na API viaja só no cabeçalho `Authorization`; no link, no fragmento `#k=`, que o navegador não envia a servidor nenhum nem ao `Referer`.
- Enquanto a página está aberta, qualquer script dela consegue ler a chave no endereço. **Não carregue scripts de terceiros** em páginas de webapp, e peça prazo curto quando a página lida com dado sensível.

> **O cliente é o portador do dado.** A página roda no navegador dele e lê os dados dele com a chave dele. O código do fornecedor pode enviar tudo o que consegue ler para o servidor do próprio fornecedor, e o sistema não vê para onde. Por isso: peça o mínimo no manifest, e trate o fornecedor como operador de dados pessoais — quem instala é quem responde perante o titular. Confira `session.identity` antes de pedir dado sensível: o link pode ter sido repassado.

Riscos conhecidos e aceitos nesta versão: a página aparece sob o domínio e o cadeado da instância, e o isolamento protege o painel mas não impede que uma página falsa de login ou pagamento do fornecedor pareça legítima — por isso se aprova apenas fornecedor conhecido e se desabilita a instalação ao menor sinal; a chave aparece na mensagem, no histórico e em exportações, o que se mitiga com prazo curto, ausência de log e modo consulta após o encerramento; um navegador embutido que ignore o isolamento é interrompido pelo SDK, mas scripts já em execução não podem ser parados.

## Limites da API que a página usa

| O que | Limite |
|---|---|
| Corpo de uma chamada | 128 KB |
| `payload` de uma automação | 64 KB depois de higienizado |
| `webapp_response` | 32 KB |
| Execuções de automação | 6 por minuto por link; 20 em 2 minutos por automação e atendimento; 1 por vez, com 1 segundo entre elas; até 8 simultâneas na instância |
| Operações de carrinho numa chamada | 50 |
| Escritas | 30 por minuto por link (10 para o contato) |
| Chaves de teste na prévia | 10 por hora por atendimento |

Quando um limite é ultrapassado, o SDK recebe `RATE_LIMITED`, `PAYLOAD_TOO_LARGE` ou `AUTOMATION_THROTTLED`, com `retryInMs` quando faz sentido esperar.

## O que não existe nesta versão

- Envio do link **fora da janela de 24 horas** por modelo do WhatsApp: o elemento não envia e anota `WINDOW_CLOSED`; use um modelo aprovado pelos meios normais.
- Link enviado por assistente de IA, por campanha ou por envio automático.
- Link em URA telefônica e em ligações.
- Mini App do Telegram e equivalentes de outras plataformas.
- Anexos do carrinho e histórico de pedidos pela página.
- Chave que valha para mais de um atendimento, “voltar ao chat” e troca de atendimento com a mesma chave.
- Escrita depois do encerramento do atendimento.
- Recurso de pesquisa na API do webapp: para responder uma pesquisa, use o mecanismo da própria pesquisa.
- Link para um atendimento que já terminou.
- Modo simulado na prévia: ela usa a API de verdade, com chave somente leitura.
- Envio de `.zip` — envie os arquivos ou a pasta.
- Armazenamento que sobreviva ao recarregamento no aparelho do cliente.
- Webapp hospedado fora da plataforma: só se instala o que foi publicado pelo editor da própria plataforma.

## Diagnóstico: sintomas e causas

### O cliente vê uma tela do SDK

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Link expirado | A chave passou do prazo, foi revogada ou o webapp foi desabilitado | O cliente precisa de um link novo, que só sai de um novo envio no atendimento |
| Atendimento encerrado | O servidor recusou até a leitura do atendimento | Link novo, em novo atendimento aberto; não há “reabrir” com a mesma chave |
| A página abre depois do encerramento mas não grava | Modo consulta | Esperado: leia `session.chatClosed`, esconda os botões de escrita e trate o evento `closed` |
| O link não abre mais depois de algumas horas | Prazo da duração do link vencido | Peça duração maior ao administrador, dentro do teto declarado no manifest |
| Página desatualizada | SDK da página antigo ou revogado | Republicar o webapp: a publicação injeta o SDK vigente |
| Serviço indisponível | A instância não respondeu, ou os webapps estão desligados nela | Tentar novamente; se persistir, falar com o administrador |
| Link inválido ou incompleto | O link foi cortado ou alterado ao ser copiado | Reenviar pelo fluxo |
| Página não encontrada na página publicada | Webapps desligados na instância, instalação desabilitada ou removida, endereço errado | Reabilitar em Webapps instalados e enviar link novo |
| Esta página foi removida pelo fornecedor | A versão do link foi excluída (lápide) | O fornecedor publica de novo; o cliente precisa de link novo, que segue a produção |
| Página abre, mas `fetch`, módulos, fontes ou `Worker` falham em silêncio | A CDN não libera CORS para páginas em sandbox, ou a página usa cabeçalho próprio ou método diferente de `GET` nos próprios arquivos | Mande cabeçalhos e métodos especiais ao servidor do fornecedor, não aos arquivos da página |
| Navegador incompatível num aplicativo embutido | O navegador ignorou o isolamento e o SDK interrompeu a página | Pedir ao cliente que abra no navegador do aparelho |

### Ao verificar, publicar ou testar

| Sintoma | Causa | O que fazer |
|---|---|---|
| `E_CDN_KEY_EXISTS` | Aquele número de versão já tem na CDN arquivos com conteúdo diferente | Aumentar o número da versão no manifest |
| `E_CDN_VERSION_RETIRED` | O número pertence a uma versão excluída | Usar um número maior |
| `E_INJECT_ALREADY` | O HTML já contém o bloco `omni-webapp:begin` | Remover o bloco: o servidor o acrescenta sozinho |
| “Publicação indisponível nesta instância” | A CDN ou o SDK não estão configurados na instância | Editar e testar normalmente e acionar o suporte |
| “Já existem 5 versões publicadas” | Teto atingido | Escolher qual apagar, nunca a que está em uso |
| Página em branco na prévia | Caminhos absolutos ( `/assets/app.js` ) apontam para a raiz da instância, não para a pasta do webapp | Usar caminhos relativos; o Verificar acusa `ABSOLUTE_ASSET_PATH` |
| `localStorage` some ao recarregar, IndexedDB lança erro | Isolamento da página | Esperado: guarde no servidor do fornecedor o que precisa durar |
| Nada acontece ao gerar o link de teste | O atendimento precisa estar aberto e ser seu | Conferir a mensagem na tela e o atendimento escolhido |

### O botão não chega ao cliente

- `WINDOW_CLOSED`: a janela de 24 horas do canal está fechada; o elemento não envia e é preciso um modelo aprovado antes.
- O canal não tem botão de URL: o elemento manda o texto com o link no fim.
- `WEBAPP_DISABLED` ou `WEBAPP_MISMATCH`: o webapp está desabilitado, ou o elemento aponta para outra instalação.
- `NO_CHAT`: não há atendimento real — é automação de CRM, ticket ou pesquisa, ou ligação.

## Checklist antes de publicar e antes de habilitar

> **Antes de publicar**
>
> - A página de entrada e o ícone existem e o nome bate com o arquivo.
> - O manifest não pede nada além do que a página usa — cada permissão a mais é um argumento a mais para o administrador recusar.
> - Todos os caminhos são relativos e não há `<base href>`.
> - Nenhum HTML traz o bloco do SDK e nenhuma política de conteúdo restringe a `'self'`.
> - O teste foi feito com atendimento aberto e link de teste, conferindo o painel de chamadas.
> - O número da versão é maior que todas as anteriores, inclusive as excluídas.

> **Antes de habilitar uma instalação**
>
> - O fornecedor é conhecido e o autor declarado confere com quem entregou.
> - A página de entrada abre e carrega o SDK.
> - A concessão está no mínimo: nada de escrita sem necessidade, nenhum campo sensível liberado por conveniência.
> - Cada automação mapeada foi lida antes de ser liberada e trata `webapp_payload` como dado de cliente.
> - A duração do link é a menor que atende ao uso.
> - A configuração não tem segredo — ela é pública para o cliente final.

---

# Tour Guiado no Sistema Inteiro — Planejamento

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/tour-guiado-planejamento.html*

**Resumo.** O tour guiado já funciona no módulo de Extensões. Este é o plano para levar o mesmo recurso às demais telas: quanto custa, em que ordem fazer, como dividir o trabalho e o que pode dar errado.

> **Em uma frase:** tecnicamente é possível e o motor já existe. O custo não depende só de “quantas telas”, e sim de “telas × perfis”. O parecer é fazer em fases, começando por um piloto de três telas.

## 1. O tamanho do alvo

| Medida | Quantidade |
|---|---|
| Rotas catalogadas no sistema | 124 |
| Telas de administração (/base/config) | 64 |
| Módulos de operação (atendimento, CRM, tickets, tarefas…) | 12 |
| Categorias de configuração | 26 |
| Capítulos já escritos neste manual (mapa pronto) | 37 |

**Multiplicador de perfis:** as telas mudam conforme o perfil. A tela de atendimento aparece vazia para um Administrador; a de usuários só faz sentido para quem administra. Para cobrir as telas de agente é preciso uma conta de agente; as de supervisão, uma conta de supervisor. É esse multiplicador que mais encarece o projeto.

E nem toda rota merece um tour: telas de detalhe (com identificador), telas de erro e variações quase idênticas de uma mesma tela não agregam.

## 2. Custo por tela

O motor do tour já está pronto e reaproveitável, e as dificuldades de automação da interface estão mapeadas. Isso reduz muito o custo por tela em relação à primeira.

| Etapa | Esforço |
|---|---|
| Descoberta (abrir a tela, mapear os pontos de destaque) | 2 a 4 execuções de navegador |
| Redação dos passos (6 a 12 por tela) | 50 a 120 linhas |
| Verificação (rodar até zero falhas) | 2 a 4 execuções |
| Total por tela·perfil | 10 a 25 minutos de trabalho |

## 3. Fases sugeridas

**Piloto — 3 telas, 1 perfil** Mede o custo real em vez de estimá-lo. Sugestão: Usuários, Filas e Atendimento do agente.

**Fase A — essencial (~12 telas, 1 perfil)** As telas usadas todos os dias, onde a dúvida realmente aparece. Melhor custo-benefício do projeto.

**Fase B — administração (~30 telas)** Cobre o menu de Configurações.

**Fase C — cobertura ampla (~70 telas, 2 perfis nas telas-chave)** Projeto de porte, com manutenção contínua.

Estimativa de manutenção: cerca de 10% a 15% do custo inicial por ano — o sistema muda, e cada mudança pode deslocar um ponto de destaque.

## 4. Arquitetura recomendada

Hoje o tour é um arquivo com os passos dentro. Para escalar, ele se separa em três partes:

```
tour/motor.js            o motor (carrega os passos conforme a tela)
tour/passos/<rota>.js    um arquivo de passos por tela
tour/indice.json         mapa: rota → arquivo + título do tour
```

- **Verificação por versão:** cada passo declara a versão do sistema em que foi conferido. Se a versão mudar, o tour avisa em vez de apontar errado.
- **Cardápio de tours:** quando a tela ainda não tem tour próprio, o recurso sugere os que existem.
- **Teste automático:** um verificador roda todos os tours periodicamente e lista os passos quebrados. É o que impede a manutenção de virar uma bola de neve.

## 5. Como dividir o trabalho

Nem tudo paraleliza bem. O que funciona:

- **Não paralelizar o teste ao vivo:** a mesma conta aberta em vários navegadores derruba a sessão anterior e gera falhas fantasma.
- **Paralelizar a redação:** escrever os passos de cada tela é independente e pode ser distribuído.
- **Desenho sugerido:** um coletor (ao vivo, em série) → vários redatores (em paralelo) → um verificador (ao vivo, em série).
- **Alternativa:** uma conta de teste por executor, o que permite paralelizar também a verificação.

## 6. Riscos e cuidados

- **Mudança de interface:** atualizações do sistema podem deslocar elementos. O aviso do tour e o teste automático cobrem esse risco.
- **Perfis:** sem contas de teste por perfil, parte das telas não pode ser coberta nem validada.
- **Política de segurança da instância:** pode restringir a execução por atalho; a execução pelo console do navegador continua funcionando.
- **Telas que não se deixam conduzir:** formulários embutidos na página e listas expansíveis nem sempre respondem a comando automático — nesses casos o tour *aponta e explica*, em vez de operar.

## 7. Recomendação

Tratar como projeto futuro, em fases, com o **piloto de três telas** como primeiro passo — ele troca a estimativa por números reais. Se o piloto ficar na faixa de 10 a 25 minutos por tela, a Fase A se justifica de imediato; a Fase C é um projeto de porte, com manutenção própria.

Vale registrar também uma conversa com o fornecedor da plataforma: um botão nativo de “ver tour” em cada tela seria o formato ideal, e o material produzido aqui serviria de base para isso.

---

# Gerenciador e Automatizador de Backups

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/backups.html*

**Resumo.** Guia operacional para proteger, consultar, validar e, quando suportado, restaurar históricos de atendimento.

> **Antes de começar:** o acervo descreve duas experiências com nomes próximos, mas recursos e fluxos diferentes. Este capítulo as mantém separadas. Confirme com o suporte qual aplicativo e versão estão homologados para a sua instância; não presuma que arquivos, configurações ou funções sejam intercambiáveis.

## 1. Escopo e diferenças entre as soluções

Os dois aplicativos salvam localmente dados de atendimentos da plataforma, porém os manuais atribuem objetivos e operações diferentes a cada um.

| Aspecto | Automatizador / Backup Manager | Gerenciador de Backup |
|---|---|---|
| Fonte documental | “Manual Automatizador de backups”, identificado internamente como Backup Manager e atualizado em 27/01/2025. | “Manual de Uso. Gerenciador de Backups”, sem data de revisão informada no texto extraído. |
| Finalidade descrita | Antecipar ou acompanhar a proteção de atendimentos sujeitos à limpeza automática por limite da instância. | Baixar o histórico disponível para consulta local e permitir a restauração de conversas para a plataforma. |
| Escopo de captura | Atendimentos encerrados no dia anterior e/ou atendimentos que serão excluídos durante a limpeza automática. | Backup completo, backup por período ou backup recorrente agendado. |
| Armazenamento | Pasta escolhida pelo usuário; sem escolha, o manual informa que é usada a pasta do programa. | Pasta de download escolhida pelo usuário, em formato SQLite ou JSON. |
| Consulta e exportação | Lista dos atendimentos baixados, visualização da conversa, CSV da lista e download de cópia com chat, imagens, documentos e PDF da conversa. | Dashboard, alternância entre SQLite e JSON, busca por ID/nome/telefone, filtro por data e visualização offline do transcript. |
| Restauração | Não é descrita no manual de 2025. | Restaura atendimentos selecionados como novos registros na plataforma, com novos IDs. |

> **Limite de escopo:** estes backups tratam do histórico de atendimentos descrito nos manuais. As fontes não afirmam que eles sejam uma cópia integral da instância, de usuários, filas, automações, CRM, configurações ou bancos de telefonia. Não os trate como recuperação completa de desastre sem confirmação formal do fornecedor.

### O que a limpeza automática significa neste contexto

O manual do Automatizador informa que a plataforma pode executar uma limpeza técnica quando a instância excede seu limite. O aplicativo pode guardar os atendimentos encerrados no dia anterior de forma antecipada e/ou capturar os atendimentos associados à limpeza. O manual não documenta o cálculo do limite, o prazo de exclusão nem uma garantia de recuperação de itens já removidos.

## 2. Pré-requisitos, instalação e acesso

### 2.1 Pré-requisitos operacionais

- Computador Windows autorizado para executar o aplicativo e permanecer ativo nos horários necessários.
- Link da instância e chave global de API válidos.
- Pasta local com espaço suficiente e permissão de leitura e gravação para o usuário do aplicativo.
- Conexão estável com a plataforma durante download ou restauração.
- Responsável autorizado para custodiar a API, os arquivos e eventuais restaurações.

> **Chave global de API:** ela autoriza operações sobre dados da instância; no Gerenciador, o manual declara que permite leitura e gravação. Trate-a como segredo. Não a inclua em chamados, capturas, scripts, nomes de arquivo ou neste manual. Se houver suspeita de exposição, revogue ou substitua a chave na plataforma e atualize a configuração do aplicativo.

### 2.2 Instalação do Automatizador / Backup Manager

1. Obtenha o instalador somente pelo canal oficial ou pelo suporte responsável. O link aparece como marcador no documento de origem e, por isso, não é reproduzido aqui.
2. Valide a procedência do arquivo e a identidade do publicador antes de executar. Se o Windows exibir um alerta, não o ignore automaticamente.
3. Execute o instalador e siga o fluxo padrão até **Instalar**; aguarde a conclusão.
4. Abra o aplicativo e faça a configuração inicial antes de deixá-lo operando em segundo plano.

> **Atualizações:** o manual informa que o Backup Manager verifica atualizações ao iniciar. Quando houver uma, use **Atualizar**. Para o instalador prosseguir, encerre primeiro o aplicativo pelo ícone na bandeja do Windows e siga as instruções exibidas.

### 2.3 Dados de conexão

| Aplicativo | Campo | Como preencher com segurança |
|---|---|---|
| Automatizador | Nome da instância | Use o identificador da sua instância conforme o endereço de acesso. O manual antigo solicita o nome, não necessariamente a URL completa. |
| Automatizador | Chave de acesso API | O manual orienta obtê-la em Configurações › Geral, pela ação de copiar a chave global de API. |
| Gerenciador | Link da Instância | Informe a URL completa da plataforma de atendimento, usando exclusivamente o endereço oficial da organização. |
| Gerenciador | API Key Global | Cole a chave fornecida pela administração da plataforma. |
| Gerenciador | Dados de contato | E-mail e telefone são opcionais segundo o manual; preencha apenas se houver finalidade e política de privacidade definidas. |

## 3. Configuração do Automatizador / Backup Manager

Após autenticar, o Automatizador apresenta uma tela de preferências. As duas opções de escopo podem ser usadas conforme a necessidade documentada:

| Preferência | Quando usar | Efeito descrito |
|---|---|---|
| Atendimentos encerrados no dia anterior | Rotina preventiva diária. | Guarda localmente os atendimentos antes do backup associado à limpeza automática. |
| Atendimentos que serão excluídos na limpeza | Proteção vinculada ao mecanismo de limpeza técnica. | Realiza o backup quando o limite da instância é excedido e a limpeza começa. |

1. Autentique com o nome da instância e a chave global de API.
2. Selecione uma ou as duas preferências de escopo, conforme a política da operação.
3. Escolha explicitamente uma pasta segura para os arquivos.
4. Salve a configuração e mantenha o aplicativo em execução em segundo plano.
5. Abra a tela de atendimentos após a primeira execução e confirme que a lista recebeu registros.

> **Evite o destino padrão:** embora o manual permita usar a pasta do programa quando nenhum destino é definido, uma pasta dedicada facilita controle de acesso, monitoramento de espaço, cópia externa e retenção. A documentação não garante que arquivos na pasta do programa sobrevivam a desinstalações, limpezas ou reinstalações.

### Alterar preferências

Use a **engrenagem** no canto superior direito do Backup Manager para retornar às configurações. Registre a alteração em seu controle operacional e valide a próxima execução; o manual não descreve versionamento nem histórico de mudanças da configuração.

## 4. Configuração do Gerenciador de Backup

### 4.1 Formato e pasta de download

| Escolha | Indicação do manual | Ponto de atenção |
|---|---|---|
| SQLite | Recomendado para grandes volumes e consultas rápidas dentro do aplicativo. | Preserve o arquivo como unidade; cópias incompletas ou concorrentes podem comprometer a consulta. O manual não descreve reparo do banco. |
| JSON | Formato estruturado para importação em outros sistemas. | Valide o consumidor externo antes de depender da integração; a fonte não publica um esquema de campos ou garantia de compatibilidade. |
| Pasta de Download | Destino de todos os backups; selecionado por Escolher. | Use pasta dedicada, protegida e com capacidade monitorada. |

1. Na primeira abertura, informe o **Link da Instância** e a **API Key Global**.
2. Preencha os dados de contato somente se aplicáveis.
3. Escolha **SQLite** ou **JSON** conforme o uso pretendido.
4. Clique em **Escolher** e defina a pasta de download.
5. Clique em **Salvar**.

### 4.2 Backup completo

1. Na tela inicial, clique no botão laranja **Backup Completo**.
2. Leia o aviso de confirmação.
3. Clique em **Continuar Backup**.
4. Mantenha o computador ligado e o aplicativo aberto até a conclusão.

A primeira carga pode ser demorada porque percorre todo o histórico disponível, do atendimento mais antigo ao mais recente. “Todo” significa o conteúdo ainda disponível à aplicação na instância; a fonte não promete recuperar dados anteriormente excluídos.

### 4.3 Backup por período

1. Na tela inicial, clique em **Backup por Período**.
2. Selecione a **Data Inicial** e a **Data Final**.
3. Clique em **Iniciar Backup**.
4. Ao concluir, filtre o mesmo intervalo no Dashboard e valide os resultados.

> **Faixa documentada:** o período mínimo é de 1 dia. Para desempenho e prevenção de travamentos, o manual recomenda processar no máximo 90 dias por vez. Divida intervalos maiores em lotes consecutivos e registre quais lotes já foram concluídos.

## 5. Agenda e execução recorrente

O agendamento explícito pertence ao **Gerenciador de Backup**. No Automatizador, a documentação apenas informa que o aplicativo permanece em segundo plano e executa as preferências configuradas; ela não apresenta dias, horários ou uma tela de agenda.

### 5.1 Configurar o agendamento no Gerenciador

1. Acesse **Configurações**.
2. Localize **Agendamento de Backup**.
3. Marque os dias da semana desejados.
4. Defina um horário para cada dia.
5. Clique em **Salvar**.
6. Após o primeiro horário programado, confirme a data do último backup e consulte registros no Dashboard.

> **Condição obrigatória:** no horário agendado, o computador deve estar ligado, sem suspensão ou hibernação, e o Gerenciador deve permanecer aberto, ainda que minimizado. Um agendamento salvo não é prova de execução.

### 5.2 Plano de agenda sugerido para a operação

As frequências abaixo são um modelo de governança, não opções automáticas prometidas pelos manuais. Ajuste-as ao volume, à criticidade e às regras internas.

| Rotina | Objetivo | Evidência a registrar |
|---|---|---|
| Recorrente | Capturar novos atendimentos em dias e horários previsíveis. | Data/hora da última execução, intervalo coberto e quantidade apresentada. |
| Periódica de conferência | Reprocessar um período curto quando houver lacuna ou falha. | Datas inicial/final e resultado da validação. |
| Completa inicial ou controlada | Formar uma linha de base do histórico disponível. | Data, duração, formato, destino e totais observados. |
| Teste de restauração | Demonstrar que o conteúdo pode voltar à plataforma. | ID local, novo ID criado, aprovação e resultado funcional. |

## 6. Destino, capacidade e retenção

> **O que não está nas fontes:** os manuais não documentam exclusão automática, rotação, compressão, criptografia, cópia para nuvem, replicação, prazo de retenção nem limite de tamanho. Portanto, configure esses controles fora do aplicativo somente sob uma política aprovada e sem alterar arquivos em uso.

### 6.1 Seleção do destino

- Prefira uma pasta exclusiva para backup, fora de diretórios temporários e fora da pasta do programa.
- Restrinja o acesso à conta operacional e aos responsáveis autorizados.
- Monitore o espaço livre e considere o crescimento de conversas, imagens e documentos.
- Se houver cópia secundária, valide que ela inclui todos os arquivos necessários e que respeita a legislação e a política de dados da organização.
- Não use uma sincronização externa como substituto da validação do backup local.

### 6.2 Matriz de retenção a ser definida pela organização

Registre a decisão em formato semelhante ao modelo abaixo. Os valores são marcadores e devem ser aprovados pelo responsável jurídico, de segurança e pelo dono do processo.

```
Conjunto: histórico de atendimentos
Responsável: [função autorizada]
Formato: [SQLite ou JSON / exportação do Automatizador]
Destino primário: [pasta corporativa aprovada]
Cópia secundária: [local aprovado ou não aplicável]
Retenção: [prazo aprovado]
Base legal/finalidade: [referência interna]
Revisão de acesso: [periodicidade]
Teste de restauração: [periodicidade]
Descarte: [método aprovado e evidência]
```

### 6.3 Antes de mover, arquivar ou excluir

1. Encerre ou pause o aplicativo para evitar copiar um arquivo ainda em gravação.
2. Registre o período e o formato do conjunto.
3. Crie a cópia no destino aprovado.
4. Valide a abertura e uma amostra de atendimentos na cópia.
5. Somente descarte a origem se a política autorizar e se a cópia estiver validada.

> **Não deduza compatibilidade:** não converta SQLite em JSON, não edite IDs e não reorganize internamente os arquivos esperando que o aplicativo os reconheça. Os manuais não documentam migração entre formatos nem importação de conjuntos alterados.

## 7. Consulta, exportação e validação

### 7.1 No Automatizador

- **Baixar CSV:** gera uma lista de atendimentos para uso em planilhas.
- **Download do arquivo:** salva uma cópia com arquivos do atendimento — chat, imagens e documentos — e gera um PDF da conversa.
- **Visualizar atendimento:** abre a conversa para consulta.

### 7.2 No Gerenciador

- Alterne a **Fonte de Dados** entre SQLite e JSON, quando houver dados nesses formatos.
- Pesquise por ID do atendimento, nome do cliente ou número de telefone.
- Use o filtro de data para isolar o intervalo desejado.
- Consulte os cards de total de downloads, resultados encontrados e data do último backup.
- Na coluna de ação, clique em **Ver** para ler offline datas, mensagens e a informação de quem encerrou o chat.

### 7.3 Checklist de validação

1. **Execução:** confirme se a aplicação indicou conclusão sem erro e registre data/hora.
2. **Atualidade:** confira o card ou indicador de último backup; compare com a agenda prevista.
3. **Cobertura:** filtre o período processado e verifique se existem registros nas datas inicial e final esperadas.
4. **Conteúdo:** abra uma amostra de conversas antigas e recentes; confira mensagens, datas e encerramento.
5. **Anexos:** quando usar a exportação do Automatizador, abra amostras de imagens e documentos e confira o PDF gerado.
6. **Pesquisa:** localize ao menos um atendimento conhecido por ID e, quando aplicável, nome ou telefone.
7. **Recuperação:** em ambiente e janela aprovados, execute um teste controlado de restauração pelo Gerenciador e registre o novo ID.

> **Validação não é só contagem:** um total preenchido prova que houve registros, mas não confirma legibilidade, anexos, intervalo completo ou possibilidade de restauração. Mantenha evidências de amostragem sem expor dados pessoais desnecessários.

## 8. Restauração pelo Gerenciador

A restauração descrita nas fontes existe no **Gerenciador de Backup**. Ela envia uma cópia da conversa local para a plataforma online. O manual do Automatizador não documenta essa função.

> **Ação com escrita na plataforma:** restaure somente com autorização, janela de mudança e escopo conhecido. Uma restauração cria dados na instância e pode afetar relatórios, auditorias, integrações ou pesquisas por atendimento. Se possível, valide primeiro em ambiente de teste homologado.

### 8.1 Procedimento

1. Na lista do Gerenciador, pesquise e visualize offline cada conversa a recuperar.
2. Confirme que o atendimento, o conteúdo e o período correspondem à solicitação aprovada.
3. Marque o *checkbox* ao lado de cada chat autorizado.
4. Clique no botão roxo **Restaurar Selecionados**.
5. Revise o conjunto apresentado e confirme na janela de aviso.
6. Aguarde a mensagem de **Sucesso**; não repita a operação enquanto o resultado estiver indefinido.
7. Na plataforma online, localize o novo registro, valide o conteúdo e registre a relação entre o ID original e o novo ID.

### 8.2 Regra crítica dos IDs

O atendimento restaurado recebe um **novo ID** na plataforma. O ID original permanece inalterado no backup local. Portanto, a restauração não “ressuscita” o mesmo registro: ela cria uma nova cópia online com o conteúdo preservado.

```
ID no backup local: [ID_ORIGINAL]  →  ID após restauração: [NOVO_ID]
Solicitação/aprovação: [REFERÊNCIA_INTERNA]
Data e responsável: [REGISTRO_DE_AUDITORIA]
Resultado da conferência: [VALIDADO / REQUER ANÁLISE]
```

> **Evite duplicidade:** antes de repetir uma restauração após demora ou erro visual, procure o atendimento na plataforma e consulte o registro operacional. A fonte não descreve deduplicação nem reversão automática de restaurações repetidas.

## 9. Segurança e governança

### 9.1 Princípios mínimos

| Controle | Aplicação prática |
|---|---|
| Menor privilégio | Limite o acesso ao computador, aplicativo, pasta e API às funções autorizadas. Como a fonte exige chave global, compense o privilégio elevado com custódia, rotação e auditoria. |
| Confidencialidade | Backups podem conter mensagens, nomes, telefones, imagens e documentos. Use armazenamento corporativo aprovado, controle de acesso e proteção do dispositivo. |
| Integridade | Não edite arquivos de backup manualmente. Faça cópias somente com o aplicativo parado e valide a abertura depois. |
| Disponibilidade | Monitore espaço, energia, suspensão do Windows, conectividade e execução do aplicativo. |
| Rastreabilidade | Registre configurações, execuções, falhas, exportações, acessos e restaurações, incluindo a relação entre IDs. |
| Retenção e descarte | Defina prazo e descarte conforme finalidade, contratos e requisitos legais; os aplicativos não fornecem essa política no material consultado. |

### 9.2 Cuidados com instalação, atualização e desinstalação

- Baixe instaladores apenas de canal oficial; valide procedência antes de usar a opção de execução quando o Windows alertar.
- Antes de atualizar ou desinstalar, confirme que não há backup nem restauração em andamento.
- O manual do Automatizador orienta fechar o aplicativo pela bandeja antes de atualizar ou remover.
- Na remoção completa do Automatizador, o manual cita apagar a pasta de cache do aplicativo no perfil do usuário. **Antes disso, preserve e valide os backups**; não confunda cache com acervo.
- Não copie para documentação nomes reais de instância, URLs privadas, chaves ou caminhos internos.

## 10. Troubleshooting

| Sintoma | Verificações | Ação segura |
|---|---|---|
| Agendamento não executou | Computador estava ligado? Aplicativo aberto? Windows suspendeu ou hibernou? Dia e horário foram salvos? | Corrija energia/suspensão, abra o aplicativo e reprocesse o intervalo perdido por Backup por Período. |
| Erro de API ou conexão | URL/nome da instância está correto? A chave global foi alterada ou revogada? Há conectividade? | Revise em Configurações, obtenha uma chave válida com a administração e teste novamente sem registrar o segredo em texto aberto. |
| Backup completo muito lento | É a primeira execução? O histórico é volumoso? O computador permanece ativo? | Aguarde sem desligar. Nas execuções seguintes, prefira períodos novos e, para intervalos amplos, lotes de até 90 dias. |
| Travamento em backup por período | O intervalo ultrapassa 90 dias? Há espaço e conexão estável? | Divida em lotes menores e consecutivos; valide cada lote antes de avançar. |
| Sem espaço em disco | Capacidade da pasta de download, crescimento de anexos e existência de cópias antigas. | Libere ou amplie espaço conforme a política. Não apague o único conjunto válido nem mova arquivos durante execução. |
| Atendimentos não aparecem | Fonte SQLite/JSON correta? Filtro de data ou pesquisa restringe a lista? O período foi processado? | Limpe filtros, selecione a fonte correta, consulte a data do último backup e reprocesse apenas a lacuna confirmada. |
| Atualização não avança | O Backup Manager continua aberto na bandeja? | Confirme que nenhuma operação está ativa, feche pelo ícone da bandeja e retome o instalador. |
| Restauração sem resultado claro | Houve mensagem de Sucesso? Um novo registro já apareceu? A API ainda tem autorização de gravação? | Não repita às cegas. Pesquise na plataforma, registre a evidência e acione o suporte se o estado permanecer indefinido. |
| ID restaurado é diferente | Comportamento esperado do Gerenciador. | Associe o ID original local ao novo ID online em seu registro de auditoria. |

### Coleta mínima para suporte

Antes de abrir um chamado, registre versão do aplicativo, tipo de operação, intervalo, data/hora, formato, espaço livre aproximado, mensagem de erro e resultado da última execução válida. Remova ou masque dados pessoais, URLs privadas, caminhos sensíveis e a chave de API.

> **Não tente “corrigir” o acervo diretamente:** se SQLite, JSON, PDF ou anexos parecerem corrompidos, preserve uma cópia do conjunto, interrompa gravações e acione o suporte. As fontes não fornecem comandos de reparo, esquema de banco nem procedimento manual de reimportação.

## 11. Runbook resumido

1. **Identifique a solução:** Automatizador ou Gerenciador; registre a versão.
2. **Proteja o acesso:** valide origem do instalador, dispositivo, pasta e custódia da API.
3. **Defina o escopo:** dia anterior/limpeza no Automatizador; completo/período/agendado no Gerenciador.
4. **Escolha o destino:** pasta dedicada e, no Gerenciador, SQLite ou JSON.
5. **Execute:** mantenha computador e aplicativo ativos até o fim.
6. **Valide:** atualidade, cobertura, conversa, anexos, pesquisa e evidências.
7. **Retenha:** copie, restrinja e descarte conforme política aprovada — não conforme suposição sobre o aplicativo.
8. **Restaure com controle:** somente no Gerenciador e com autorização; valide o novo ID na plataforma.

## 12. Fontes, lacunas e controle de versão

- **Manual Automatizador de backups / Backup Manager** — atualizado em 27/01/2025; base para instalação, atualização, autenticação, dois escopos automáticos, consulta/exportação e desinstalação.
- **Manual de Uso. Gerenciador de Backups** — base para URL e API global, SQLite/JSON, backup completo/por período/agendado, dashboard, consulta offline, restauração e troubleshooting.
- **Manual de Uso oficial da plataforma** — consultado integralmente; contextualiza API, administração e a necessidade genérica de backup antes de operações com risco de perda, mas não acrescenta um fluxo específico desses aplicativos.

> **Lacunas documentais:** não foram especificados política de retenção, criptografia nativa, rotação, logs técnicos, checksum, garantia de consistência, compatibilidade entre versões/formatos, RPO/RTO, deduplicação, reversão da restauração ou backup completo da configuração da instância. Confirme esses pontos com o fornecedor antes de assumir compromissos de continuidade ou compliance.

---

# Mural de Novidades (comunicados)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/mural-de-novidades.html*

**Resumo.** O mural onde a instância publica avisos para a própria equipe — mudança de procedimento, manutenção programada, novo horário — e, quando o comunicado é público, também para quem conversa pelo Web Chat. Este capítulo mostra como cada aviso é montado, por quanto tempo fica no ar, quem o recebe e como o leitor o encontra dentro do sistema.

## 1. Para que serve

O mural de novidades é um caderno de recados com prazo de validade. Em vez de mandar a mesma orientação por chat interno para trinta pessoas, você publica uma vez, escolhe os perfis que devem ver e define até quando o aviso continua aparecendo. Quem ainda não leu vê um contador no ícone de jornal da barra superior; quem abre o comunicado passa a vê-lo como lido.

Cada novidade tem um dos dois tipos abaixo, e a diferença é de alcance, não de formato:

| Tipo | Quem vê | Uso típico |
|---|---|---|
| Pública | A equipe marcada em Exibir para e as filas de Web Chat. A tela avisa que o conteúdo público fica em cache por até 6 horas, então uma publicação nova pode demorar esse tempo para aparecer nos atendimentos do Web Chat. | Aviso de recesso, mudança de horário de atendimento, comunicado sobre instabilidade — informação que o visitante do site também pode ler. |
| Interna | Somente a equipe marcada em Exibir para. Não é distribuída para as filas de Web Chat. | Procedimento interno, meta do mês, reforço de script de atendimento, senha de campanha. |

## 2. Quando usar

O mural funciona bem para o que vale mais de uma leitura e perde valor rápido. Os cenários abaixo são os que mais aparecem na operação:

| Cenário | O que o operador faz | O que o sistema faz |
|---|---|---|
| Manutenção programada do ERP | Publica uma novidade interna com data de início e fim iguais à janela da manutenção. | O aviso aparece para os perfis escolhidos durante a janela e sai sozinho depois, sem precisar apagar nada. |
| Novo procedimento de cancelamento | Publica uma novidade interna com o passo a passo no corpo, sem data final. | Fica no mural até ser substituída ou apagada; o popup no login garante que ninguém entre no turno sem ver. |
| Aviso de feriado para o visitante | Publica uma novidade pública, com o texto que o cliente deve ler, e marca Exibir para todos os perfis. | Além de aparecer para a equipe, o conteúdo entra na distribuição das filas de Web Chat dentro da janela de cache de 6 horas. |
| Reforço de qualidade para um turno | Publica uma novidade interna visível só para agentes, com validade de um dia. | Supervisores e administradores não recebem o aviso; ele desaparece no fim do dia. |

## 3. A tela

O cadastro fica em **Configurações › Novidades** (rota `/base/config/newslist`). A tela abre com o aviso do cache de 6 horas, o botão *Adicionar* e a grade dos comunicados já cadastrados.

*Figura: A grade mostra o essencial para decidir o que ainda está valendo: o *Tipo* separa público de interno e a coluna *Válida* indica se o comunicado está dentro da janela de exibição. Nesta imagem o título e o criador de cada linha estão ocultos; as demais colunas são exatamente as da tela.*

| Coluna | O que mostra |
|---|---|
| ID | Número do comunicado, usado nas chamadas de API. |
| Título | O título curto que aparece na lista do leitor e no topo do comunicado aberto. |
| Criador | Quem publicou, com a foto de perfil. Quando o comunicado vem de fora da instância, o autor não é exibido ao leitor. |
| Tipo | Pública ou Interna. |
| Avaliação | A nota registrada no comunicado (campos `rating` e `votes` no registro). Aparece como `-` enquanto ninguém avaliou. |
| Válida | Situação da janela de validade: comunicados com a janela vencida aparecem fora do ar, mesmo continuando na grade. |
| Funções | Três ações por linha: Pré-visualizar, Editar texto e Excluir texto. |

## 4. Montar um comunicado

O botão *Adicionar* abre o formulário *Novidade*. A ordem dos campos segue a leitura que o leitor fará depois: imagem, título, tipo, janela de validade, público, popup, subtítulo, palavras-chave, etiquetas e corpo.

*Figura: O campo de imagem já traz a medida recomendada — 1200×400 px, proporção 3:1 — porque ela é exibida como capa no topo do comunicado. O corpo do texto fica no editor aberto por *Editar HTML*; os demais campos são metadados de exibição e busca.*

| Campo | Para que serve | Campo no registro |
|---|---|---|
| Link da Imagem Principal | Capa do comunicado. Medida ideal 1200×400 px (3:1). Sem imagem, o comunicado abre só com texto. | `mainimage` |
| Título | Chamada curta. Na lista do leitor ele é truncado com reticências quando passa da largura da coluna, então vale manter em poucas palavras. | `title` |
| Tipo | Pública (equipe e filas de Web Chat) ou Interna (só equipe). | `type` — 0 pública, 1 interna |
| Válido a partir | Data a partir da qual o comunicado pode ser exibido. É a mesma data que o comunicado aberto exibe como Publicado em. | `validafter` |
| Válido até | Data até a qual ele deve ser exibido. É o fim da janela de validade do comunicado. | `validuntil` |
| Exibir para | Três caixas independentes: Admins, Supervisores, Agentes. Marcar mais de uma vale para todos os perfis marcados. | `showadmins`, `showsupervisors`, `showagents` |
| Exibir popup no login | Abre o comunicado automaticamente na entrada do usuário, desde que ele ainda não o tenha lido. | `popuponlogin` |
| Subtítulo | Linha de apoio exibida abaixo do título, na lista e no comunicado. | `description` |
| Palavras-chave | Termos livres para busca e classificação do comunicado. | `keywords` |
| Etiquetas | Etiquetas já cadastradas na instância, exibidas como chips coloridos no comunicado. | `tags` |
| Editar HTML | Abre o editor do corpo do comunicado, com formatação de texto, tamanho, fonte e títulos. | `content` |

### Passo a passo

1. Abra **Configurações › Novidades** e clique em *Adicionar*.
2. Cole o link da imagem de capa (1200×400 px) ou deixe em branco.
3. Escreva o *Título* e escolha o *Tipo*.
4. Preencha *Válido a partir* e *Válido até* conforme o prazo do aviso: é essa janela que decide quando ele entra e quando sai do mural.
5. Marque em *Exibir para* os perfis que precisam ler. Marque *Exibir popup no login* apenas quando for obrigatório ler antes de começar o turno.
6. Preencha o *Subtítulo*, as *Palavras-chave* e as *Etiquetas* que ajudem a reencontrar o comunicado depois.
7. Clique em *Editar HTML* e escreva o corpo do aviso.
8. Use *Pré-visualizar*, na grade, para conferir como o comunicado será lido antes de divulgar.

> **Um comunicado por assunto.** É tentador juntar manutenção, meta e mudança de script em um único aviso. Como a validade é do comunicado inteiro, o aviso que vence leva junto os assuntos que ainda estavam valendo. Separe por tema e por prazo.

## 5. Como o leitor recebe

Do lado de quem lê, o caminho é sempre o mesmo, independentemente do perfil:

1. Na entrada, o sistema carrega os comunicados destinados àquele usuário e conta quantos ainda não foram lidos.
2. O ícone de jornal da barra superior ganha um contador com esse número. Sem comunicado pendente, o contador fica neutro, em zero.
3. Se algum comunicado não lido estiver marcado para *Exibir popup no login*, o mais recente deles abre sozinho. Sem essa marcação, o aviso espera o usuário clicar no ícone.
4. Dentro do mural, os não lidos aparecem primeiro; entre os não lidos, vale a data mais recente.
5. Ao abrir um comunicado, o conteúdo é carregado e ele é marcado como lido — o contador cai na mesma hora.

O comunicado aberto mostra, nesta ordem: imagem de capa (quando houver), título, autor, data (*Publicado em*), subtítulo, etiquetas e o corpo. Autor e etiquetas são omitidos quando o comunicado vem de fora da instância; nesse caso ele aparece apenas com o conteúdo e a data.

## 6. Acesso por API

O mural é servido pela API REST da própria instância, com o mesmo token JWT do login. As chamadas abaixo são as que a interface usa para exibir o mural ao usuário:

| Chamada | O que devolve |
|---|---|
| `GET /news/getMyNews` | Lista dos comunicados destinados ao usuário autenticado, com a marca de já lido. |
| `POST /news/getContent` `{"id": 12}` | Corpo em HTML do comunicado indicado. |
| `POST /news/markAsSeen` `{"id": 12}` | Marca o comunicado como lido para aquele usuário. |
| `GET /news/getAllNews` | Todos os comunicados da instância, com o registro completo — é a visão que alimenta a grade de cadastro. |

O registro completo de um comunicado tem os campos abaixo. Vale conhecer os que não aparecem no formulário porque eles explicam o comportamento de leitura:

| Campo | Conteúdo |
|---|---|
| `id`, `uuid` | Identificador numérico e identificador estável do comunicado. |
| `title`, `description`, `content` | Título, subtítulo e corpo em HTML. `mjml` aparece quando o corpo foi montado como e-mail. |
| `type` | 0 para pública, 1 para interna. |
| `validafter`, `validuntil`, `valid` | Janela de exibição e o indicador de vigência calculado a partir dela. |
| `showadmins`, `showsupervisors`, `showagents` | Público-alvo por perfil. |
| `popuponlogin` | 1 quando o comunicado abre sozinho no login. |
| `seenby` | Lista dos identificadores de usuário que já leram. |
| `rating`, `votes` | Nota e quantidade de avaliações registradas. |
| `queues`, `tags`, `keywords` | Filas associadas, etiquetas e palavras-chave. |
| `writtenby`, `writtenbyname` | Autor do comunicado. |
| `fromremote` | 1 quando o comunicado não foi escrito na instância. Nesse caso o leitor não vê autor nem etiquetas. |
| `version`, `createdAt`, `updatedAt` | Controle de alteração do registro. |

## 7. Exemplo completo

Cenário: a instância vai ficar sem o ERP no sábado, das 8h ao meio-dia, e o atendimento passa a registrar pedidos no formulário de contingência. O aviso precisa aparecer para agentes e supervisores na sexta e sair do ar no sábado à tarde.

1. **Monte o registro.** Tipo interna, título curto, janela de validade na sexta de manhã até sábado ao meio-dia, público restrito a supervisores e agentes, popup ligado — o turno começa sem o ERP e ninguém pode entrar sem saber.
2. **Escreva o corpo no editor HTML.** Um parágrafo com a janela de indisponibilidade e um passo a passo numerado do formulário de contingência.
3. **Pré-visualize.** Confira se a imagem de capa carrega e se o texto cabe nas primeiras linhas, que é o que o leitor vê antes de rolar.
4. **Publique e confira pelo lado do leitor.** Entre com um usuário agente da instância: o contador do ícone de jornal deve subir, o popup deve abrir e, depois de fechar, o contador deve voltar a zero.
5. **Confira a saída automática.** Depois da janela, o comunicado continua na grade de cadastro, mas deixa de ser entregue — é assim que se evita apagar histórico.

O registro equivalente, como a API o devolve:

```
{
  "id": 18,
  "uuid": "3f0c9d21-5b7e-4a1c-9e42-0b8d6a4412aa",
  "title": "ERP indisponível no sábado",
  "description": "Das 8h ao meio-dia, pedidos pelo formulário de contingência.",
  "content": "<p>O ERP fica fora do ar no sábado, das 8h ao meio-dia.</p>\n<ol>\n  <li>Abra o formulário de contingência no menu Pedidos.</li>\n  <li>Preencha cliente, itens e forma de pagamento.</li>\n  <li>Marque <strong>pedido manual</strong> e envie.</li>\n</ol>\n<p>A importação para o ERP acontece na segunda, automaticamente.</p>",
  "type": 1,
  "validafter": "2026-11-27T11:00:00.000Z",
  "validuntil": "2026-11-28T15:00:00.000Z",
  "valid": 1,
  "showsupervisors": 1,
  "showadmins": 0,
  "showagents": 1,
  "popuponlogin": 1,
  "keywords": ["erp", "contingência", "sábado"],
  "tags": [4],
  "queues": [],
  "rating": 0,
  "votes": 0,
  "seenby": "",
  "writtenby": 513,
  "writtenbyname": "Coordenação",
  "fromremote": 0,
  "version": 1
}
```

Depois de publicado, cada usuário do público-alvo resolve a leitura em três chamadas: `GET /news/getMyNews` devolve o item com `seenby` vazio, `POST /news/getContent` com `{"id": 18}` devolve o HTML exibido e `POST /news/markAsSeen` com o mesmo id encerra a pendência daquele usuário.

## 8. Armadilhas

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| Publiquei e ninguém viu. | Janela de validade vencida, público-alvo sem o perfil certo, ou o comunicado é público e ainda está dentro das 6 horas de cache do Web Chat. | Confira a coluna Válida, revise as três caixas de Exibir para e, para o Web Chat, aguarde a janela de cache. |
| O popup abriu para um agente e para outro não. | O popup só dispara para comunicado não lido. Quem já leu não recebe de novo, e quem não está no público-alvo nunca recebe. | Verifique `seenby` no registro e as caixas de perfil. |
| O título aparece cortado na lista do leitor. | A lista do mural trunca títulos longos com reticências. | Encurte o título e leve o detalhe para o subtítulo ou para o corpo. |
| Apaguei o comunicado e o aviso continua no Web Chat. | O conteúdo público já distribuído segue a janela de cache de 6 horas informada na própria tela. | Considere o prazo ao publicar algo que possa precisar de correção urgente; para correções, publique um aviso novo. |
| O comunicado aparece sem autor e sem etiquetas. | É um comunicado vindo de fora da instância ( `fromremote` ). | Comportamento esperado: só título, data, subtítulo e corpo são exibidos. |

## 9. Checklist antes de divulgar

> - O tipo está correto — o texto pode ser lido por cliente? Se sim, pública; se não, interna.
> - A janela de validade cobre exatamente o período do aviso e não deixa um aviso vencido no ar.
> - As três caixas de *Exibir para* estão coerentes com quem precisa agir.
> - O popup está ligado só quando a leitura é obrigatória.
> - Título curto, subtítulo informativo e imagem em 1200×400 px.
> - O corpo foi conferido pelo *Pré-visualizar*, incluindo a primeira dobra.

## Perguntas frequentes

### Qual a diferença entre novidade pública e interna?

Pública é entregue para a equipe marcada e também entra nas filas de Web Chat, com o cache de 6 horas avisado na tela. Interna fica restrita à equipe. Nos dois casos a marcação de perfis em *Exibir para* continua valendo — uma novidade pública pode, por exemplo, ser exibida apenas para supervisores.

### Como sei se o comunicado está no ar?

Pela coluna *Válida*, na grade, e pelo campo `valid` no registro devolvido pela API. Comunicados fora da janela continuam cadastrados, mas não são entregues.

### Consigo apontar o comunicado para uma equipe ou fila específica?

Pelo formulário, o recorte é por perfil de usuário: administradores, supervisores e agentes. O registro também guarda as filas associadas ao comunicado, usadas na distribuição do conteúdo público.

### O leitor pode avaliar o comunicado?

O registro tem nota e contagem de avaliações, exibidas na coluna *Avaliação*, que aparece como `-` enquanto não houver nenhuma. Um comunicado sem avaliação é o normal em murais internos.

### Apagar o comunicado remove o histórico de leitura?

Sim. O registro e a lista de quem leu vão junto, porque a marcação de leitura pertence ao próprio comunicado. Se a intenção é só tirar o aviso do ar, prefira encerrar a validade em vez de apagar.

### O que acontece se dois comunicados estiverem marcados para popup no login?

Só o mais recente abre automaticamente. Os outros ficam pendentes no mural, com o contador aceso, até serem abertos.

---

# Novidades da Versão 14.2

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/novidades-14-2.html*

**Resumo.** O que muda na versão **14.2** em relação à linha 14.1.x documentada nos capítulos de IA, Canais e Carrinho Sincronizado.

> **Escopo deste capítulo:** reúne o que a versão 14.2 alterou em relação à linha 14.1.x. Os pontos marcados como *conferir no ambiente* dependem de recursos licenciados e devem ser validados antes da implantação.

## 1. Como identificar a versão instalada

A versão do sistema aparece em dois pontos, ambos de leitura imediata:

- **Rodapé da tela de login** — exibe `Versão v14.2.0` antes mesmo de autenticar.
- **Configurações → Geral → Licenciamento** — mostra **Versão servidor** e **Versão visão** lado a lado (as duas em `14.2.0` nesta instância), além de *Licença*, número de *Agentes* e de *Sup/Adms*, e os botões **Atualizar licença**, **Apagar caches locais**, **Reiniciar servidor** e **Reiniciar servidor e invalidar sessões**.

*Figura: Tela de acesso: a versão do sistema já aparece no rodapé, antes do login.*

*Figura: Configurações → Geral: aba Licenciamento com “Versão servidor” e “Versão visão”.*

A aba **Geral** traz ainda abas irmãs *Segurança*, *Backup e Limpeza*, *IA*, *Telefonia* e *Webhooks Gerais*. Em **Configuração Geral** estão Tamanho máximo para arquivos (KB), Filas/Arquivos de notificação e de automações de contato, País, Idioma, Fuso horário (com botão *Salvar fuso horário*) e as opções *Desabilitar citações*, *Reduzir qualidade das imagens enviadas* e *Bloquear criar contatos com mesmo número*. Ao final aparecem a integração **BigQuery** (Auth Key, ProjectID, Dataset, estado/última sincronização) e a lista de **Extensões bloqueadas** (`.exe`, `.vbs`, `.bat`, `.js`, `.ps1` e outros). 2. Filas e canais de atendimento

O diálogo **Adicionar nova fila** pede apenas **Nome da fila** e **Tipo**. O tipo é **imutável após a criação** — para trocar de canal é preciso criar outra fila.

*Figura: Lista de Filas (telefones de WhatsApp borrados). Colunas: Fila, Número WA, Nome, Número, Tipo, Servidor, Última modificação e Funções.*

*Figura: Diálogo “Adicionar nova fila”: o seletor Tipo aberto, com os canais oferecidos nesta instância.*

### 2.1 Tipos oferecidos na interface

Nesta instância (v14.2.0), o seletor **Tipo** lista os canais abaixo, nesta ordem — são exatamente os rótulos exibidos:

| Rótulo exibido | Observação |
|---|---|
| WA Cloud API | Canal oficial WhatsApp (selecionado por padrão no diálogo). |
| Telefonia (URA) | Telefonia com URA. |
| WAMD 2 | Conexão não oficial. |
| WAMD 3 BETA | Conexão não oficial, marcada como BETA. |
| Web Chat | App Web / WebChat. |
| IG Messenger | Instagram Messenger. |
| FB Messenger | Facebook Messenger. |
| E-mail BETA | Canal de e-mail. |
| Telegram | Telegram. |
| WA Cloud API (Dev App) | Cloud API via Dev App. |
| WA Dialog 360 BETA | Provedor Dialog 360. |
| WA Smarte BETA | Provedor Smarte. |
| WA Gupshup BETA | Provedor Gupshup. |
| Integrações BETA | Fila de integração genérica. |
| Integrações 2 BETA | Segunda variante de integração. |
| Telefonia (Fila de atendimento) | Telefonia sem URA (fila de voz convencional). |

### 2.2 Novos tipos de canal na API — atenção à divergência com a interface

O schema da ferramenta `queues_create` (MCP) aceita, além dos anteriores, quatro tipos de canal de marketplace:

| Tipo | Canal | Regras descritas na própria API |
|---|---|---|
| `28` | TikTok Business Messaging | Nestes quatro canais: (a) apenas TEXTO puro — sem mídia, botões, listas, catálogo ou carrinho; (b) Mercado Livre e TikTok Business Messaging não permitem iniciar conversa, só responder quem escreveu primeiro; (c) a autorização OAuth da conta é feita somente pelo painel, na tela da fila — criar a fila pela API não a deixa conectada. |
| `29` | OLX |  |
| `30` | Mercado Livre (perguntas dos anúncios e pós-venda) |  |
| `31` | TikTok Shop |  |

> **Divergência verificada — não escreva isso na interface ainda:** o schema da API descreve os tipos 28–31, mas o diálogo **Adicionar nova fila** desta instância (v14.2.0) **não oferece** TikTok, OLX nem Mercado Livre na lista de tipos (ver seção 2.1). Ou seja: o canal existe hoje para a *API de configuração*, mas não está exposto na criação de fila pela tela. Antes de documentar esses canais como disponíveis para o usuário, confirme a liberação na instância (pode depender de versão/plano).

A mesma descrição registra uma **renumeração de canais**: os tipos `6` e `7` **deixaram de ser** OLX e Mercado Livre — as filas desses canais passaram para `29` e `30`. Os valores 6 e 7 **não servem para fila nova**. Atendimentos antigos de OLX/Mercado Livre permanecem registrados com 6 e 7 no histórico.

### 2.3 Outros tipos citados na API

Para referência de integração, a descrição de `queues_create` também define: `0` = Telefonia/Voz convencional (segura o cliente em espera e entrega a um atendente); `22` = Telefonia com URA; `26` = WebChat V2 (o App Web moderno); `27` = Telegram unificado (conta do Telegram por QR + bot na mesma fila). Os tipos `3` (Telegram) e `11` (Telegram Bot) foram **descontinuados**: a criação é recusada; filas já existentes seguem funcionando. O **Carrinho sincronizado** vale no tipo 26, nas filas com Catálogo sincronizado local — Facebook (2), Telegram (3/11/27), WhatsApp MD (5), WhatsApp Cloud API (10/21), Instagram (12) e Genérica 2 (24) — e nas duas de telefonia (0 e 22).

Campos de criação aceitos por `queues_create`: `name`, `type`, `number`, `ivrid`, `maxchatsperagent`, `distributionstrategy`, `fk_businesshours_config` e `advanced`.

## 3. Horários de Atendimento

O módulo **Horários de Atendimento** ganhou uma família completa de ferramentas MCP (leitura e escrita), o que o torna automatizável: `businesshours_list/get/create/update/delete`, `businesshours_check`, `businesshours_special_dates_*` e `businesshours_holidays_*`.

*Figura: Horários de Atendimento: ID, Nome, Descrição, Ativo e Funções (editar, excluir, agenda, teste, remover).*

Regras de decisão descritas pela própria plataforma:

1. **Prioridade:** data especial > feriado global > horário semanal.
2. **Catálogo de feriados é global:** vale para todas as tabelas de horário.
3. **Exceções por data** são por tabela e têm prioridade sobre feriado e sobre o horário semanal.
4. **Tabela sem `holidayConfig`** fica **FECHADA** em todo feriado global.
5. **Dia da semana ausente** em `weeklySchedules` é considerado **FECHADO**.

A tabela de horários é referenciada por filas de atendimento e de telefonia, por usuários, por motivos de ticket e pelo acompanhamento de assistentes.

## 4. Feriados

*Figura: Feriados: ID, Nome, Data, Tipo, Recorrência, Ativo e Funções; botões Importar, Exportar e Adicionar.*

A tela de **Feriados** permite **Importar** e **Exportar** o calendário, além de **Adicionar** e remover registros. Cada registro tem Nome, Data, Tipo (ex.: *Nacional*), Recorrência e o interruptor Ativo. Como o catálogo é global (seção 3), um feriado ativo aqui afeta todas as tabelas de horário que não tenham tratamento próprio para a data.

## 5. Fluxo de Automação e URA

A página de automações aparece como **Fluxo de Automação e URA**, com contadores por categoria no topo (nesta instância: *URA* e *Automação*) e os botões **Importar**, **Importar debug** e **Adicionar**.

*Figura: Fluxo de Automação e URA: cada fluxo é classificado como *URA* ou *Automação* e mostra suas capacidades por coluna.*

Colunas da lista: ID, Tipo (URA / Automação), Nome, Contatos, Atendimentos, Mensagens, Oportunidades, Tarefas, Execuções e Última modificação. As colunas de capacidade aparecem com **marca de conferido** quando o fluxo usa aquele recurso, e **traço** quando não usa — útil para auditar rapidamente o que cada fluxo faz.

O módulo passou a ter **versionamento** via API: `automations_list_revisions`, `automations_get_revision`, `automations_diff_revisions` e `automations_restore_revision`. Cada gravação que **muda** o fluxo gera uma versão; são guardadas as **10 versões mais recentes** por fluxo; restaurar é uma gravação nova (portanto desfazível) e devolve também as credenciais do momento; fluxos bloqueados são recusados. Esse histórico é acessível pela API — é o que sustenta o ícone de agenda na coluna Funções e o botão de teste/validação.

> **Na prática:** com o versionamento, uma URA em produção pode ser comparada e revertida sem depender de cópia manual. Trate o *diff* como revisão obrigatória antes de restaurar.

## 6. Assistentes de IA

O editor de assistente (**Editor do assistente**) organiza a configuração em abas: *Geral*, *Conhecimento*, *Procedimentos*, *Funções*, *Conectores*, *MCP*, *Avançado*, *Debug* e *Testar*.

*Figura: Editor do assistente: abas de configuração e o bloco “Perfil público” (foto, assinatura, modelo de IA e contexto inicial).*

Na aba **Geral** observam-se, entre outros: *Iniciar conversa proativamente*; as opções de processamento de arquivos (PDF, áudio, vídeo, imagem); *Somente copiloto*, *Permitir envio de mensagens em nome do agente*, *Somente URA*, *Permitir uso de botões*, *Enviar eventos de processamento*, *Mostrar “digitando...” ao cliente* e *Considerar mensagens recebidas durante as consultas*; automação de pré e pós-processamento; e o bloco **Resultado** (resultado ao transferir / ao encerrar, para relatórios e análise de desempenho).

### 6.1 Acompanhamento automático ligado a horário

O acompanhamento automático (já descrito no capítulo de IA) passou a aceitar vínculo com **tabela de Horário de Atendimento** e passou a ter controle de janela. Os campos novos na configuração do assistente:

| Campo | O que faz |
|---|---|
| `businesshours` (por acompanhamento) | Vincula cada retomada a uma tabela de horário; fora da janela o acompanhamento é adiado ou descartado. |
| `turnfollowupoutside` | Fora da janela: `1` adia o acompanhamento; `0` descarta aquele acompanhamento. |
| `turnfollowupshift` | Ao adiar: mantém o horário, desloca a cadência ou cancela os acompanhamentos seguintes. |
| `turnfollowupwindow` | Validade da sequência (0–168 h; padrão 23 h) contada desde a última mensagem do cliente. Excedida, todos os acompanhamentos pendentes são cancelados. |

> **Armadilha documentada pela própria plataforma:** um *delay* maior ou igual a `turnfollowupwindow` × 3600 **nunca dispara** — e ainda cancela os acompanhamentos pendentes. Com o padrão de 23 h, delays entre 82.800 e 86.400 s são “letra morta”. Ajuste a janela antes de configurar delays longos.

A orientação de retomada passou a aceitar **variáveis** (por exemplo `{{contactName}}`, `{{clientNumber}}`), resolvidas no instante de cada disparo.

### 6.2 Geração de áudio (TTS)

A ferramenta de arquivos `files_generate_speech` gera áudio a partir de texto (OpenAI, Google AI Studio ou OpenRouter). O arquivo nasce na instância (`fileId`, `mimetype`, `downloadPath`) e, com `saveToGallery=true`, passa a ser item da **galeria** — nesse caso o campo `title` é obrigatório. Complementa o elemento “Gerar áudio com IA” das automações (que exige chave OpenAI) com a via de API e o salvamento em galeria.

## 7. Catálogo de Produtos

*Figura: Catálogo de Produtos: abas *Produtos* e *Grupos*, botões Importar/Adicionar e a coluna Cód. Int. que liga o produto à sua alternativa.*

A lista de produtos expõe as colunas ID, Foto, Nome, Descrição, **Cód. Int.**, **GTIN**, Valor, **Valor Rec.** (valor recomendado) e Estado (ex.: *Disponível*). Há um aviso de cache no topo: *“Alterações em produtos não aparecem imediatamente para os clientes; por causa do cache de distribuição, elas podem levar até 20 minutos para surtir efeito público.”*

Dois itens novos fecham o ciclo com o Carrinho Sincronizado e a expansão de alternativas do assistente:

- **Anexos ao produto por feed/CSV/XML:** o feed de importação passou a poder trazer também os arquivos do produto, e não só os campos.
- **“Não exibir preços no catálogo”:** campo da fila ( `localcataloghideprices`, padrão desligado). Só vale com Catálogo sincronizado **LOCAL** ativo; a vitrine, o carrinho e as mensagens de produto saem sem preço, mas o painel do atendente/supervisor continua mostrando o preço.

O **Cód. Int.** (código interno) é o vínculo usado pelo recurso *Expandir alternativas* do assistente: quando um produto não está disponível, o assistente identifica a alternativa correta por esse vínculo. Sem o vínculo cadastrado, a expansão não tem como escolher a alternativa certa.

## 8. Campanhas

A tela **Campanhas** (BETA) lista ID, Nome, Tipo (ex.: *Marketing*), Template, Fila, Msgs, Teste, Estado (ex.: *Enviado*) e Data, com as funções iniciar/gerenciar/exportar/remover. A API de campanhas ganhou o campo `hourlylimit`: um limite de disparos por **janela deslizante de 60 minutos** (0 ou ausente = sem limite), para não sobrecarregar a entrada de atendimentos.

## 9. Método e incertezas

- **Onde conferir:** Configurações → Geral, Filas, Horários de Atendimento, Feriados, Fluxo de Automação e URA, Assistentes, Catálogo e Campanhas. As mesmas opções estão expostas no catálogo de ferramentas do sistema ( `queues_create`, `businesshours_*`, `assistants_update`, `campaigns_create`, entre outras).
- **Modo somente leitura:** nenhuma configuração foi criada, alterada ou removida. Formulários foram abertos apenas para leitura e fechados sem salvar.
- **Incertezas assumidas:** (1) a presença dos tipos de canal 28–31 no schema da API sem oferta correspondente na tela de criação de fila (seção 2.2); (2) os parâmetros exatos de tempo/lote do delay e agregação de mensagens em filas Cloud API (v14.1.10) não são detalhados pela plataforma; (3) os nomes dos campos de API seguem a documentação do MCP e podem variar de rótulo na tela.
- **Privacidade:** nas capturas de tela com números de WhatsApp, a coluna foi borrada antes de entrar neste capítulo.

---

# Novidades das Versões 14.3 e 14.4

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/novidades-14-4.html*

**Resumo.** O que as linhas **14.3** e **14.4** acrescentaram ao produto: autorar e instalar webapps, convidados no atendimento, campos próprios do catálogo, o banco SQLite da instância, tabelas de preço, identidade do WebChat e o assistente dentro de grupos.

## 1. Como saber a versão da instância

A versão aparece em dois lugares, os dois de leitura imediata:

- **Rodapé da tela de login** — mostra a versão antes mesmo de autenticar.
- **Configurações › Geral › Licenciamento** — traz *Versão servidor* e *Versão visão* lado a lado, além da licença e da quantidade de agentes.

| Versão | Build | O que entrou |
|---|---|---|
| `14.3.0` | `140300` | Instalação de webapps pela API e o elemento de fluxo que entrega o link do webapp. |
| `14.3.1` | `140301` | Ajustes internos, sem recurso novo de tela ou de API. |
| `14.3.2` | `140302` | Convidados no atendimento e envio de mensagem a grupo do WhatsApp. |
| `14.3.3` | `140303` | Campos adicionais de produto e o elemento que gerencia o catálogo. Na mesma versão, o editor de webapps passou a existir na API. |
| `14.4.1` | `140401` | Datastore, tabelas de preço, identidade do WebChat V2, grupos de WhatsApp/Telegram e relatórios com fonte SQLite. |
| `14.4.2` | `140402` | Mesma superfície de API da 14.4.1; depois dela chegaram as etapas por resposta do assistente. |

> **A versão exibida não é o único indicador de recurso disponível.** Parte dos recursos é liberada no servidor sem trocar a build da tela — foi o caso do editor de webapps, que apareceu na API enquanto a instância continuava em 14.3.3. Ao conferir se um recurso existe, verifique a tela ou a ferramenta, não apenas o número da versão.

## 2. Webapps: autorar e instalar

Webapp é a página do parceiro que o cliente abre por um botão dentro do atendimento. A linha 14.3 separou as duas pontas do ciclo:

- **Instalar** (14.3.0): sondar o manifesto, instalar, habilitar e desabilitar, atualizar, revogar chaves e remover. Quem instala é a instância que vai usar o webapp.
- **Autorar** (14.3.3, liberado depois): criar o webapp, gravar arquivos, salvar e validar o manifesto, publicar versões e mover os ponteiros de produção e desenvolvimento.

São permissões diferentes de propósito: a instância cliente escolhe o que instalar, mas não publica versão de webapp de terceiro. O cadastro do editor também depende de um recurso ligado na instância (`enableWebappsEditor`), separado do que libera o uso do webapp no atendimento.

*Figura: O editor de webapps: arquivos da versão à esquerda, código no centro e, no alto, as ações *Manifest*, *Verificar*, *Prévia*, *Documentação* e *Publicar*. Ao lado do nome ficam a versão e o estado do rascunho.*

O caminho completo, do manifesto à instalação, está em Webapps (editor e instalação).

## 3. Convidados no atendimento e mensagem a grupo

A 14.3.2 trouxe três elementos de fluxo que aparecem juntos com frequência: dois para colocar outras pessoas dentro de um atendimento e um para falar com um grupo inteiro.

| Elemento | Tipo | Para que serve | Regras que mais aparecem |
|---|---|---|---|
| `addChatGuests` | `153` | Acrescenta convidados ao atendimento — um supervisor, um especialista, o vendedor da filial. | Exige atendente atribuído e atendimento fora de URA; só usuários do sistema; até 20 convidados; a lista volta nas variáveis `chat_guests_ids_list` e `chat_guests_count`. |
| `removeChatGuests` | `154` | Retira convidados, todos de uma vez ou por lista. | Ao devolver o atendimento para a fila ou para uma URA, os convidados saem automaticamente. |
| `sendWaGroupMessage` | `155` | Envia texto e/ou arquivo a um grupo do WhatsApp em nome do sistema, sem depender de atendimento. | Fila WAMD 2 ou 3 conectada, fila participando do grupo e, se o grupo só aceita administradores, a fila precisa ser administradora. Limite de 1 mensagem por segundo por fila. |

## 4. Campos próprios do catálogo

A 14.3.3 abriu o cadastro de produtos para campos que não existem de fábrica. O campo é criado uma vez, vale para todos os produtos da instância e circula por três caminhos: o formulário do painel, a coluna `extra_<chave>` da importação e o objeto `extradata` da API. O elemento `manageProducts` (`156`) grava esses valores em lote pelos fluxos.

Cada campo ainda decide o que o assistente de IA enxerga — aparecer na busca de produtos, aparecer na ficha ou só entrar na indexação semântica. São três chaves independentes, com tetos de 10 e 20 campos.

*Figura: Os contadores no topo da tela são o limite visível do recurso: 100 campos, 20 indexados e 10 na busca do assistente, por instância.*

Os oito tipos, os formatos aceitos, os códigos de recusa e o que a IA lê de cada campo estão em Campos Adicionais de Produto.

## 5. Datastore: o banco da instância

A 14.4.1 trouxe um banco SQLite exclusivo da instância, para guardar dado operacional que não cabe no cadastro: tabela de estoque por loja, fila de aprovação, histórico de consulta, parâmetro de cálculo.

- **Sete operações**: estado do banco, listar tabelas, descrever tabela, consultar (somente leitura), executar (escrita e DDL), gerar URL de download e testar o SQL de um relatório.
- **Dois elementos de fluxo**: `datastoreQuery` ( `158` ) para uma instrução com resultado, e `datastoreScript` ( `159` ) para um script inteiro dentro de uma transação.
- **Relatórios**: um elemento de relatório personalizado pode usar o banco como fonte, com o SQL testado antes de publicar.
- **Ciclo de vida**: existe teto de tamanho, manutenção automática e uma lixeira — desligar o recurso deixa o banco recuperável por até 120 h; religar restaura.

*Figura: A tela do Datastore: tabelas à esquerda, editor de consulta à direita e o aviso de que o banco nasce no primeiro `CREATE TABLE`. É por aqui que se confere o consumo antes de guardar mais dado.*

Modelagem, SQL aceito, transações, códigos de erro e o uso dentro do fluxo estão em Datastore (SQLite da instância).

## 6. Tabelas de preço

Antes da 14.4.1, preço diferente por canal exigia produto duplicado ou acordo fora do sistema. A tabela de preço resolve isso por produto: preço, preço promocional, disponibilidade, estoque e texto de oferta próprios, aplicados a um atendimento ou a uma oportunidade.

- **Cinco operações** de cadastro (listar, obter, criar, editar, excluir), com teto de 200 tabelas por instância.
- **Código imutável** ( `code` ) que dá nome às colunas da importação: `price_<code>`, `sale_price_<code>`, `availability_<code>`, `qty_<code>` e `offer_text_<code>`.
- **Política para produto sem linha** na tabela: herdar o cadastro geral ou ficar indisponível — a escolha é o campo `missingpolicy` e evita preço “sumindo” sem explicação.
- **Elemento `setPriceTable`** ( `157` ): aplica a tabela no meio do fluxo, inclusive a partir de uma variável.

*Figura: A tela abre na aba *Catálogo*, com o contador de tabelas contra o teto de 200 por instância. Sem nenhuma tabela, vale o preço geral do produto — e o código da tabela, quando criada, é o contrato com a importação e com a API.*

Cadastro, precedência e uso no carrinho estão em Tabelas de Preço.

## 7. Identidade do WebChat V2

No WebChat, o visitante é identificado por um código gerado pelo navegador. Quem conhece o código de outra pessoa poderia assumir o histórico dela. A 14.4.1 fechou essa brecha com duas provas de posse: o token de sessão entregue pelo widget e a assinatura do site, gerada com uma chave que nunca chega ao navegador.

| Operação | Para que serve |
|---|---|
| `webchat_identity_get` | Mostra o modo da instância, o modo estrito da fila e o efetivo, se há chave atual e anterior, o campo do contato usado no ativo e os contadores de conexão desde o último reinício. |
| `webchat_identity_set_strict` | Liga ou desliga a exigência de prova na fila. Vale na hora, sem reiniciar. |
| `webchat_identity_rotate_secret` | Gera a chave nova, devolvida uma única vez, e mantém a anterior aceita até o descarte — só duas valem ao mesmo tempo. |
| `webchat_identity_drop_previous_secret` | Descarta a chave anterior quando a rotação terminou. Página que ainda assina com ela deixa de provar a identidade. |
| `contacts_webchat_ids_list` / `_remove` | Lista e desfaz os vínculos de visitante ligados a um contato — útil quando um navegador compartilhado junta históricos diferentes. |

O caminho recomendado é medir antes de apertar: os contadores dizem quantas conexões já se identificam corretamente e por quê. Ligar o modo estrito com a integração sem assinatura derruba sessões antigas uma vez, de propósito.

Chaves, assinatura em cada linguagem e o critério de decisão estão em WebChat V2: Identidade do Visitante.

## 8. Grupos de WhatsApp e Telegram

A 14.4.1 levou os grupos para dentro da operação, com três operações por fila:

- **Listar** os grupos de que a fila participa, com identificadores, número de participantes, se a fila é administradora, se o grupo só aceita mensagem de administradores, se ainda participa e se dá para enviar agora.
- **Enviar mensagem** ao grupo em nome do sistema, com texto e/ou arquivo. A mensagem chega às pessoas reais do grupo e também aparece no Chat interno de quem tem acesso.
- **Associar um assistente de IA** ao grupo, com um identificador de chamada. O assistente só responde quando é citado ( `@identificador` ) ou quando respondem a uma mensagem dele, e a resposta cita quem perguntou.

Quem pode acionar o assistente é uma decisão separada: qualquer participante, só administradores do grupo e usuários do sistema, ou só usuários do sistema escrevendo pelo Chat interno. No nível mais aberto, todo participante passa a usar as ferramentas liberadas para aquele assistente — base de conhecimento, produtos, conectores e funções.

> Envio a grupo não pode ser desfeito. Vale conferir *pode enviar agora* antes de programar qualquer disparo, e lembrar do limite de uma mensagem por segundo por fila: sequência longa entra em espera e, com muita fila, é recusada por limite de taxa.

Os cenários, os três níveis de acionamento e o que não vale dentro de grupo estão em IA Básica e IA Avançada — seção 16.

## 9. Etapas por resposta do assistente

O assistente ganhou um ajuste que muda o comportamento em pedidos longos: quantas rodadas de ferramentas ele pode usar para preparar *uma* resposta. Cada rodada pode chamar várias ferramentas ao mesmo tempo, e a escrita da resposta também consome uma etapa.

- Valor `0` mantém o padrão do produto; valores explícitos vão de 5 a 40.
- Ao chegar à última etapa sem ter escrito ao cliente, o assistente responde com o que apurou — ou transfere/encerra com motivo —, sem novas consultas.
- Não vale para atendimento por voz, e o Controle remoto tem teto próprio.
- Vale a partir do turno seguinte ao salvamento, sem reiniciar nada.

O ajuste é útil quando o pedido exige várias consultas (lista com muitos itens, apuração em mais de um sistema). Cada etapa a mais pode custar mais e demorar mais — o capítulo de IA trata do equilíbrio em 10.1 Etapas por resposta.

## 10. O que conferir depois de atualizar

- **Extensões instaladas**: continuam apontando para o manifesto configurado; confira a versão que cada uma carregou.
- **Webapps**: os já instalados seguem na versão publicada no momento da instalação — versão nova exige atualizar o ponteiro e a instalação.
- **Fluxos que usam elementos novos**: um fluxo com convidados, grupo ou Datastore só roda em instância cuja versão tenha o elemento. Antes de importar um fluxo trazido de outra instância, confira se o destino já tem os elementos que ele usa.
- **Campos adicionais**: confira a cobertura ( `usage` ) depois de qualquer carga em lote; campo sem valor não aparece para o assistente.
- **Tabelas de preço**: confira a política para produto sem linha antes de aplicar a tabela a um atendimento real.
- **Datastore**: comece pelo estado do banco — consumo, última manutenção e existência de banco na lixeira.
- **Assistentes**: se aumentou as etapas por resposta, acompanhe custo e tempo no painel de desempenho.

## 11. O que esta página não cobre

O produto não publica um histórico de versões dentro da instância: o módulo de novidades é o mural de comunicados da própria empresa, não um changelog do fornecedor. Por isso esta página reúne o que as telas e a API passaram a expor em cada versão.

- Correções internas que não mudam tela, campo ou ferramenta não aparecem aqui.
- Recurso liberado por plano ou por licença pode existir na versão e não estar disponível na sua instância.
- Se a instância estiver em versão anterior, a tela descrita pode não existir — confira a seção 1 antes de seguir o passo a passo de um capítulo.

---

# Links de Compartilhamento (raw.githack)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/links-compartilhamento.html*

**Resumo.** Todos os endereços públicos do manual e dos materiais avulsos, organizados por assunto — para copiar e enviar a parceiros e clientes sem precisar procurar no histórico.

> **Como usar.** Os endereços abaixo são servidos pelo **raw.githack** diretamente do repositório do manual. O sufixo `/main/` traz sempre a versão mais recente (pode sofrer um pouco de cache do CDN). Para um link *estável*, troque `/main/` pelo identificador do commit desejado. Copie a URL exibida na coluna da direita e envie a quem precisar.

## Entregáveis e kits (para enviar a terceiros)

Materiais avulsos e instaláveis, prontos para compartilhar com parceiros e clientes:

| Material | Link público |
|---|---|
| Guia guiado — Criar sua primeira extensão (avulso, imagens embutidas) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/entrega/extensoes-explicacao.html` |
| Tutorial — Gerar documento a partir de um modelo (avulso, imagens embutidas) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/entrega/tutorial-modelo-documento.html` |
| Modelo.docx de exemplo (aviso com variáveis do atendimento) | `https://raw.githubusercontent.com/ivannhabilis/manual_atenderbem/main/entrega/exemplos/modelo-aviso-atendimento.docx` |
| Kit de extensão de exemplo (manifesto instalável) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/ext/kit-extensao-exemplo/manifest.json` |
| Extensão de exemplo — Assistente de Vendas ERP (manifesto instalável) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/ext/exemplo-vendas/manifest.json` |
| Estudo de caso — URA telefônica completa (avulso, arquivo único) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/entrega/estudo-caso-ura-clinica.html` |
| Fluxo de exemplo da URA — importar na tela de fluxo (.ivr) | `https://raw.githubusercontent.com/ivannhabilis/manual_atenderbem/main/automacoes/ura-clinica-sorriso.ivr` |
| Fluxo de exemplo da URA — linguagem de fluxo (.txt) | `https://raw.githubusercontent.com/ivannhabilis/manual_atenderbem/main/automacoes/ura-clinica-sorriso.txt` |
| Índice dos 57 fluxos de automação para importar | `https://raw.githubusercontent.com/ivannhabilis/manual_atenderbem/main/automacoes/INDICE.txt` |
| Manual em texto para ChatGPT / Codex — índice (llms.txt) | `https://raw.githubusercontent.com/ivannhabilis/manual_atenderbem/main/llms.txt` |
| Manual em texto para ChatGPT / Codex — arquivo único (llms-full.txt) | `https://raw.githubusercontent.com/ivannhabilis/manual_atenderbem/main/llms-full.txt` |
| Guia do repositório para agentes de IA (AGENTS.md) | `https://raw.githubusercontent.com/ivannhabilis/manual_atenderbem/main/AGENTS.md` |
| Como conectar o manual ao ChatGPT (instruções prontas) | `https://raw.githubusercontent.com/ivannhabilis/manual_atenderbem/main/llm/INSTRUCOES-CHATGPT.md` |

> **Download do.docx e dos.txt:** esses endereços usam o `raw.githubusercontent` (baixam o arquivo direto). Pelo raw.githack também funcionam, mas respondem com um redirecionamento antes de baixar.

> **Mudou de endereço?** a extensão de exemplo já foi publicada em uma pasta com outro nome; o caminho atual é `ext/exemplo-vendas/`. Links antigos daquele caminho não respondem mais.

## Operação

6 capítulo(s):

| Material | Link público |
|---|---|
| Dashboard e Indicadores | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/dashboard.html` |
| Agentes (Agent Dashboard) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/agentes.html` |
| Monitoramento de Produtividade | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/produtividade.html` |
| Tarefas (My tasks) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/tarefas.html` |
| Chat Interno | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/chat-interno.html` |
| Contatos e Empresas | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/contatos.html` |

## Vendas & CRM

6 capítulo(s):

| Material | Link público |
|---|---|
| CRM e Funil de Vendas | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/crm.html` |
| Carrinho Sincronizado com CRM | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/carrinho-sincronizado.html` |
| Tabelas de Preço | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/tabelas-de-preco.html` |
| Catálogo de Produtos | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/base/config/cataloglist/index.html` |
| Campos Adicionais de Produto | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/catalogo-campos-adicionais.html` |
| Documentos a partir de Modelo | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/documentos-a-partir-de-modelo.html` |

## Canais & WhatsApp

4 capítulo(s):

| Material | Link público |
|---|---|
| WhatsApp, Cloud API e Meta | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/canais-whatsapp-meta.html` |
| Uso e Custos da Conta WhatsApp (Meta) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/canais-whatsapp-uso-custos.html` |
| Campanhas de Disparo Ativo | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/campanhas.html` |
| WebChat V2: Identidade do Visitante | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/webchat-identidade.html` |

## IA & Automação

19 capítulo(s):

| Material | Link público |
|---|---|
| IA Básica e IA Avançada | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/ia.html` |
| Controle Remoto da Tela pelo Assistente | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/ia-controle-remoto.html` |
| Desempenho e Custos dos Assistentes | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/ia-assistentes-desempenho-custos.html` |
| Integrações e Automações | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/integracoes.html` |
| Automações e URA — Catálogo de Elementos | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-elementos.html` |
| Automações: Variáveis e Expressões | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-variaveis.html` |
| Automações: Exemplos Prontos | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-exemplos.html` |
| Automações: Mensagens e Conteúdo | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-mensagens.html` |
| Automações: Fluxo, Lógica e Gatilhos | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-fluxo-logica.html` |
| Automações: Atendimento e Fila | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-atendimento.html` |
| Automações: Contatos e Dados | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-contatos-dados.html` |
| Automações: CRM e Carrinho | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-crm-carrinho.html` |
| Automações: Catálogo e Pedidos | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-catalogo-pedidos.html` |
| Automações: Tickets | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-tickets.html` |
| Automações: IA e Assistentes | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-ia-assistentes.html` |
| Automações: Telefonia (voz) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-telefonia.html` |
| Automações: Pesquisas e WebChat | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-pesquisas-webchat.html` |
| Automações: Integrações e Webhooks | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-integracoes.html` |
| Automações: Tarefas e Administração | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/automacoes-admin.html` |

## Suporte & Qualidade

5 capítulo(s):

| Material | Link público |
|---|---|
| Tickets (Mesa de Ajuda) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/tickets.html` |
| FAQ — Tickets e Automações | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/tickets-faq.html` |
| Pesquisas e Satisfação | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/pesquisas.html` |
| Suporte Visual Remoto | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/suporte-visual-remoto.html` |
| Playbook de Suporte | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/suporte-operacional.html` |

## Telefonia (PABX)

12 capítulo(s):

| Material | Link público |
|---|---|
| PABX Fácil e Telefonia VoIP | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/pabx.html` |
| SimplePBX (Telefonia Simplificada) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/pabx-simplepbx.html` |
| URA telefônica: estudo de caso (clínica) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/pabx-ura-exemplo-clinica.html` |
| Troncos SIP | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/pabx-troncos.html` |
| Rotas de Entrada/Saída | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/pabx-rotas.html` |
| Ramais | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/pabx-ramais.html` |
| Filas de Telefonia | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/pabx-filas.html` |
| URAs e Áudios | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/pabx-ura-audios.html` |
| Horários de Funcionamento | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/pabx-horarios.html` |
| Custom & ARI | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/pabx-custom.html` |
| CDR e Auditoria | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/pabx-cdr-auditoria.html` |
| CLI e Troubleshooting | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/pabx-cli-troubleshooting.html` |

## Relatórios & Gestão

4 capítulo(s):

| Material | Link público |
|---|---|
| Relatórios | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/relatorios.html` |
| Relatórios Personalizados | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/relatorios-personalizados.html` |
| Relatórios: Cubos e Medidas | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/relatorios-cubos.html` |
| Datastore (SQLite da instância) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/datastore.html` |

## Configurações & Admin

12 capítulo(s):

| Material | Link público |
|---|---|
| Configurações | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/configuracoes.html` |
| Extensões (SDK) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/extensoes.html` |
| Extensões: Criar e Instalar | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/extensoes-criar-publicar-instalar.html` |
| Extensões: Bastidores do Projeto | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/extensoes-bastidores.html` |
| Extensões: Tour Guiado | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/extensoes-tour-guiado.html` |
| Webapps (editor e instalação) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/webapps.html` |
| Tour Guiado no Sistema (Planejamento) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/tour-guiado-planejamento.html` |
| Backups e Restauração | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/backups.html` |
| Mural de Novidades (Comunicados) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/mural-de-novidades.html` |
| Novidades da versão 14.2 | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/novidades-14-2.html` |
| Novidades das versões 14.3 e 14.4 | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/novidades-14-4.html` |
| Links de Compartilhamento | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/links-compartilhamento.html` |

## Base de Conhecimento

11 capítulo(s):

| Material | Link público |
|---|---|
| Base de Conhecimento (FAQ) | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/faq.html` |
| FAQ — Canais e Conexões | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/faq-canais-conexoes.html` |
| FAQ — WhatsApp Business | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/faq-whatsapp-business.html` |
| FAQ — IA e Assistentes | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/faq-ia-assistentes.html` |
| FAQ — Automação e URA | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/faq-automacao-fluxos.html` |
| FAQ — CRM e Contatos | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/faq-crm-contatos.html` |
| FAQ — Catálogo e Vendas | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/faq-catalogo-vendas.html` |
| FAQ — Tickets e SLA | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/faq-tickets.html` |
| FAQ — Relatórios e Métricas | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/faq-relatorios-metricas.html` |
| FAQ — Telefonia e PABX | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/faq-telefonia-pabx.html` |
| FAQ — Administração e Operação | `https://raw.githack.com/ivannhabilis/manual_atenderbem/main/faq-admin-operacao.html` |

---
