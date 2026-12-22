# Manual Omnichannel — Vendas & CRM

> Tema 2 de 9 do Manual Omnichannel (AtenderBem / Habilis). Texto extraído das páginas publicadas em https://ivannhabilis.github.io/manual_atenderbem/ (o HTML equivalente traz as capturas de tela; este arquivo traz o conteúdo escrito).
> Capítulos neste arquivo: 6. Cada capítulo é uma página do site com o mesmo nome.

## Capítulos

- CRM e Funil de Vendas — https://ivannhabilis.github.io/manual_atenderbem/crm.html
- Carrinho Sincronizado com CRM — https://ivannhabilis.github.io/manual_atenderbem/carrinho-sincronizado.html
- Tabelas de Preço — https://ivannhabilis.github.io/manual_atenderbem/tabelas-de-preco.html
- Catálogo de Produtos — https://ivannhabilis.github.io/manual_atenderbem/base/config/cataloglist/index.html
- Campos Adicionais de Produto — https://ivannhabilis.github.io/manual_atenderbem/catalogo-campos-adicionais.html
- Documentos a partir de um Modelo — https://ivannhabilis.github.io/manual_atenderbem/documentos-a-partir-de-modelo.html

---

# CRM e Funil de Vendas

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/crm.html*

**Resumo.** Gerencie oportunidades de negócio, visualize o funil de vendas e acompanhe os valores envolvidos.

*Figura: CRM com seletor de “Sales funnel” e cartões de métricas financeiras.*

## 1. Visão geral

O módulo **CRM** (Customer Relationship Management) concentra o acompanhamento de oportunidades comerciais. Ele é indicado para equipes de vendas que usam a plataforma também para fechar negócios, além do atendimento.

## 2. Seletor de funil (Sales funnel)

No topo, o seletor **Sales funnel** permite escolher o funil exibido. Ao lado foram observados um ícone de engrenagem e um botão circular **+**. A captura não permitiu confirmar os fluxos acionados por esses controles.

## 3. Cartões de métricas

Cinco indicadores resumem a saúde do funil selecionado:

| Métrica | Significado |
|---|---|
| Opportunities | Quantidade de oportunidades no funil. |
| Total value | Valor total das oportunidades. |
| Expected value | Valor esperado (ponderado pela probabilidade). |
| Total recurring | Total de receita recorrente. |
| Expected recurring | Receita recorrente esperada. |

## 4. Área de oportunidades

A área principal mostra as oportunidades do funil. Quando não há dados, a tela aparece vazia (como no ambiente de exemplo capturado). À direita, ícones permitem alternar a visualização e há uma barra de **Search** para localizar rapidamente uma oportunidade.

> **Dica:** se a tela estiver vazia, verifique se o *Sales funnel* correto está selecionado — funis diferentes mostram conjuntos diferentes de oportunidades.

> **Relacionado:** o Carrinho Sincronizado transforma o carrinho de produtos de um atendimento em uma oportunidade de CRM sincronizada ao vivo. Quando uma fila está configurada para isso, cada carrinho ativo vira uma oportunidade no funil escolhido, na etapa "carrinho aberto".

## 5. Integração do CRM com sistemas externos (ERP)

O CRM pode ser integrado a sistemas externos — tipicamente um ERP — para que as duas plataformas trabalhem com o mesmo dado. A base tecnológica da integração é formada por **automações**, **Requisição HTTP**, **Código JS**, **Capturas de Webhook** e a **API nativa**. O objetivo é manter consistência das informações, rastreabilidade das oportunidades e autonomia para construir integrações sob medida.

### 5.1. Automações: por evento e periódicas

- **Baseadas em eventos:** fluxos de automação acionados instantaneamente por eventos da oportunidade — *Ganho*, *Perda*, *Atraso*, *Entrada ou Saída de Etapa* e *Estagnação*.
- **Periódicas:** execuções recorrentes sobre as oportunidades de um funil específico. Ficam em **Configurações › Automação › Automação com Contatos e Oportunidades**, onde se agenda o fluxo para rodar em intervalos predefinidos.

### 5.2. Ferramentas de transferência de dados

Dentro dos fluxos de automação, quatro recursos se combinam para mover dados entre o CRM e o sistema externo:

| Ferramenta | O que faz | Onde fica |
|---|---|---|
| Requisição HTTP | Envia ou busca informações de forma dinâmica em sistemas externos, dentro do fluxo. | Elemento do fluxo de automação. |
| Código JS (JavaScript) | Cria, manipula e reestrutura variáveis do sistema ou dados recebidos nas requisições. | Elemento do fluxo de automação. |
| Captura de Webhook | Gera uma URL exclusiva que o sistema externo chama para enviar dados em tempo real; o CRM processa e executa o fluxo vinculado à captura. | Configurações › Automação › Captura de Webhook. |
| API nativa | Endpoints dedicados às operações do CRM (criar, editar, atualizar status, anexos, entre outras). | Filas › Documentação da API. |

### 5.3. Exemplo prático: sincronização CRM ⇄ ERP

Arquitetura sugerida para manter o CRM e o ERP do cliente atualizados simultaneamente.

> **Chave de associação única (o passo fundamental):** antes de tudo, os dois sistemas precisam saber que tratam da *mesma* informação. É indispensável ter um dado único registrado nas duas plataformas para o cruzamento. A prática mais comum é criar um campo no ERP para guardar o **ID da Oportunidade** gerado no CRM — e vice-versa.

#### Fluxo 1 — Do CRM para o ERP

- **Atualizações por evento (tempo real):** nos fluxos de *Ganho* ou *Perda*, configurar uma **Requisição HTTP** para o endpoint correspondente na API do ERP. Ao ganhar uma oportunidade no CRM, o sistema envia o ID e o novo status, atualizando ou fechando o negócio no ERP automaticamente.
- **Sincronização periódica (varredura inteligente):** um fluxo diário garante a consistência. Para não atualizar dados desnecessariamente, a automação usa uma **Requisição HTTP** para buscar o registro no ERP e, em seguida, **Código JS** para comparar as informações entre os sistemas. Se o script identificar divergências, monta o payload no formato que o ERP exige e dispara a atualização **apenas** para os dados que realmente mudaram.

#### Fluxo 2 — Do ERP para o CRM

O caminho inverso depende das tecnologias de saída (API ou webhook) disponíveis no ERP. Se o ERP tiver automações acionadas por eventos, ele pode enviar os dados de duas formas:

1. **Via API:** realizando operações (criar, editar ou atualizar status) diretamente nos endpoints da API do CRM.
2. **Via Webhook:** disparando a atualização para a URL da **Captura de Webhook**. Ao receber a notificação, o CRM processa as informações e executa as ações definidas no fluxo de automação vinculado àquela captura.

### 5.4. Atribuição de responsáveis

Para oportunidades que já têm um responsável definido no ERP, é possível espelhar essa associação no momento em que a oportunidade é criada ou atualizada no CRM: basta preencher o campo de **responsável** com o ID do usuário correspondente na plataforma — seja via endpoint da API ou por inserção manual.

### 5.5. Envio de arquivos (anexos)

Quando o ERP precisa enviar documentos que serão associados a uma oportunidade, a sequência de integração via API recomendada é:

1. Usar o endpoint `uploadFile` para subir o documento e gerar o **ID único** do arquivo no CRM.
2. Chamar o endpoint `getOpportunity` para recuperar a lista atual de arquivos já associados àquela oportunidade.
3. Acrescentar o novo ID de arquivo à lista recuperada.
4. Enviar a lista de IDs atualizada pelo endpoint `updateOpportunity`, consolidando o novo anexo na oportunidade.

> **Em resumo:** Requisições HTTP, Código JS, Capturas de Webhook e a API nativa formam a base que permite integrar o CRM a qualquer sistema externo compatível com APIs — com o parceiro no controle da lógica de sincronização.

## 6. Cartões de Informação no painel do agente

Os **Cartões de Informação** são estruturas visuais que enriquecem o painel de atendimento do agente. Com eles é possível trazer dados detalhados e dinâmicos — informações financeiras, dados de contato, status de oportunidades do CRM — diretamente para a tela do agente, vinculados a um **atendimento inteiro** ou a uma **mensagem específica**.

### 6.1. Acesso e criação

1. Acesse **Configurações › Cadastros › Cartões de Informação**.
2. Clique em **+ Adicionar**, no canto superior direito.
3. O sistema cria um cartão padrão chamado "Novo cartão de informação".
4. **Boa prática:** edite e renomeie o cartão imediatamente com um título claro e descritivo (ex.: "Cartão — Resumo Financeiro") — isso evita confusão na listagem quando houver dezenas de cartões.

### 6.2. Segurança e grupos de visualização

É possível restringir quem vê as informações de um cartão, protegendo dados sensíveis (faturas, cobranças) de agentes não autorizados:

- Na tela de configuração do cartão, localize o campo **Grupo de visualização** e selecione um grupo específico (ex.: "Equipe Financeira").
- Somente os agentes que tiverem esse mesmo grupo atrelado ao próprio perfil ( **Configurações › Usuários** ) enxergarão o cartão durante o atendimento.

### 6.3. Gerenciamento na listagem principal

Na listagem dos cartões, a coluna de funções traz atalhos práticos:

| Ação | O que faz |
|---|---|
| Editar | Abre o construtor visual do cartão. |
| Copiar Estrutura | Copia o código JSON do cartão para a área de transferência. |
| Clonar Cartão | Cria uma cópia exata do cartão dentro do próprio painel. |
| Exportar | Exporta a estrutura do cartão para importá-la em outros clientes/instâncias, economizando tempo e evitando recadastros manuais. |
| Excluir | Remove o cartão permanentemente. |

### 6.4. Construindo o layout (o editor visual)

No modo de edição, os componentes ficam disponíveis como elementos arrastáveis no painel lateral esquerdo. Ao clicar em um elemento inserido, o painel de configurações abre à direita, dividido entre **propriedades comuns** e **parâmetros específicos**.

#### Propriedades comuns (globais)

Praticamente todos os elementos de conteúdo e blocos de estrutura compartilham as mesmas configurações, para garantir harmonia visual:

- **Alinhamento:** posicionamento horizontal no grid (Esquerda, Centro ou Direita).
- **Margens (espaçamento interno/externo):** recuos em pixels (px) para que as informações não fiquem coladas umas nas outras nem nas bordas do cartão.
- **Visibilidade condicional / variáveis de renderização:** campo que aceita condicionais — o elemento só é exibido se a variável mapeada possuir dados ou corresponder ao critério definido.

#### Elementos de conteúdo

Os elementos disponíveis no construtor e o tipo de propriedades de cada um:

| Elemento | Para que serve | Propriedades principais |
|---|---|---|
| Texto | Títulos, parágrafos ou rótulos, com dados fixos ou dinâmicos. | Conteúdo/Valor (aceita chaves duplas, ex. `{{cards_nome}}` ); ajustes da fonte (escala em px, peso, cor); cor de fundo (ex.: vermelho para alertas). |
| Etiqueta (Label) | Exibir status ou categorias com destaque (ex.: "Inadimplente"). | Texto da etiqueta (rótulo ou variável); ícone (ex.: `icon-far-star` ). |
| Botão | Interatividade na tela do atendimento, disparando ações externas ou internas. | Título/Label; Tipo de ação; estilo do botão. Ver tipos de ação abaixo. |
| Link | Aplicar hiperlink em uma linha de texto, para redirecionamentos discretos (ex.: "Acesse os termos de uso"). | Texto (fixo ou variável, ex. `Visualizar Fatura #{{cards_id_fatura}}` ); URL (fixa ou dinâmica, ex. `{{cards_link_boleto}}` ); ajustes da fonte. |
| Ícone | Sinalizações visuais rápidas ao lado de textos ou em seções isoladas. | Ícone (biblioteca Font Awesome, ex. `icon-far-home`, ou emoji); ajustes do ícone (escala em px, cor aplicada às linhas do vetor). |
| Rótulo: Valor (KeyValue) | Par título fixo à esquerda e valor à direita — ideal para fichas cadastrais (ex.: "CPF: 123.456..."). | Título (rótulo, ex. "RG:"); Valor (recomendado usar variável dinâmica, ex. `MG {{cards_documento}}` ); ajustes do rótulo (tamanho, espaçamento, cores). |
| Avatar | Renderizar fotos de perfil, logotipos ou ícones informativos. | URL da imagem (ou variável, ex. `{{cards_foto_cliente}}` ); tamanho (largura e altura); formato de exibição (ex.: Quadrada); fallback (iniciais, cor da fonte e fundo sem imagem). |
| Lista | Dados sequenciais (ex.: histórico de últimas faturas). | Itens (ex.: "Instalação da Internet" ou `{{cards_item}}` ); ajustes da fonte. |
| Progresso (Progress Bar) | Barra horizontal para metas, limites de crédito consumidos ou andamento de etapas de um projeto/ticket. | Valor (preenchimento atual, ex. `{{cards_porcentagem}}` ); ajustes da barra (cor de preenchimento ativo, cor da trilha restante). |
| Avaliação (Estrelas) | Transformar uma nota em sequência de estrelas — satisfação ou classificação do cliente. | Valor (fixo ou variável, ex. `{{cards_nota_nps}}` ); quantidade de estrelas (escala máxima, geralmente 5 ou 10); ajustes da avaliação (cor das ativas, contorno das restantes, meia estrela). |
| Imagem | Qualquer elemento visual estático ou dinâmico (banners, logotipos detalhados, comprovantes, gráficos informativos). Diferente do Avatar, não aplica máscara de foto de perfil. | URL da imagem (link hospedado ou variável do sistema/ERP, ex. `{{cards_link_comprovante}}` ); ajustes da imagem (altura, largura, borda, comportamento de ajuste). |

> **Tipos de ação do elemento Botão:**
>
> - **Abrir URL:** redireciona para link externo (aceita variáveis, ex. `{{cards_link}}` ).
> - **Copiar conteúdo:** copia uma informação para a área de transferência do agente, útil para colar no chat.
> - **Fazer ligação:** se a instância tiver integração com PABX, inicia uma chamada passando a variável do número ( `{{cards_telefone}}` ).
> - **Atalhos:** abrir contato, abrir oportunidade, abrir tarefa, abrir empresa.
> - **Executar automação:** aciona um fluxo de automação específico.

> **Atenção ao botão "Executar automação":** para que essa ação funcione, é preciso ir até o **Fluxo de Automação** correspondente e marcar a opção **"Permitir uso pelos agentes ativa"**. Sem essa marcação, o botão não fará nada ao ser clicado.

#### Elementos de organização

- **Divisor:** uma linha horizontal simples para separar seções.
- **Espaçador:** adiciona um espaço em branco (respiro) entre elementos.
- **Nova linha:** essencial para criar colunas — coloque uma Imagem/Avatar de um lado e um Texto do outro arrastando os componentes para dentro dela.

> **Dica de design:** combine o elemento *Nova linha* com *Avatar* e *Texto* lado a lado para criar cabeçalhos estruturados, simulando a ficha cadastral do cliente.

### 6.5. Variáveis dinâmicas

Para que o cartão exiba dados reais do cliente em atendimento (nome, telefone, notas), utilize variáveis:

- A regra é usar **chaves duplas** e o prefixo `cards_` — ex.: `{{cards_nome}}`, `{{cards_telefone}}`, `{{cards_nota}}`.
- **Dados Demo:** no canto inferior direito do editor há a seção "Variáveis de demonstração". Insira valores fictícios (ex.: digitar "João" na variável `cards_nome` ) para visualizar como o cartão ficará renderizado.

### 6.6. Chamando o cartão na URA / fluxo de automação

Depois de pronto, o cartão precisa ser chamado dentro do fluxo de automação ou da URA para aparecer no painel. Há duas formas de aplicação:

#### A. Cartão no atendimento (múltiplos cartões)

É possível empilhar vários cartões em um mesmo atendimento, organizando-os por **Sessões** (ex.: uma aba "Financeiro", outra "Suporte").

1. No fluxo, insira a caixinha **Adicionar cartão de informação**.
2. Em *Tipo*, selecione **"Pré-cadastrado"** (o recomendado).
3. Informe o **ID do Cartão** (o número que aparece na listagem principal).
4. Informe o **ID da Sessão** e um **Nome da Sessão** — use nomes fixos nas sessões e evite variáveis no nome, para não desconfigurar a exibição.
5. Se o cartão usar variáveis dinâmicas (ex.: `{{cards_nome}}` ), utilize um elemento de **Código JavaScript** ou **Salvar Variável** imediatamente antes da caixa do cartão para declarar as variáveis e atribuir valores a elas.

> **Dica de ouro (boas práticas de implantação):** em fluxos complexos, evite poluir a tela com dezenas de caixinhas de "Nova Variável". Use um elemento de **Código JavaScript** para montar e organizar todas as variáveis antes de chamar os elementos de exibição do cartão — isso mantém o fluxo enxuto, padronizado e fácil de dar manutenção.

```
vars['cards_nome'] = "Maria";
vars['cards_nota'] = 5;
```

#### B. Cartão na mensagem (cartão único)

Usado para atrelar um cartão a uma mensagem de chat específica (ex.: um comprovante de fatura junto ao balão de texto).

1. No fluxo, insira a caixinha **Adicionar cartão de informação a mensagem**.
2. Esse modo funciona de forma **estritamente dinâmica**.
3. É preciso passar o **ID da Mensagem** e a **variável** que contém toda a estrutura JSON do cartão.

> **Limite:** diferente do atendimento, no modo mensagem só é permitido exibir **1 (um) cartão por mensagem**.

## 7. Configuração de funis e etapas

O funil não é só a coluna onde a oportunidade aparece: é ele que decide em que ponto a oportunidade pode entrar, avançar, ser ganha ou ser perdida. Um funil montado sem critério deixa o agente fechar negócio numa etapa que deveria ser só de passagem, ou criar à mão uma oportunidade numa etapa reservada ao sistema.

### 7.1. O cadastro do funil

No painel de CRM, o ícone de engrenagem abre o cadastro do funil em três abas: **Geral**, **Permissões** e **Automações**. A aba Geral concentra a identificação e as regras que valem para o funil inteiro:

| Campo | O que faz |
|---|---|
| Nome | Como o funil aparece no seletor Sales funnel. |
| Descrição | Texto livre de apoio; aparece junto do funil na configuração. |
| Fila para automações | Fila usada pelas automações do funil. Enquanto ela não estiver selecionada, o formulário avisa que as automações não serão executadas. |
| Tempo máximo no funil (dias) | Prazo para a oportunidade percorrer o funil. Ao estourar, ela passa a ser tratada como atrasada e dispara a automação de atraso. |
| Automação no ganho / na perda / no atraso | Fluxo executado quando a oportunidade é ganha, perdida ou considerada atrasada. |
| Formulários | Formulários personalizados do funil — os mesmos que podem ser exigidos por etapa. |
| Templates de Documentos | Modelos que podem ser gerados a partir da oportunidade. |
| Grupos de acesso | Quem enxerga o funil. |
| Motivos para perda | Lista de motivos que o agente escolhe ao perder a oportunidade. Sem nenhum motivo cadastrado, o diálogo de perda fica sem opções. |
| Monitorar delta de valor por etapa | Registra a variação de valor entre etapas, para acompanhar quanto cada passo do funil agrega ao negócio. |

A aba **Permissões** define, por grupo de acesso, o que cada perfil pode fazer com as oportunidades do funil — inclusive ganhar, perder e reabrir. A aba **Automações** reúne os fluxos ligados aos eventos do funil.

*Figura: A aba **Geral** do cadastro do funil. A **Fila para automações** é obrigatória para que qualquer automação do funil rode — sem ela o próprio formulário avisa que os fluxos não serão executados.*

*Figura: A aba **Automações**: os fluxos ligados aos eventos do funil. Ganho e perda também podem ser definidos por etapa, na janela **Estágio**.*

### 7.2. A etapa

Cada etapa tem formulário próprio, na janela **Estágio**. Os campos e os textos de ajuda são os que a tela exibe:

| Campo | Comportamento |
|---|---|
| Nome | Até 500 caracteres. É o rótulo da coluna no kanban. |
| Descrição | Texto livre de apoio à etapa. |
| Tempo para estagnação (dias) | "Prazo máximo em dias para que uma oportunidade passe por essa etapa. Após o prazo, a oportunidade será considerada estagnada." Aceita de 0 a 99999. |
| Probabilidade de ganho (%) | "Probabilidade de ganho para as oportunidades nessa etapa do funil." De 0 a 100. É copiada para a oportunidade no momento em que ela entra na etapa e é o peso usado no valor esperado. |
| Cor da etapa | Paleta fixa. A cor acompanha a etapa no kanban, na lista e no seletor de movimentação em lote. |
| Pode ganhar | "Determina se uma oportunidade nesta etapa pode ser ganha." |
| Pode perder | "Determina se uma oportunidade nesta etapa pode ser perdida." |
| Pode criar | "Determina se uma oportunidade pode ser criada diretamente nesta etapa." |
| Ocultar etapa na visão do funil | "Esconde esta etapa e as oportunidades dela da tela do funil para quem não é administrador. Automações, carrinho sincronizado, relatórios e painéis continuam considerando a etapa normalmente." |
| Formulários obrigatórios | "Selecione os formulários personalizados do funil que são obrigatórios para a entrada nessa etapa. A validação dos formulários só é feita na entrada da oportunidade na etapa. Oportunidades sendo criadas ou transferidas de outros funis não são validadas." |
| Automação na entrada / na saída / na estagnação | Fluxos disparados quando a oportunidade entra na etapa, sai dela ou é considerada estagnada ali. Dependem da Fila para automações do funil. |
| Excluir estágio | "Você não pode excluir estágio com oportunidades dentro." Esvazie ou mova as oportunidades antes. |

### 7.3. O que as permissões da etapa bloqueiam de fato

As três permissões da etapa valem mais do que o botão da tela: elas atravessam painel, API, assistente de IA e automação. O quadro abaixo resume o efeito de cada uma quando está desligada.

*Figura: A aba **Permissões** do funil: a matriz por grupo de acesso. É aqui que se decide quem pode ganhar, perder, criar, editar, excluir e reabrir oportunidades neste funil.*

| Permissão desligada | Efeito |
|---|---|
| Pode perder | A perda é recusada em todos os caminhos manuais e automáticos: ação do painel, API, assistente de IA (erro `OPP_033` ) e elemento de automação Perder oportunidade — este último segue o fluxo, mas termina sem perder. A exceção é o encerramento automático do carrinho sincronizado, que obedece à política da fila ("Ao encerrar o atendimento"). Para perder a oportunidade, mova-a antes para uma etapa que permita. |
| Pode ganhar | A ação de ganhar fica indisponível e as automações de ganho não disparam. No kanban, ao arrastar um cartão, a área Ganhou fica desabilitada quando a etapa de origem tem esta opção desligada. |
| Pode criar | A criação manual das oportunidades é recusada com `OPP_017` — painel, API, MCP e assistente de IA —, a menos que a criação peça explicitamente para ignorar a restrição. O que o sistema cria sozinho continua funcionando: a oportunidade-carrinho nasce na etapa de carrinho configurada na fila e o elemento Criar oportunidade cria na etapa que ele indica. |
| Ocultar etapa | É somente visual, e só para quem não é administrador: a etapa e as oportunidades dela saem do kanban e da lista, mas continuam valendo para automações, carrinho sincronizado, relatórios, painéis e API. Não é controle de acesso — a oportunidade segue alcançável pelo atendimento, pela busca e pelos relatórios. |

> **Mesma regra no kanban e na API:** arrastar o cartão para **Perdeu** também fica bloqueado quando a etapa de origem tem *Pode perder* desligado. Quem opera pela API encontra os mesmos campos com os nomes `cancreate`, `canwin`, `canlose`, `hidden` e `winprobability`; a leitura do funil traz também `stageorders`, que é a ordem real das colunas.

### 7.4. Etapa de carrinho: como deixá-la exclusiva

Quando a fila usa carrinho sincronizado, a etapa de carrinho vira um ponto de entrada que ninguém deveria usar à mão. A montagem recomendada:

1. Desligue **Pode criar** na etapa de carrinho. A criação manual passa a ser recusada e a etapa fica reservada ao que o sistema gera.
2. Deixe **Pode ganhar** e **Pode perder** desligados nessa etapa: o carrinho é um estado vivo, não um desfecho.
3. Na fila, aponte a etapa de carrinho usada pelo carrinho sincronizado — é ela que recebe cada carrinho aberto.
4. Lembre que o encerramento do carrinho segue a política da fila e não é barrado por **Pode perder** desligado.

### 7.5. Checklist de revisão do funil

- A **Fila para automações** está selecionada? Sem ela, nenhuma automação de etapa roda.
- As etapas de passagem têm **Pode ganhar** e **Pode perder** desligados, para o desfecho só acontecer no fim?
- A etapa de carrinho está com **Pode criar** desligado?
- Os **Motivos para perda** estão cadastrados? Sem eles o agente perde a oportunidade sem classificar o motivo.
- A **Probabilidade de ganho** de cada etapa reflete a realidade? É ela que pondera o cartão de valor esperado.
- O **Tempo para estagnação** e o **Tempo máximo no funil** estão coerentes com o ciclo de venda?

---

# Carrinho Sincronizado com CRM

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/carrinho-sincronizado.html*

**Resumo.** O carrinho de produtos do cliente deixa de viver no navegador (ou só na ligação) e passa a ser a aba de produtos de uma oportunidade de CRM, sincronizada ao vivo nos dois sentidos.

> **O que muda na prática:** com o Carrinho Sincronizado ligado numa fila, o carrinho do visitante deixa de ser um estado local e passa a ser uma **oportunidade de CRM** viva. O que o agente altera no painel aparece na tela do cliente na hora, e o que o cliente adiciona na tela dele aparece no painel do agente — nos dois sentidos, em tempo real. Em telefonia, onde não existe tela do cliente, o carrinho pertence à **ligação inteira** e é montado pelo agente (num painel ao lado do telefone) e, quando a fila tem URA, também pelo fluxo da URA e pelo assistente de voz.

## 1. Conceito e por que ele existe

Antes do Carrinho Sincronizado, cada atendimento mantinha o carrinho de forma isolada: no WebChat, o estado ficava no navegador do visitante; na telefonia, não havia um carrinho persistente ligado ao CRM. Isso impedia enxergar, no funil de vendas, o que estava sendo negociado em tempo real, e dificultava aplicar automações de preço ou conferir estoque no momento certo.

Com o recurso ligado, o carrinho passa a ser um registro de CRM com identidade própria. Ele:

- Nasce na **primeira interação com produto** do atendimento (o primeiro item colocado pelo cliente, pelo agente, por uma automação ou pelo assistente de IA).
- É sincronizado **ao vivo nos dois sentidos** (agente ⇄ cliente).
- Segue o mesmo **ciclo de vida** de uma oportunidade: adota o carrinho aberto do cliente, cria na primeira interação, move para a etapa de pedido ao converter, e perde ou exclui no encerramento.
- É "dono" dos itens e do frete: quem aplica é o serviço de carrinho, que respeita o catálogo da fila, recusa produto arquivado ou indisponível, obedece o teto de desconto do produto e propaga a mudança para as duas telas na hora.

*Figura: O carrinho vira uma oportunidade de CRM sincronizada em tempo real entre as três pontas (cliente, CRM e agente).*

---

## 2. Onde é habilitado

A configuração é feita **na fila de atendimento**, no path `/base/config/queueslist` (Configurações › Filas). Cada fila compatível expõe um bloco de campos `syncedcart*`, além de `catalogenabled`, `localcatalogenabled` e `productgroups`.

Também é possível gerenciar via MCP com `queues_get` (ler) e `queues_update` (editar). O campo `type` da fila é **imutável** após a criação — você só ativa o carrinho em filas cujo canal já é compatível.

> **Pré-requisitos mínimos para ligar o recurso:**
>
> - Uma fila de tipo compatível (ver seção 3).
> - Um **funil** ( `syncedcartpipeline` ) escolhido.
> - **Duas etapas** desse funil: a do "carrinho aberto" ( `syncedcartstage` ) e a do "pedido fechado" ( `syncedcartorderstage` ), diferentes entre si.
> - Nas filas de **telefonia** e nas de **catálogo sincronizado local**, também ao menos um grupo em `productgroups`.

---

## 3. Canais (filas) compatíveis

O Carrinho Sincronizado vale em três famílias de fila. Fora delas, o recurso não se aplica e os campos são ignorados.

| Família | Tipos (type) | Onde o cliente monta o carrinho | Exigências específicas |
|---|---|---|---|
| WebChat V2 | `26` | Tela do visitante (App Web moderno) | Exige `catalogenabled=1` (sem ele o cliente não tem por onde abrir o carrinho). |
| Catálogo sincronizado local | Facebook `2` · Telegram `3` / `11` · WhatsApp MD `5` · WhatsApp Cloud API `10` / `21` · Instagram `12` · Genérica 2 `24` | Catálogo da empresa aberto por botão de URL | Exige `localcatalogenabled=1` e ao menos um grupo em `productgroups`. |
| Telefonia | Convencional `0` · Com URA `22` | Não há tela do cliente — o carrinho pertence à ligação | `productgroups` é obrigatório (única fonte do catálogo). `localcatalogenabled` não se aplica. |

> **Atenção na telefonia:** as chaves que descrevem o que o *cliente* faz — `syncedcartclientconvert` e `syncedcartclientattach` — ficam **sem efeito**, assim como `syncedcartautoorder` (não há canal de texto para a mensagem de pedido). O carrinho é montado pelo agente no painel do telefone (que cresce para exibi-lo) e, com URA, também pelo fluxo e pelo assistente de voz.

---

## 4. Ciclo de vida da oportunidade-carrinho

Quando o carrinho está sincronizado, uma oportunidade de CRM passa a servir de **carrinho ao vivo** do atendimento. Ela carrega três marcadores no retorno de `opportunities_get`:

| Campo | Significado |
|---|---|
| `cartsynced` | `true` = esta oportunidade é o carrinho vivo de um atendimento/camada em curso. |
| `cartsession` | Token não vazio que identifica a sessão do carrinho. |
| `cartdirty` | Marca se algum item já entrou alguma vez (mesmo que removido depois). |
| `cartlocked` (0/1) | Com `1`, `products` e `freight` são ignorados por `opportunities_update` — só os elementos de URA/automação de produto conseguem alterá-los. |

O ciclo de vida completo:

1. **Adoção:** o serviço adota o carrinho aberto do cliente, se houver.
2. **Criação:** a oportunidade nasce na primeira interação com produto (cliente, agente, automação ou IA).
3. **Montagem:** itens e frete passam a pertencer ao atendimento; o serviço respeita o catálogo da fila, recusa produto arquivado/indisponível e obedece o teto de desconto.
4. **Conversão:** ao fechar o pedido, a oportunidade é movida da etapa "carrinho aberto" para a etapa "pedido". Essa conversão executa as automações de **saída** da etapa de origem e de **entrada** da etapa de destino.
5. **Encerramento:** ao terminar o atendimento, a oportunidade é perdida ou excluída conforme a política ( `syncedcartpristineaction` / `syncedcartdirtyaction` ).

> **O sistema é dono do ciclo de vida:** numa oportunidade com `cartsynced=true`, `opportunities_update` **ignora** os campos `products` e `freight` (a resposta retorna `cartSynced:true` e `ignoredFields`). Mexer nos itens por fora não é permitido — quem aplica é o serviço de carrinho, para manter as duas telas coerentes.

> **Fila "dona" do carrinho (telefonia):** numa ligação que atravessa mais de uma fila (ex.: uma URA e depois uma fila convencional), a fila dona do carrinho é a **primeira** por onde a chamada passou com a função ativa e configuração válida — e não é substituída depois. Valem o funil, as etapas, os grupos e a política daquela primeira fila. Editar os campos `syncedcart*` numa fila **não** altera o carrinho de uma ligação já em curso cuja dona seja outra.

---

## 5. Campos de configuração (referência completa)

Todos os campos abaixo são editáveis em `queues_update` (MCP) ou na tela de Filas. Onde há "padrão", é o valor assumido quando o campo não é informado.

### 5.1. Ligação e destino no funil

| Campo | Tipo | Descrição |
|---|---|---|
| `syncedcartenabled` chave | 0/1 · padrão 0 | Liga o Carrinho Sincronizado. Exige fila de tipo compatível, funil e as duas etapas — e, em telefonia/catálogo local, ao menos um grupo em `productgroups`. |
| `syncedcartpipeline` | integer | ID do funil do carrinho. Use `pipelines_list` para descobrir. |
| `syncedcartstage` | integer | ID da etapa que guarda o carrinho aberto. Deve pertencer ao funil e ser diferente de `syncedcartorderstage`. |
| `syncedcartorderstage` | integer | ID da etapa para onde o pedido fechado é movido. Deve pertencer ao funil e ser diferente de `syncedcartstage`. A conversão executa as automações de saída/entrada dessas etapas. |

### 5.2. Conversão do pedido

| Campo | Tipo | Descrição |
|---|---|---|
| `syncedcartautolock` | 0/1 | Travar o carrinho automaticamente ao fechar o pedido. Travar congela os preços dos itens. |
| `syncedcartautoorder` | 0/1 | Enviar a mensagem de pedido ao cliente automaticamente na conversão. Sem efeito em telefonia. |
| `syncedcartclientconvert` | 0/1 · padrão 1 | O visitante pode fechar o pedido sozinho. Com `0`, o botão de enviar pedido some da tela do cliente e o servidor recusa a conversão vinda dele — o carrinho segue utilizável para montar itens, e agente, IA e automações continuam fechando. Sem efeito em telefonia. |
| `syncedcartconvertdisabled` | 0/1 · padrão 0 | Desligar a conversão em pedido para todos — atendente, visitante, assistente de IA, extensão, API e MCP — quando o pedido é fechado no ERP. Vence as duas chaves anteriores: com `1` ninguém converte, embora o carrinho continue editável e a oportunidade possa ser movida de etapa. |

> **Quem fecha o pedido.** As três chaves de conversão atuam em camadas diferentes e é fácil confundi-las. `syncedcartpanelconvert` esconde o botão do *painel do atendente*; `syncedcartclientconvert` esconde o do *visitante*. Nos dois casos a conversão continua possível pelo assistente de IA, pelas automações, pela API e pela extensão. Já `syncedcartconvertdisabled` é o desligamento geral: vale para todo perfil e para toda origem de chamada, por isso é a chave usada quando o pedido passa a ser fechado no ERP e o carrinho da plataforma não deve mais gerar pedido. As recusas vêm em códigos diferentes — `client_convert_disabled` quando só o visitante está bloqueado e `convert_disabled` quando o bloqueio é geral —, o que ajuda a saber em qual camada olhar. Mover a oportunidade de etapa à mão segue funcionando mesmo com a conversão desligada.

### 5.3. Painel do agente

| Campo | Tipo | Descrição |
|---|---|---|
| `syncedcartpanel` | 0/1 · padrão 1 | Exibir a seção Carrinho no painel do agente. Com `0`, tudo funciona igual — só a seção não é criada. |
| `syncedcartpanelopen` | 0/1 | Abrir a seção Carrinho por padrão. Só tem efeito com `syncedcartpanel=1`. |
| `syncedcartpanelconvert` | 0/1 · padrão 1 | Exibir o botão "Converter em pedido" no rodapé do painel. Com `0`, só o botão sai da tela — a seção segue inteira e a conversão continua possível por IA e automações. |

### 5.4. Encerramento (destino da oportunidade-carrinho)

| Campo | Tipo | Descrição |
|---|---|---|
| `syncedcartpristineaction` | 0/1 · padrão 0 | Destino da oportunidade que nunca recebeu item, ao encerrar: `0` = excluir, `1` = marcar como perdida. |
| `syncedcartdirtyaction` | 0/1 · padrão 1 | Destino da oportunidade que já recebeu algum item (ainda que removido depois), ao encerrar: `0` = excluir, `1` = marcar como perdida. |

### 5.5. Automação de mudança do carrinho

| Campo | Tipo | Descrição |
|---|---|---|
| `syncedcartchangeautomation` | integer · 0 = nenhuma | ID da automação executada sobre a oportunidade-carrinho a cada alteração feita por quem monta o pedido (agente no painel, assistente de IA ou cliente na tela). Alterações vindas de automação, API pública ou MCP não disparam (evita laço). A execução é coalescida (uma rajada de cliques vira uma execução) e nunca concorrente. Veja a seção 8. |

### 5.6. Anexos e receita médica

| Campo | Tipo | Descrição |
|---|---|---|
| `syncedcartattachproduct` | 0/1/2 · padrão 0 | Anexos vinculados a um produto do carrinho: `0` = desabilitado, `1` = todos os produtos aceitam anexo, `2` = somente os produtos marcados com "exige receita" no cadastro. É o vínculo que diz a qual item o arquivo se refere — pré-requisito de `syncedcartrequireprescription`. |
| `syncedcartattachcart` | 0/1 · padrão 0 | Anexos soltos, do pedido inteiro (comprovante de pagamento, documento). Independente de `syncedcartattachproduct`. |
| `syncedcartclientattach` | 0/1 · padrão 0 | O cliente pode anexar arquivos pela tela do carrinho dele. Aceita só imagem e PDF, com limite de tamanho/quantidade no servidor. Com `0`, o cliente manda o documento na conversa e quem anexa é o atendente ou a IA. Só tem efeito com algum tipo de anexo habilitado. |
| `syncedcartrequireprescription` | 0/1 · padrão 0 | Impedir o fechamento do pedido enquanto houver produto que exige receita sem arquivo anexado a ele. Vale para o painel, o carrinho do cliente e a IA; automações, extensões, API pública e MCP continuam fechando. Exige `syncedcartattachproduct` > 0 — sem o vínculo por produto, a chave é ignorada. |

---

## 6. Catálogo de produtos

O carrinho sincronizado se alimenta do catálogo de produtos da fila. Três campos controlam isso:

| Campo | Tipo | Descrição |
|---|---|---|
| `productgroups` | array de IDs | Grupos de produtos que formam o catálogo da fila. Substitui a lista atual. Pré-requisito do carrinho: sem nenhum grupo, o carrinho recusa todos os produtos. |
| `catalogenabled` | 0/1 | Exibir o catálogo no App Web. Só para WebChat V2 ( `type=26` ): em WhatsApp Cloud API a coluna é sobrescrita pela sincronização de comércio da Meta. Pré-requisito do carrinho no WebChat V2. |
| `localcatalogenabled` | 0/1 | Catálogo sincronizado local: publica o catálogo da fila e faz as mensagens de produto, lista, carrossel e "ver carrinho" saírem com botão de URL que abre o catálogo da empresa. Disponível nos canais com botão de URL (Facebook, Telegram, WhatsApp MD/Cloud API, Instagram, Genérica 2). Exige ao menos um grupo. Incompatível com o catálogo nativo da Meta: enquanto ligado, as mensagens de produto da fila deixam de usar o catálogo da Meta. Pré-requisito do carrinho nessas filas. |

### 6.1. Campos de produto que o carrinho respeita

Ao aplicar itens, o serviço de carrinho consulta o cadastro do produto e aplica as seguintes regras:

- **Disponibilidade** ( `available`: 0/1) e **status** (Meta: `active` / `archived` ): produto indisponível ou arquivado é **recusado**.
- **Teto de desconto** ( `maxdiscount` / `maxrecurrentdiscount`, percentuais 0–100): o carrinho obedece o desconto máximo do produto.
- **Receita médica** ( `requiresprescription` / `prescriptiononly` / `ismedicine` ): produto com exigência de receita é tratado conforme `syncedcartattachproduct` e `syncedcartrequireprescription`.
- **Oculto para clientes** ( `hiddenfromclients`: 0/1): controla se o item aparece no catálogo do cliente.

> **Operações destrutivas no catálogo:**
>
> - Tirar o **último grupo** de produtos, ou desligar `localcatalogenabled`, **derruba o catálogo publicado** e **invalida os links de catálogo já enviados** aos clientes.
> - Numa fila de URA, tirar o último grupo deixa o carrinho **ligado e sem nada** que possa entrar nele.

---

## 7. Pré-requisitos de CRM: funil e etapas

O carrinho exige um funil (`pipelines`) com pelo menos duas etapas (`pipeline_stages`): uma para o carrinho aberto e outra para o pedido fechado. Pontos importantes:

- As duas etapas devem **pertencer ao mesmo funil** ( `syncedcartpipeline` ) e ser **diferentes** entre si.
- A conversão (carrinho aberto → pedido) executa as automações de **saída** da etapa de origem e de **entrada** da etapa de destino.
- Etapas têm `cancreate` (se novas oportunidades podem ser criadas ali) e `canwin` (se podem ser marcadas como ganhas) — verifique esses valores ao escolher as etapas.
- O funil também tem um campo `lockoncartvalue` (0/1) que trava a edição de valor baseada no carrinho de produtos, e `monitordelta` (0/1) que registra a variação de valor por etapa.

---

## 8. Automação de mudança do carrinho (conferência de preço no ERP)

O campo `syncedcartchangeautomation` aponta uma automação que roda sobre a oportunidade-carrinho a cada alteração feita por quem monta o pedido. O uso típico é **conferir o preço num ERP externo** e devolver o resultado como **desconto do sistema** nas linhas.

Três consequências que você precisa conhecer antes de mexer nela:

1. **Desligar em silêncio:** excluir essa automação, desativá-la ou tirar dela a permissão de receber oportunidade desliga a conferência **sem aviso** — o carrinho continua funcionando, com o preço errado. Antes de mexer numa automação, confira se alguma fila aponta para ela.
2. **Alterações que não disparam:** mudanças feitas por este servidor MCP, pela API pública e pelas próprias automações **não** disparam a conferência (é o que evita laço). Um carrinho editado por aqui pode ficar com preço não conferido.
3. **Duas metades do desconto:** o desconto de cada linha tem duas metades que se **somam** — a do usuário e a do sistema. A metade do usuário pode estar bloqueada por política: um desconto que "sumiu" na tela do atendente pode ser bloqueio de política, não defeito.

---

## 9. Passo a passo para habilitar

Fluxo recomendado para ligar o Carrinho Sincronizado numa fila, na ordem:

### 9.1. Preparar o funil e as etapas (CRM)

1. Crie (ou escolha) um funil dedicado — ex.: "Pedidos Online" — em `/base/config/crm` ou via MCP `pipelines_create` (só o `name` é obrigatório; uma etapa inicial "Entrada" com `cancreate=1` é criada automaticamente).
2. Acrescente/renomeie as etapas. Recomendado: uma etapa "Carrinho aberto" (criação permitida) e uma etapa "Pedido" (destino da conversão).
3. Anote os IDs do funil e das duas etapas ( `pipelines_list` e `pipeline_stages_list` ).

### 9.2. Preparar o catálogo (produtos)

1. Garanta que existem **grupos de produtos** ( `product_groups_list` ) e que os produtos certos pertencem a eles ( `product_groups_set_products` ).
2. Confirme que os produtos estão **disponíveis** ( `available=1` ) e não arquivados.

### 9.3. Ligar na fila

Via UI (Configurações › Filas › editar a fila) ou via MCP:

```
{
  "id": <id_da_fila>,
  "syncedcartenabled": 1,
  "syncedcartpipeline": <id_funil>,
  "syncedcartstage": <id_etapa_aberto>,
  "syncedcartorderstage": <id_etapa_pedido>,
  "productgroups": [<id_grupo_1>, <id_grupo_2>],
  "localcatalogenabled": 1,   // só filas de catálogo local
  "catalogenabled": 1         // só WebChat V2
}
```

### 9.4. Validar

1. Leia a fila de volta com `queues_get` e confirme os campos `syncedcart*`, `productgroups` e o catálogo.
2. Abra um atendimento real no canal e adicione um produto: a oportunidade-carrinho deve nascer no funil escolhido, na etapa "carrinho aberto", com `cartsynced=true`.
3. Feche o pedido e confirme a movimentação para a etapa "pedido" e a execução das automações de entrada/saída.

> **Ordem importa:** o Carrinho Sincronizado **não** é configurado em `queues_create` — ele exige um funil e duas etapas que costumam ser escolhidos depois. Crie a fila, prepare funil/etapas/catálogo e então ligue com `queues_update`.

---

## 10. Diagnóstico do ambiente (exemplo)

Levantamento feito via API de configuração nesta instância:

- **Filas:** 221 cadastradas (88 ativas).
- **Carrinho Sincronizado ligado:** 1 fila — `id=227` "Ivann → WebChatV2" ( `type=26` ), porém com configuração **incompleta** ( `syncedcartpipeline=0`, etapas `=0`, `productgroups=[]` ) — ligado, mas ainda sem funil/etapas/catálogo.
- **Catálogo local ligado:** 1 fila — `id=26` "Ivann → Corporativo" ( `type=23` ), com `localcatalogenabled=1` mas `productgroups=[]` (catálogo publicado sem grupos).
- **Fila de produção:** `id=126` ( `type=22` = Telefonia com URA, `ivrid=344` ), habilitada ( `enabled=1` ) e com o Carrinho Sincronizado **desligado** ( `syncedcartenabled=0` ).
- **Funis:** 39 ( `pipelines_list` ). **Etapas:** 86 ( `pipeline_stages_list` ).
- **Grupos de produtos:** 3 — `periféricos` (id 1), `Medicamentos` (id 2), `Estoque` (id 3).
- **Produtos no catálogo:** 16.
- **Automações:** 419.

> **Leitura para o administrador:** o recurso existe e está exposto nas filas, mas **nenhuma fila da instância tem uma configuração completa e funcional** hoje. Para colocar em produção (ex.: na fila de produção), siga o passo a passo da seção 9 — escolha um funil dedicado, crie as duas etapas e aponte um grupo de produtos real (ex.: "Estoque" ou "Medicamentos").

---

## 11. Referência MCP

Ferramentas do servidor MCP `omni-config` relevantes ao carrinho:

| Ferramenta | Uso |
|---|---|
| `queues_list` / `queues_get` | Listar filas e ler a configuração completa (campos `syncedcart*`, `localcatalogenabled`, `productgroups` ). |
| `queues_update` | Ligar/configurar o Carrinho Sincronizado e o catálogo da fila. |
| `pipelines_list` / `pipelines_get` / `pipelines_create` | Descobrir, inspecionar e criar funis. |
| `pipeline_stages_list` / `pipeline_stages_get` / `pipeline_stages_create` | Descobrir e criar as etapas de "carrinho aberto" e "pedido". |
| `product_groups_list` / `product_groups_set_products` | Listar grupos e definir os produtos que formam o catálogo. |
| `products_list` / `products_get` | Conferir disponibilidade, teto de desconto e flags de receita dos produtos. |
| `opportunities_get` | Inspecionar a oportunidade-carrinho ( `cartsynced`, `cartsession`, `cartdirty`, `cartlocked` ). |
| `automations_list` / `automations_get` | Identificar/inspecionar a automação de `syncedcartchangeautomation`. |

> **Regra de ouro antes de mexer:** antes de excluir uma etapa ou funil, de trocar os grupos de produtos de uma fila ou de mexer numa oportunidade, verifique em `queues_get` os campos `syncedcart*` e `localcatalogenabled` da fila e em `opportunities_get` o campo `cartsynced`. Uma oportunidade com `cartsynced` é o carrinho **vivo** de um atendimento em curso.

---

## 12. FAQ — Perguntas frequentes

### Q1. Em quais filas o Carrinho Sincronizado funciona?

Em três famílias: WebChat V2 (`type=26`), catálogo sincronizado local (Facebook `2`, Telegram `3/11`, WhatsApp MD `5`, WhatsApp Cloud API `10/21`, Instagram `12`, Genérica 2 `24`) e telefonia (convencional `0` ou com URA `22`). Fora dessas, os campos são ignorados.

### Q2. Por que o carrinho não aparece na fila de telefonia?

Porque em telefonia não há tela do cliente. O carrinho pertence à ligação e é montado pelo agente no painel do telefone (e, com URA, pelo fluxo e pelo assistente de voz). Nesse caso `productgroups` é obrigatório, e `localcatalogenabled`, `syncedcartclientconvert`, `syncedcartclientattach` e `syncedcartautoorder` não se aplicam.

### Q3. Liguei o carrinho mas nenhum produto entra. O que verificar?

Três coisas: (1) `productgroups` vazio — sem grupo, o carrinho recusa todos os produtos; (2) funil e etapas zerados — `syncedcartpipeline`/`syncedcartstage`/`syncedcartorderstage` precisam apontar IDs válidos e diferentes; (3) no WebChat V2, `catalogenabled=0` deixa o cliente sem por onde abrir o carrinho.

### Q4. Posso editar os itens de um carrinho sincronizado pela API/MCP?

Não. Numa oportunidade com `cartsynced=true`, `opportunities_update` ignora `products` e `freight`. O sistema é o dono do ciclo de vida e propaga as mudanças para as duas telas.

### Q5. O que acontece se eu desligar o catálogo local ou tirar o último grupo?

O catálogo publicado **derruba** e os links de catálogo já enviados aos clientes ficam **inválidos**. Numa fila de URA, tirar o último grupo deixa o carrinho ligado e sem nada que possa entrar nele.

### Q6. O que significa `cartlocked=1` numa oportunidade?

Que o carrinho (produtos + frete) está bloqueado: `products` e `freight` são ignorados por `opportunities_update`, e só os elementos de URA/automação de produto conseguem alterá-los.

### Q7. Por que o desconto "sumiu" na tela do atendente?

O desconto de cada linha tem duas metades que se somam (usuário + sistema). A metade do usuário pode estar bloqueada por política — isso é bloqueio, não defeito. Verifique também se a automação de mudança (`syncedcartchangeautomation`) não foi desligada, o que desativa a conferência de preço em silêncio.

### Q8. A fila dona do carrinho numa ligação pode mudar?

Não. Numa chamada que atravessa URA e depois fila convencional, a dona é a **primeira** por onde passou com a função ativa e configuração válida, e não é substituída. Editar os campos noutra fila não altera o carrinho de uma ligação em curso.

### Q9. O atendente também perdeu o botão de fechar pedido. É esperado?

Sim, se `syncedcartconvertdisabled=1`: a chave bloqueia a conversão para todos os perfis e a recusa acontece no servidor, então não é falta de permissão do usuário. Se a intenção era bloquear apenas o visitante, use `syncedcartclientconvert=0`; se era só tirar o botão do painel, use `syncedcartpanelconvert=0`. Para devolver a conversão a todos, volte `syncedcartconvertdisabled` para `0`.

---

## 13. Glossário de códigos de tipo de fila

| type | Canal | Carrinho Sincronizado |
|---|---|---|
| `0` | Telefonia / voz convencional | Sim (exige `productgroups` ) |
| `2` | Facebook | Sim (catálogo local) |
| `3` / `11` | Telegram | Sim (catálogo local) |
| `5` | WhatsApp MD | Sim (catálogo local) |
| `10` / `21` | WhatsApp Cloud API | Sim (catálogo local) |
| `12` | Instagram | Sim (catálogo local) |
| `22` | Telefonia com URA | Sim (exige `productgroups` ) |
| `24` | Genérica 2 | Sim (catálogo local) |
| `26` | WebChat V2 | Sim (exige `catalogenabled` ) |

---

## 14. Novidades relacionadas (v14.x)

O Carrinho Sincronizado não apareceu sozinho: veio acompanhado de mudanças no catálogo, nos assistentes e nos canais. Esta seção reúne os itens ligados ao carrinho divulgados pela Habilis nos **Comunicados de Versões (doc oficial)**. Nada aqui é inferido — o texto abaixo segue o que foi comunicado; onde a nota oficial não detalha algo, isso é sinalizado no próprio item.

| Versão | Novidade ligada ao carrinho |
|---|---|
| `14` (14/07/2026, beta) | Nova fila de WebChat com suporte a catálogo, carrinho, formulários personalizados, flow, carrossel, pedido e mídias. É o novo padrão de fila WebChat ( `type=26` ) — a base onde o Carrinho Sincronizado roda no App Web. A fila antiga segue disponível, mas não pode mais ser criada, e não há conversão de uma na outra. |
| `14.1.4` (03/09/2026, grupo de testes/parceiros) | Nova funcionalidade de carrinho sincronizado: cria automaticamente oportunidades e sincroniza os produtos com um carrinho externo no catálogo. |
| `14.1.4` | Novos campos no cadastro de produtos no catálogo. (A nota de versão não enumera quais campos — ver incertezas ao final da seção.) |
| `14.1.4` | Anexar arquivos ao cadastro do produto pelo feed de importação ou por arquivo CSV / XML. |
| `14.1.4` | Novos presets nos assistentes, incluindo um preset para gestão de atendimento e carrinho e para envio de mensagens especiais. |
| `14.1.4` | Follow-up automático: o assistente que atende atendimento externo passou a fazer follow-up automático quando o carrinho sincronizado está ativo. |
| `14.1.4` | Mensagens com botões em filas WAMD2 e WAMD3 (canal não oficial). Detalhe em Canais WhatsApp e Meta. |

### 14.1. Carrinho sincronizado: oportunidade automática + carrinho externo no catálogo

A v14.1.4 é a versão que introduz o recurso descrito neste capítulo. O comunicado o resume como a funcionalidade que **cria automaticamente oportunidades** e **sincroniza os produtos com um carrinho externo no catálogo**. Isso é exatamente o comportamento documentado nas seções 1, 4 e 6: o carrinho deixa de ser estado local e passa a ser a aba de produtos de uma oportunidade de CRM, alimentada pelo catálogo vinculado à fila.

### 14.2. Catálogo: novos campos e anexos por feed

Duas mudanças tocam diretamente o catálogo que o carrinho consome:

- **Novos campos no cadastro de produtos.** O comunicado registra a existência de novos campos, mas não lista quais. Os campos hoje expostos pelo servidor MCP em `products_list` / `products_get` incluem, entre outros, `alternativename` (nome comercial), `activeingredient` (princípio ativo), `msregistry` (registro MS), `internalcode`, `gtin`, `brand`, `offertext` e `alternativeproducts` — trate essa lista como referência do estado atual, não como a enumeração oficial do que entrou na v14.1.4.
- **Anexos ao produto por feed/CSV/XML.** A v14.1.4 permite **anexar arquivos ao cadastro do produto pelo feed de importação ou por arquivo CSV / XML**. Isso atualiza o que o capítulo de **Catálogo de Produtos** descrevia: lá os arquivos do produto eram apresentados como enriquecimento feito só no sistema, não alimentados por feed. Com a v14.1.4, o feed passa a poder trazer também esses anexos.

### 14.3. Preset de assistente para gestão de atendimento e carrinho

Entre os novos presets de assistentes da v14.1.4 está um voltado a **gestão de atendimento e carrinho** (ao lado do preset de envio de mensagens especiais). Preset é um ponto de partida pronto: ao criar/configurar um assistente, o preset já traz a configuração pensada para esse uso, reduzindo o trabalho de montar o assistente do zero. Os presets de assistentes anteriores já apareciam desde a v14 (dados de atendimentos e mensagens) e a v14.1 adicionou capacidades como subagentes e busca de ferramentas — o preset de carrinho é a evolução voltada ao fluxo de vendas.

### 14.4. Follow-up automático do assistente no atendimento externo

Na v14.1.4, o assistente que atende **atendimento externo** ganhou a capacidade de fazer **follow-up automático quando o carrinho sincronizado está ativo**. Em outras palavras: com o carrinho ligado na fila, o assistente de IA passa a retomar/reengajar o atendimento sozinho, apoiado no estado do carrinho (a oportunidade-carrinho viva), em vez de depender de o agente lembrar de retomar. O comunicado não detalha o gatilho exato nem a cadência do follow-up (ver incertezas).

> **Linha do tempo da 14.1 (contexto):** a `14.1.4` foi liberada em **03/09/2026** ao grupo de testes/parceiros e descrita como a *versão final da 14.1 em termos de funcionalidades* (só correções viriam depois). A `14.1.9`, em **15/09/2026**, marcou a liberação da **14.1 para todos os clientes** — sem novidades, apenas ajustes e otimizações internas. A `14.1.10`, em **18/09/2026**, liberada a todos os clientes, não trouxe item novo de carrinho; trouxe **delay e agregação de mensagens em filas Cloud API** para redução de custos (ver Canais WhatsApp e Meta).

> **Incertezas assumidas nesta seção:**
>
> - O comunicado da v14.1.4 cita “novos campos no cadastro de produtos”, mas **não diz quais**. Não invente nomes: confirme na tela de Catálogo da versão instalada e, se necessário, em `products_get`.
> - O termo **“atendimento externo”** não é definido na nota; entende-se como o atendimento conduzido pelo assistente fora do fluxo interno padrão, mas confirme o escopo na configuração do assistente.
> - O gatilho e a cadência do **follow-up automático** não são detalhados na versão divulgada.
> - Datas e estados (“grupo de testes”, “todos os clientes”) refletem os comunicados oficiais consultados; a disponibilidade pode variar por instância.

---

# Tabelas de Preço

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/tabelas-de-preco.html*

**Resumo.** Um mesmo produto pode ter preço, promoção, disponibilidade, estoque e texto de oferta diferentes por canal de venda — e a tabela certa acompanha o atendimento e a oportunidade até o pedido.

## 1. Quando usar uma tabela de preço

O cadastro do produto guarda um preço. A tabela de preço guarda *o preço daquele produto para um contexto*: a loja, o atacado, o contrato, a campanha. Quem atende escolhe a tabela (ou o fluxo escolhe) e tudo o que o atendimento mostra — carrinho, catálogo do WebChat, respostas do assistente, variáveis de produto — passa a usar os valores daquela tabela.

| Cenário | Como fica |
|---|---|
| Rede com preço diferente por loja | Uma tabela por loja ( `loja_1`, `loja_2` ) com a linha de cada produto; o cliente que escolhe a loja no atendimento recebe os preços dela. |
| Atacado e varejo no mesmo catálogo | Duas tabelas; o fluxo decide pela quantidade mínima ou pelo cadastro do cliente. |
| Contrato com preço negociado | Tabela por contrato, identificada pelo ID interno que já existe no ERP — a integração não precisa traduzir código. |
| Campanha com preço promocional | Tabela ativa só durante a ação; ao desativar, quem já estava usando volta aos preços gerais e ninguém novo entra nela. |
| Item que não é vendido em certa praça | Produto sem linha na tabela e a tabela com a política “indisponível”: ele aparece como indisponível, sem sumir do catálogo. |

> **Tabela não é catálogo.** Ela não cria produto nem muda a lista de itens: define, para os produtos que já existem, os valores que valem naquele contexto. Criar produto continua sendo no catálogo.

## 2. Onde fica na tela

O cadastro fica em **Configurações › Tabelas de preço**. A lista mostra as tabelas na ordem de exibição, com o contador de uso do plano (o teto é de 200 tabelas por instância).

*Figura: A tela abre na aba **Catálogo**, com o contador de tabelas cadastradas contra o teto. Sem nenhuma tabela, aparece “Nenhuma tabela de preço cadastrada” — e é justamente esse o estado em que a plataforma usa apenas os preços gerais do produto.*

A aba **Adicionar** abre o formulário de criação:

*Figura: O aviso do topo (“o código não pode ser alterado depois de criado”) vale para sempre: o código nomeia as colunas da importação e é por ele que o fluxo e a API apontam para a tabela. Os demais campos — nome, ID interno, moeda, ordem e política — podem ser editados depois.*

## 3. Campos do cadastro

| Campo | Regra | Para que serve |
|---|---|---|
| Nome | Obrigatório, até 80 caracteres | Rótulo que o atendente vê ao escolher a tabela. |
| Código | Obrigatório, minúsculas sem acento, números e sublinhado, até 40 caracteres. Imutável. | Identificador técnico. Nomeia as colunas da importação ( `price_<código>` ) e é a chave em `priceTables` na API de produtos. |
| ID interno | Opcional, texto livre até 100, não precisa ser único | Identificador da tabela no ERP. A integração e as automações podem apontar por ele em vez do código. |
| Moeda | Código ISO de 3 letras (ex.: `BRL`, `USD` ); vazio = a moeda de cada produto | Permite tabela em moeda diferente do cadastro geral. |
| Ordem | Inteiro | Posição na lista de escolha. |
| Produto sem preço nesta tabela | Usar dados gerais (padrão) ou Indisponível | É a política para o produto que não tem linha na tabela. “Usar dados gerais” herda preço, estoque e oferta do cadastro; “Indisponível” marca o item como fora de venda naquele contexto. |
| Ativa | Ligado por padrão | Desativada, a tabela não pode ser escolhida em novos atendimentos e quem já a usava passa a ver os preços gerais. As linhas dos produtos são mantidas. |

## 4. Preços por produto

Cada linha liga um produto a uma tabela e pode definir cinco coisas de forma independente: `price`, `salePrice`, `available` (0/1), `qty` (aceita negativo) e `offerText`. Campo não definido na linha **herda** o cadastro geral — é assim que se monta uma tabela em que só o preço muda.

```
{
  "id": 1234,
  "priceTables": {
    "loja_1": {"price": 89.90, "salePrice": 79.90, "available": 1, "qty": 12, "offerText": "Leve 2, pague 1"},
    "atacado": {"price": 69.90, "qty": 480}
  }
}
```

- Na **escrita** ( `products_create`, `products_update` ) o preço vai em decimal — `89.90` — e é gravado em centavos.
- Na **leitura** ( `products_get` ) o mesmo preço volta **em centavos** ( `8990` ), junto com `id`, `name` e só os campos que a linha realmente define. Ausente = herda o geral.
- `priceTables` em `products_update` é sempre *patch*: só as tabelas e campos enviados mudam; `null` na tabela remove a linha do produto, `null` no campo volta a herdar. Para substituir tudo de uma vez, use `priceTablesReplace: true` (tabela ausente é removida; `{}` limpa todas as linhas).
- A importação de produtos ganha uma coluna por tabela: `price_<código>`, `sale_price_<código>`, `availability_<código>`, `qty_<código>` e `offer_text_<código>` — também aceitas com prefixo de namespace ( `g:price_<código>` ) e, no XML, como tag. Coluna ausente preserva o valor atual; **célula vazia remove** o dado daquela tabela.

## 5. Como a tabela chega ao atendimento

São quatro caminhos, e eles podem se combinar. O que define qual vale é o último que agiu.

| Caminho | Como funciona | Configuração envolvida |
|---|---|---|
| Atendente, pelo chip Tabela de preço do atendimento | O agente escolhe a tabela do atendimento. Administrador e supervisor da fila sempre podem; o agente só com a permissão ligada. | `allowagentpricetable` na fila |
| Fluxo de URA ou automação | O elemento `setPriceTable` aplica a tabela no meio do fluxo, inclusive a partir de uma variável. | Elemento tipo 157 + variáveis `chat_pricetable_*` |
| Integração do site (WebChat V2) | O site informa a tabela (código ou ID interno) ao abrir o widget e ela é aplicada ao atendimento, se existir e estiver ativa — só enquanto ninguém a tiver trocado. | `acceptintegrationpricetable` na fila (só WebChat V2) |
| Oportunidade / API | `opportunities_update` com `priceTable` troca a tabela da oportunidade; exige a permissão “Alterar tabela de preço” do funil. | Permissão do funil |

> **Carrinho travado exige confirmação — menos no fluxo.** Quando o carrinho está travado, o atendente precisa digitar o nome da tabela de destino para confirmar a troca (na API, o campo `confirmText` carrega esse nome; `GERAL` quando o destino são os preços gerais). O elemento de fluxo não pede confirmação: ele repreça o carrinho direto e registra a troca no histórico da oportunidade. Itens que não existem na tabela nova continuam no carrinho, marcados como indisponíveis.

## 6. A tabela no fluxo: elemento setPriceTable

Na paleta do editor o elemento aparece como **Definir tabela de preço** (`setPriceTable`, tipo 157). Tem saída única: o fluxo segue sempre e o desfecho fica nas variáveis. Ele aceita o código, o id numérico ou o ID interno da tabela — e aceita variável, que é o que permite decidir pelo perfil do cliente.

```
aplica_tabela: setPriceTable priceTable="{{tabela_do_cliente}}" resultVariableName="tabela"
confere: varCondition value="{{tabela_error}}" {
  case falhou conditionOperator="!=" conditionValue="" {
    aviso: message text="A tabela de preço informada não está disponível."
  }
  else {
    segue: message text="Tabela aplicada: {{chat_pricetable_name}}."
  }
}
```

- `applyToOpportunity` já vem ligado ( `1` ): a tabela também vai para a oportunidade em contexto — o carrinho sincronizado do atendimento e, numa automação sobre oportunidade, a oportunidade da automação. Use `0` para valer só no atendimento.
- Vazio, `0` ou `geral` devolve o atendimento aos preços do cadastro — é o mesmo que o atendente escolhe no chip como **Geral (preços do cadastro)**.
- `resultVariableName` é opcional: recebe o id da tabela aplicada ( `0` = geral) e, com o sufixo `_error`, o motivo da falha.
- A tabela vigente aparece nas variáveis de sistema `chat_pricetable_id`, `chat_pricetable_code`, `chat_pricetable_name`, `chat_pricetable_internalid` e `chat_pricetable_currency` — e, na oportunidade, nas equivalentes `opportunity_pricetable_*`.
- Vale também em URA telefônica: a ligação carrega o carrinho e o assistente de voz usa a mesma tabela.
- Na aba de teste do editor, a tabela vale para o atendimento de teste; nenhuma oportunidade real é afetada.

| Erro em `tabela_error` | Significado |
|---|---|
| `PRICE_TABLE_NOT_FOUND` | Código, id ou ID interno não cadastrado. |
| `PRICE_TABLE_DISABLED` | A tabela existe, mas está desativada. |
| `NO_TARGET` | Automação sem atendimento e sem oportunidade em contexto. |
| `APPLY_FAILED` | Falha ao aplicar (registro do histórico, repreço do carrinho). |

## 7. Exemplo completo: da tabela ao preço no carrinho

O caso: uma rede tem preço de varejo e preço de atacado. O cliente informa o CNPJ no início do atendimento, o fluxo procura o cadastro e aplica a tabela de atacado quando for cliente corporativo.

1. **Crie as duas tabelas** — `varejo` e `atacado` — com a política “usar dados gerais” (assim só o que for diferente precisa de linha).
2. **Defina as linhas** por produto. Pela API:
  ```
  products_update {"id": 880, "priceTables": {"atacado": {"price": 12.50, "qty": 500}}}
  ```
3. **Na URA da fila**, peça o documento, consulte o cadastro e decida:
  ```
  define_tabela: jscode code="vars[\"tabela_do_cliente\"] = vars[\"cliente_corporativo\"] * 1 ? \"atacado\" : \"varejo\""
  aplica: setPriceTable priceTable="{{tabela_do_cliente}}" resultVariableName="tabela"
  ```
4. **Confira o efeito**: o catálogo do WebChat V2, o carrinho e as respostas do assistente passam a usar o preço da tabela; os itens sem linha herdam o cadastro geral.
5. **Ajuste a permissão**: se o agente também puder trocar a tabela durante a conversa, ligue `allowagentpricetable` na fila; sem isso, só administrador e supervisor trocam.
6. **Feche o pedido** e confira na oportunidade que a tabela usada ficou registrada — as oportunidades fechadas guardam o id histórico, mesmo que a tabela seja excluída depois.

## 8. Pela API e pelo MCP

| Ferramenta | O que faz |
|---|---|
| `price_tables_list` | Lista as tabelas na ordem de exibição, com `usage` (quantos produtos têm linha em cada uma) e o teto do plano. |
| `price_tables_get` | Uma tabela por `id` ou por `code`, com o uso. |
| `price_tables_create` | Cria com `code` e `name` obrigatórios. Os preços por produto entram depois, em `products_update` ou pela importação. |
| `price_tables_update` | Edita nome, ID interno, moeda, política, ativação e ordem. Mudar o `code` é recusado ( `PRT_006` ) — ele é imutável. |
| `price_tables_delete` | Exclui sem desfazer. Em segundo plano remove a linha da tabela de todos os produtos; oportunidades abertas voltam ao cadastro geral, as fechadas guardam o id histórico e os atendimentos passam a usar o geral. Com produtos usando a tabela, exige `confirm: true`. |

> **Para suspender, não exclua.** `price_tables_update {"id": 7, "enabled": 0}` tira a tabela de circulação na hora — ninguém novo entra nela e quem já usa vê os preços gerais — mantendo as linhas dos produtos para quando a ação voltar. Excluir apaga as linhas e não tem desfazer.

As tabelas também são lidas pelo fluxo e pelas automações: `automations_get_system_data ["price_tables"]` devolve id, código, nome, ID interno, moeda e política de cada uma — é a lista para preencher o `priceTable` do elemento e as chaves de `priceTables` nos itens do catálogo.

## 9. Limites e cuidados

- **200 tabelas** por instância. O contador da tela mostra o consumo.
- **Código imutável:** renomear exige criar outra tabela e migrar as linhas. Pense no código como contrato, não como rótulo.
- **Tabela desativada não é tabela inexistente:** ela continua na lista, mas não pode ser aplicada e não resolve preço — o produto cai no geral.
- **Ordem de resolução:** linha do produto na tabela → política da tabela (geral ou indisponível). Preço promocional, quando existe, é o que o cliente vê.
- **Moeda por tabela** vale para os valores daquela tabela; produto sem moeda própria usa a da tabela.
- **Histórico:** a troca de tabela fica registrada na oportunidade, com quem trocou e quando — é o rastro para conferir por que um pedido saiu com aquele preço.

---

# Catálogo de Produtos

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/base/config/cataloglist/index.html*

**Resumo.** Alimente o catálogo do sistema e do WhatsApp (Meta), conecte ao número e transforme o atendimento em uma máquina de vendas.

> **Base deste capítulo:** tutorial oficial da Habilis Sistemas — “Catálogo de Produtos no WhatsApp: Tutorial Completo da Nova Ferramenta” (Versão 11 do sistema, 33 min). As capturas abaixo são frames reais do vídeo.

*Figura: Acesso ao módulo: Configurações → Cadastros → Catálogo de Produtos.*

## 1. Visão geral

O **Catálogo de Produtos** é a ferramenta que permite cadastrar, importar e gerenciar produtos, conectá-los ao catálogo do WhatsApp (Meta Business Suite) e enviá-los durante os atendimentos. Com ele o agente envia produtos diretamente do chat e recebe pedidos prontos pelo carrinho do aplicativo do WhatsApp.

O módulo possui **duas visões**:

- **Produtos** — cadastro e lista dos itens.
- **Grupos** — agrupamento lógico dos produtos (um grupo é vinculado a uma fila).

Para utilizar os produtos no WhatsApp é obrigatório criar um **grupo de produtos** e depois **vincular esse grupo a uma fila**.

## 2. Fonte da verdade: de onde vêm os produtos

Antes de qualquer configuração, defina a **fonte da verdade** — a origem das informações de cadastro dos produtos. A ideia é manter a consistência em vários pontos (sistema, catálogo da Meta), tendo uma única referência.

| Cenário | Fonte da verdade | Como funciona | Recomendado para |
|---|---|---|---|
| Cenário 1 | ERP / e-commerce | Os produtos vêm de um ERP ou plataforma de e-commerce e mantêm o sistema e o catálogo da Meta atualizados via feed (CSV/XML). | Sempre o preferido — varejo convencional, muitos itens, controle de estoque. |
| Cenário 2 | Sistema (cadastro manual) | Você cadastra e gerencia todos os produtos manualmente no sistema e alimenta a Meta a partir de um feed gerado nele. | Poucos itens, alterações raras, sem controle de estoque (serviços e indústria). Ex.: cardápio de uma pizzaria. |
| Cenário 3 | ERP legado + enriquecimento no sistema | O ERP legado (offline) é a fonte da verdade; os dados são importados no sistema, o cadastro é enriquecido (ex.: fotos) e o sistema vira o feed para a Meta. | ERPs legados que não geram links e não fornecem fotos dos itens. |

O **feed** é um arquivo CSV ou XML (formato Google ou Meta) usado para importar e atualizar o cadastro dos produtos. A maioria dos ERPs gera arquivo compatível; as plataformas de e-commerce, em geral, também.

> **Dica:** mesmo no cenário 2 (pizzaria, por exemplo), se existir a opção de usar o sistema de gestão como fonte (cenário 1), prefira sempre o cenário 1 para reduzir atritos e problemas de consistência.

## 3. Criando um grupo de produtos

Na aba **Grupos**, clique em adicionar e dê um nome ao grupo (ex.: “Produtos de informática”). O grupo é o vínculo entre os produtos e a fila de atendimento.

## 4. Cadastro manual de produtos (Cenário 2)

Na aba **Produtos**, clique em **Adicionar**. Os campos seguem a mesma estrutura do catálogo da Meta, com poucos campos adicionais específicos do sistema.

*Figura: Formulário de cadastro manual: campos padrão (Tamanho, Quantidade em estoque, Categoria, Cor, Material, ID do grupo de itens) e seções Fotos, Arquivos, Formulários e Grupos.*

| Seção / Campo | Descrição |
|---|---|
| Código interno | Campo-chave: deve ser igual ao campo ID do produto no catálogo da Meta. Idealmente, contém o ID do produto na fonte da verdade (ex.: ID 1000 no ERP). |
| Arquivos | Anexos complementares ao item (ex.: manual de usuário de uma TV, bula de medicamento). Não são enviados à Meta nem alimentados por feed — são enriquecimento feito no sistema. |
| Formulários | Seleciona formulários personalizados pré-cadastrados. Quando o produto entra no carrinho de uma oportunidade, os formulários são acrescentados à oportunidade no CRM (ex.: formulário de reparo de motor pedindo marca, modelo, quilometragem). |
| Grupos | Vincula o produto a um grupo de produtos. |
| Fotos | Imagem do produto (obrigatória para a Meta — ver seção 7). |

> **Campos próprios do catálogo:** além dos campos padrão, o cadastro de produtos aceita campos adicionais — voltagem, garantia, composição, aplicação. Eles são criados uma vez e passam a valer para todos os produtos, com coluna própria na importação (`extra_<chave>`) e visibilidade controlada para o assistente de IA. O passo a passo está em Campos Adicionais de Produto.

## 5. Importação de produtos (Cenário 1)

No botão **Importar**, escolha entre **arquivo** ou **URL**:

- **Arquivo** — importação manual de CSV/XML exportado (ERP legado, por exemplo).
- **URL** — feed online (e-commerce/ERP na nuvem) com atualização automática regular.

Passos: selecione o **formato** (Google ou Meta), a **estrutura** (CSV/XML), o arquivo, o **grupo** onde os produtos serão criados e clique em **Importar**. A importação pode levar de alguns segundos até vários minutos (o sistema baixa as fotos e cadastra os itens).

*Figura: Produtos importados via CSV: colunas ID, Foto, Nome, Descrição, Cd. Int. (código interno), GTIN, Valor, Valor Rec., Estoque e Ações.*

> **Atenção:** após a importação, a maioria dos campos fica bloqueada para edição — a atualização deve ser feita novamente por importação, garantindo a consistência do cadastro. Permanecem editáveis: **desconto** máximo aplicável, **arquivos**, **formulários**, associação a **grupos** e a **foto** (apenas se o produto não veio com foto do feed).

## 6. Enriquecendo cadastros de ERPs legados (Cenário 3)

ERPs legados offline não fornecem as fotos (a coluna de foto do CSV precisa de um **link**). Nesse caso: importe os dados no sistema, **adicione as fotos no sistema** e use o sistema como feed para a Meta. As atualizações seguintes da fonte da verdade virão basicamente para atualizar disponibilidade e preço.

## 7. Requisitos obrigatórios da Meta

Para o produto ser aceito e exibido no catálogo do WhatsApp, é obrigatório ter:

- **Nome**
- **Descrição**
- **ID**
- **Preço**
- **Foto**

Os demais campos (cor, marca, gênero) são opcionais. Produtos com problema de cadastro não aparecem no catálogo do WhatsApp, mas aparecem no catálogo da Meta sinalizados como “produtos com problema”.

## 8. Meta Business Suite: criando e alimentando o catálogo

No Business Suite da conta onde o número está vinculado, acesse **Fontes de dados → Catálogos**. Clique em **Adicionar → Create a new catalog** (ou use um catálogo existente — não é necessário um catálogo exclusivo para WhatsApp).

- Escolha **produtos online** (portfólio empresarial) e dê um nome (ex.: “Produtos do WhatsApp”).
- Pixel de rastreio não é necessário.
- Selecione **conectar a um feed de dados**: use URL ou carregue o arquivo do computador.

*Figura: Meta Business Suite (Gerenciador de Comércio): catálogo “Produtos do Whatsapp” com itens sincronizados.*

## 9. Conectando o catálogo ao número do WhatsApp

1. **Anote o ID do catálogo** (seção “identificação do catálogo” ou na barra de endereços do navegador) — será usado na configuração do sistema.
2. No **Gerenciador do WhatsApp**, na visão geral, clique sobre o número.
3. Vá em **Catálogo → Escolher um catálogo**, selecione o catálogo e clique em **Conectar catálogo**.
4. Certifique-se de que as duas opções exibidas estão **ativadas**.

> **Atenção:** um catálogo só pode ser associado a **um único número** de WhatsApp. Para vários números com os mesmos produtos, crie vários catálogos (podem usar o mesmo feed) e associe cada um a um número.

## 10. Verificando erros e políticas comerciais

Após a importação, use o filtro **Problemas** do catálogo para revisar os itens (ex.: “Link da imagem não fornecido”, “Violações de política”).

*Figura: Filtro de problemas: 1 item com “Link da imagem não fornecido”. Produtos fora da política comercial da Meta podem ser rejeitados.*

> **Política comercial:** produtos proibidos (ex.: medicamentos com prescrição) não podem ser vendidos pelo WhatsApp. Revise os itens antes de importar — se a Meta deixar passar um produto proibido, o número pode ser **banido** por violação da política comercial.

## 11. Gerando o link de feed do sistema (atualização automática)

1. No sistema, em **Grupos**, clique em **Links de acesso ao feed**.
2. Clique em **Criar link de acesso** e copie o link gerado.
3. No catálogo da Meta, clique em **Adicionar arquivo de dados** e escolha **URL**.
4. Em **Atualizar seu feed de dados** (atualização, não cadastro/substituição), configure a frequência (ex.: semanal, sexta-feira) e a moeda (Real brasileiro).

Assim, itens enriquecidos no sistema (ex.: produto sem foto corrigido) são propagados para a Meta automaticamente.

## 12. Configuração final no sistema: vinculando o catálogo à fila

No sistema, acesse **Filas**, expanda a fila da **Cloud API** e abra a aba **Catálogo e produtos**:

1. Clique em **Configurar catálogo** e cole o **ID do catálogo** da Meta. Os dois indicadores devem ficar habilitados (verdes).
2. Defina se o **carrinho** fica visível/habilitado ou oculto (oculto: o cliente vê os itens, mas não pode adicioná-los ao carrinho nem enviar pedidos).
3. Em **Grupos de produtos vinculados**, selecione o grupo que compartilha os produtos do catálogo da Meta (ex.: Informática).
4. Em **Grupos de produtos fora do catálogo**, selecione grupos não presentes no catálogo da Meta: aparecem para consulta do agente, mas não podem ser enviados no chat nem aparecem para o cliente. Disponível também em filas que não são Cloud API.
5. Clique em **Salvar**.

*Figura: Fila Cloud API → aba “Catálogo e produtos”: botão Configurar catálogo, grupos vinculados (Informática) e grupos fora do catálogo.*

> **Propagação:** depois de configurado, o catálogo pode levar de **30 a 40 minutos** para aparecer para os clientes no número da empresa. Se não aparecer de imediato, aguarde e verifique novamente.

## 13. Visão do agente: enviando produtos no chat

Na tela do agente, o botão de **anexos** ganha a opção **Produtos**. Nela o agente pode:

- **Buscar** produtos e visualizar a **ficha** do produto.
- Visualizar **anexos** (ex.: manual do roteador Netgear adicionado no cadastro).
- Com o recurso avançado contratado, **perguntar ao produto** — a IA responde com base na ficha e nos arquivos anexos (ex.: “como configuro o servidor NTP?”; a pergunta em português é respondida em português mesmo com manual em inglês).
- **Selecionar vários produtos** e enviá-los ao cliente.

No WhatsApp do cliente, a mensagem chega com o botão para **exibir os itens** e, se o carrinho estiver habilitado, os botões de **adicionar ao carrinho**. O cliente monta o pedido e envia — o pedido chega no sistema com itens, valores e quantidades.

*Figura: Demonstração: agente envia cards de produtos (“Veja essas opções”) e o cliente monta o carrinho no WhatsApp (pedido de 2 itens, R$ 2.299,80).*

## 14. Pedido, CRM e oportunidade

Do pedido recebido, o agente pode abrir a ficha de cada produto e, se houver oportunidade vinculada ao atendimento, **adicionar os produtos à oportunidade** (na seção de produtos da oportunidade — lembre de salvar/atualizar). Os formulários associados ao produto (seção 4) são acrescentados à oportunidade no CRM.

Consultar produtos, ver a ficha e fazer perguntas funcionam em **qualquer fila**. Enviar produtos e receber pedidos são recursos **exclusivos das filas Cloud API**.

## 15. Automação avançada (Cloud API): fluxo de pedidos com IA

O fluxo de pedidos pode ser automatizado com **gatilhos de mensagem** e fluxos de automação construídos com auxílio de IA:

1. **Gatilho de mensagem** (executado em mensagens recebidas): se a mensagem contém um pedido, a automação cria uma **oportunidade** e adiciona os produtos do pedido ao carrinho da oportunidade (etapa inicial, ex.: “Pedido recebido”).
2. **Automação ao mudar de etapa**: quando a oportunidade confirma o pedido, o sistema **envia o pedido pelo WhatsApp** com **link de pagamento** (ou código Pix) para o cliente.
3. **Automação de confirmação**: quando o pagamento é confirmado (via **webhook/captura** ou manualmente), o sistema **atualiza o status do pedido** (“pagamento efetuado”) e move a oportunidade (ex.: etapa “Aguardando separação”).

*Figura: Card de pedido no WhatsApp: “Pedido feito no catálogo”, 2 itens, subtotal R$ 1.649,80, com detalhes e status atualizado.*

> **Observação:** os elementos de pedido (enviar pedido e atualizar status) **não dependem do catálogo**. Na Cloud API, mesmo sem catálogo conectado, é possível enviar o card de pedido desde que os **valores estejam íntegros** (soma dos itens batendo com totais, todos os itens com valor).

> **Na prática:** num cenário real, o link de pagamento viria da integração com o gateway (ou um código Pix gerado), não um link fixo. O tutorial usou link fixo apenas como exemplo.

---

# Campos Adicionais de Produto

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/catalogo-campos-adicionais.html*

**Resumo.** O cadastro de produto traz os campos de fábrica. Quando a operação precisa de mais — voltagem, garantia, composição, aplicação, apelido usado pelo cliente — o dado passa a existir aqui, e daqui chega ao formulário do painel, à planilha de importação, aos fluxos e à busca do assistente.

> **Escopo:** o campo adicional é criado no *cadastro de produtos da instância*, não por grupo de produtos nem por catálogo. Depois de criado, ele existe para todos os produtos: cada produto pode ter ou não valor nele.

## 1. Para que serve

Três problemas concretos levam a criar um campo adicional:

| Situação | O que o campo resolve | Como costuma ser configurado |
|---|---|---|
| O produto tem especificação que o atendente precisa ver na hora de responder (voltagem, bitola, tamanho da embalagem). | O dado fica no cadastro, ao lado dos demais campos, e aparece no formulário do produto. | Tipo Texto ou Seleção única, com Mostrar na busca de produtos do assistente ligado. |
| O cliente procura por um termo que não está no nome do produto (“capa de chuva para moto”, “pilha palito”). | O termo passa a fazer parte do texto indexado da busca, e o produto é encontrado por sinônimo ou aplicação. | Tipo Texto, com Indexar para a busca semântica ligado. |
| O dado é complementar e o assistente deve poder ler, mas não precisa poluir a lista de resultados (modo de uso, garantia, composição). | O valor aparece só na ficha completa do produto e na pergunta direta ao produto. | Ligar Mostrar na ficha do produto para o assistente e deixar a busca desligada. |
| O ERP manda o produto sem uma informação que o time comercial digitou à mão. | A informação entra por uma coluna própria na planilha, sem mexer no cadastro padrão e sem ser sobrescrita pela carga do feed. | Coluna `extra_<chave>` na importação. |

> **Regra prática para começar:** crie um campo por informação que será preenchida e usada. Campo criado e nunca preenchido só ocupa espaço no formulário e não ajuda o assistente — o valor vazio simplesmente não aparece para ele.

## 2. Onde fica na tela

A tela fica junto do catálogo: em **Configurações › Catálogo** há o atalho para **Campos adicionais de produto**, e o botão *Catálogo* no alto da página devolve para o cadastro. No topo, três contadores dizem o quanto do limite já foi usado:

- **campos** — quantos já existem (teto de 100);
- **indexados** — quantos entram na busca semântica (teto de 20);
- **na busca do assistente** — quantos aparecem na lista de resultados da busca (teto de 10).

*Figura: A tela de cadastro: os contadores no topo (campos, indexados, na busca do assistente) são o jeito mais rápido de saber se ainda há espaço antes de planejar um campo novo.*

Na lista, os campos aparecem na ordem de exibição definida em cada um. A ordem também pode ser ajustada depois, sem afetar os valores já gravados.

## 3. O diálogo de cadastro

O diálogo **Novo campo adicional** avisa de saída: *“A chave e o tipo não podem ser alterados depois de criados.”* Vale levar isso a sério — mudar de ideia sobre o tipo significa criar outro campo e preencher de novo.

*Figura: O diálogo completo. O bloco *Assistente de IA* fica dentro do próprio cadastro do campo: quem decide o que a IA vê não precisa de outra tela.*

| Campo | O que preencher | Efeito |
|---|---|---|
| Nome | Rótulo exibido, de 1 a 60 caracteres, sem dois-pontos e sem quebra de linha. | É o texto que aparece no formulário do produto e também o nome com que o campo é apresentado à IA. |
| Chave | Letras minúsculas sem acento, números e sublinhado, começando por letra, até 40 caracteres (ex.: `voltagem` ). | Vira a coluna `extra_<chave>` da importação e a chave do objeto `extradata` na API. Imutável. |
| Tipo | Um dos oito tipos da seção 4. | Define o que é aceito e como o valor volta. Imutável. |
| Descrição | Texto de ajuda, até 255 caracteres. | Aparece como dica abaixo do campo no cadastro do produto. |
| Obrigatório no cadastro do produto | Liga ou desliga. | Vale só para o formulário do painel: importação, fluxos e integrações não exigem o campo. |

> **Aviso que a própria tela mostra:** “O valor deste campo fica visível a todos os agentes do painel que consultam o produto.” Não use campo adicional para dado que não deve circular entre atendentes — custo de compra, margem, nome do fornecedor.

## 4. Os oito tipos

Cada tipo tem um código usado pela API e um conjunto próprio de valores aceitos:

| Código | Tipo | O que aceita | Formato gravado |
|---|---|---|---|
| `1` | Texto | Até 500 caracteres. | Texto. |
| `2` | Texto longo | Até 4.000 caracteres — composição, modo de uso, observações. | Texto. |
| `3` | Inteiro | Número sem casas decimais. | Número inteiro. |
| `4` | Decimal | Número comum, não em centavos e sem semântica de moeda — diferente de `value` / `saleprice` do produto. | Número decimal. |
| `7` | Data | `AAAA-MM-DD` ou `DD/MM/AAAA`. | Data em `AAAA-MM-DD`. |
| `10` | Seleção única | Um texto entre as opções cadastradas. Maiúsculas e acentos são ignorados na comparação. | O texto na forma em que a opção foi cadastrada. |
| `11` | Seleção múltipla | Até 50 itens entre as opções; também aceita um texto com os itens separados por `\|`. | Lista de textos. |
| `12` | Sim/Não | `true` / `false`, e também `sim` / `não`, `s` / `n`, `1` / `0` e `yes` / `no`. | Verdadeiro ou falso. |
| `14` | URL | `http` / `https`, até 2.048 caracteres, sem usuário e senha na URL e sem parâmetros `#omni-`. | Texto da URL. |

Os tipos 10 e 11 exigem a lista de opções: de 1 a 200 opções distintas, de até 100 caracteres cada, sem o caractere `|`. Trocar a lista depois não migra valor nenhum — o valor antigo fica como está, mesmo que não esteja mais entre as opções.

> Não existe tipo “moeda”. Preço continua sendo preço do produto (`value`, `saleprice`) e, quando muda por canal, assunto de tabela de preço — não de campo adicional.

## 5. Preencher no cadastro e na importação

**No painel**, o campo passa a aparecer no formulário do produto, na ordem definida. Se estiver marcado como obrigatório, o formulário não salva sem ele; a descrição aparece como dica embaixo do campo.

**Na planilha de importação**, cada campo tem a sua coluna, nomeada `extra_` mais a chave. O cabeçalho de uma planilha com dois campos fica assim:

```
internalcode;name;value;extra_voltagem;extra_garantia_meses
MOT-220;Motor 220 V;1290,00;220;12
MOT-110;Motor 110 V;1190,00;110;12
```

- A coluna existe com o nome exato da chave. Chave `voltagem` → coluna `extra_voltagem`.
- A marcação de obrigatório **não** vale na importação: linha sem o valor entra normalmente, com o campo vazio.
- Os formatos são os do tipo: data em `AAAA-MM-DD` ou `DD/MM/AAAA`, multisseleção separada por `|`, sim/não com as formas aceitas.
- Valor fora das opções de uma seleção é recusado para aquele item — como as demais validações de produto, o item falha e o restante do lote segue conforme o modo de operação.

## 6. Pela API e pelo MCP

No produto, os valores viajam no objeto `extradata`, com a chave do campo como nome da propriedade:

```
POST /products
{
  "internalcode": "MOT-220",
  "name": "Motor 220 V",
  "value": 1290.00,
  "extradata": {
    "voltagem": "220 V",
    "garantia_meses": 12,
    "aplicacao": ["portao social", "portao de garagem"]
  }
}
```

As mesmas chaves aparecem em `products_get` e são aceitas em `products_update`. O cadastro dos campos propriamente dito tem cinco operações:

| Operação | Para que serve |
|---|---|
| `product_extra_fields_list` | Lista os campos na ordem de exibição, com tipo, opções, marcação de obrigatório, as três chaves de IA e `usage` (quantos produtos já têm valor). |
| `product_extra_fields_get` | Um campo, por id ou pela chave. |
| `product_extra_fields_create` | Cria o campo. Exige chave, rótulo e tipo; opções apenas nos tipos 10 e 11. |
| `product_extra_fields_update` | Altera rótulo, descrição, opções, obrigatoriedade, ordem e as chaves de IA. Chave e tipo não mudam. |
| `product_extra_fields_delete` | Exclui o campo e remove os valores (seção 9). |

Recusas de cadastro vêm com código próprio, o que evita adivinhar o motivo:

| Código | Motivo |
|---|---|
| `PEF_001` | Chave inválida (formato ou tamanho). |
| `PEF_002` | Chave em uso — inclusive por um campo excluído cuja limpeza ainda não terminou. |
| `PEF_003` | Tipo inválido. |
| `PEF_004` | Opções inválidas (quantidade, tamanho ou caractere `\|` ). |
| `PEF_005` | Teto atingido — 100 campos, 20 indexados ou 10 na busca do assistente. |
| `PEF_006` | Tentativa de alterar chave ou tipo de um campo existente. |
| `PEF_007` | Rótulo inválido (tamanho, dois-pontos ou quebra de linha). |

> **Planeje a chave antes de criar.** Ela é o contrato com a planilha, com a API e com os fluxos. Renomear rótulo é barato; trocar chave obriga a criar outro campo, copiar os valores e aposentar o antigo.

## 7. Nos fluxos de automação

Nos fluxos, todos os campos aparecem na variável `product_extradata`, independentemente das chaves de IA. Campo sem valor não aparece no objeto — por isso a condição de teste é “diferente de vazio”, e não “igual a vazio”.

```
tem_voltagem: varCondition value="{{product_details.product_extradata.voltagem}}" conditionOperator="not null"
```

Para *gravar* valor em lote, o elemento **Gerenciar produtos do catálogo** (`manageProducts`, tipo 156) aceita os campos adicionais em `extraFields`, pela chave:

```
carga: manageProducts operation="upsert" matchBy="internalcode" inputMode="json" itemsJson="{{api_produtos}}"
```

```
{
  "items": [
    { "internalcode": "MOT-220", "extra": { "voltagem": "220 V", "garantia_meses": 12 } }
  ]
}
```

- Chave ausente não mexe no valor; `null` limpa onde limpar é permitido.
- Campo adicional desconhecido ou valor inválido faz **o item** falhar (cada item é atômico), com `UNKNOWN_EXTRA_FIELD` ou `INVALID_EXTRA_VALUE` na lista de erros.
- A lista de chaves válidas vem de `automations_get_system_data`, na entrada `product_extra_fields`.

## 8. O que o assistente de IA vê

São três decisões independentes, todas desligadas ao criar o campo:

| Opção na tela | O que faz | Teto |
|---|---|---|
| Mostrar na busca de produtos do assistente | O valor aparece em cada produto da lista de resultados, para o assistente comparar e escolher sem abrir a ficha. Indicado para dado curto e decisivo, como voltagem ou tamanho; valores longos são encurtados. | 10 campos |
| Mostrar na ficha do produto para o assistente | O valor aparece quando o assistente abre a ficha completa — por exemplo, para responder a uma pergunta sobre o produto. Indicado para informação complementar. | — |
| Indexar para a busca semântica | O valor passa a contar na busca: o produto é encontrado quando o cliente usa termos que constam no campo (sinônimos, apelidos, aplicações). Indexar não mostra o valor ao assistente. | 20 campos |

As opções se combinam em três estados práticos: **completo** (aparece na busca e na ficha), **só ficha** e **oculto**. A indexação é independente — um campo oculto e indexado serve para recuperação por sinônimo sem nunca ser lido em voz alta pelo assistente. Ligar *busca* liga a *ficha*; desligar a *ficha* desliga a *busca*.

> **O que estiver na busca ou na ficha pode ser repetido ao cliente.** Não marque campo com dado interno. Números, preços, estoques e datas mudam com frequência e não são semânticos: indexá-los só cria resultado errado.

Mudar a indexação — ou o rótulo de um campo indexado — dispara a reindexação em segundo plano dos produtos que têm valor. As demais alterações valem na consulta seguinte do assistente.

## 9. Excluir um campo

A exclusão não é um botão inofensivo: os valores do campo são removidos de **todos** os produtos, em segundo plano e sem desfazer. Enquanto a limpeza roda, a chave fica reservada — criar outro campo com o mesmo nome devolve `PEF_002`.

- Quando algum produto tem valor no campo, a exclusão exige confirmação explícita (a mensagem informa quantos produtos serão afetados).
- Se o campo era indexado, os produtos afetados são reindexados ao fim da limpeza.
- A operação devolve quantos produtos tinham valor, o que serve de registro do impacto.

## 10. Exemplo completo ponta a ponta

Uma loja de automação para portões vende motores de 110 V e 220 V. O cliente pergunta “tem motor para portão basculante?” e o time responde com a garantia. O cadastro padrão não tem nada disso.

1. **Crie três campos** em *Campos adicionais de produto*: `voltagem` (Seleção única, opções `110 V` e `220 V`, busca do assistente ligada), `garantia_meses` (Inteiro, só ficha do assistente) e `aplicacao` (Texto, indexado para a busca semântica).
2. **Confira os contadores**: 3/100 campos, 1/20 indexados, 1/10 na busca. Se o planejamento prevê mais campos indexados do que isso, reveja antes de continuar — o teto é da instância inteira.
3. **Preencha pelo cadastro** de dois ou três produtos, para verificar como o formulário se comporta antes de automatizar: o campo obrigatório bloqueia o salvamento, a descrição aparece como dica.
4. **Leve para a planilha**: acrescente as colunas `extra_voltagem`, `extra_garantia_meses` e `extra_aplicacao` à importação e rode com um lote pequeno.
5. **Confira a cobertura** com `product_extra_fields_list`: o campo `usage` mostra quantos produtos ficaram com valor — é o teste mais rápido de que o cabeçalho da coluna está certo.
6. **Use no fluxo**: quando o cliente informar a voltagem, compare com `{{product_details.product_extradata.voltagem}}` e responda com a garantia de `{{product_details.product_extradata.garantia_meses}}`.
7. **Valide a busca**: pergunte ao assistente pelo termo que só existe em `aplicacao` (“portão basculante”). Se o produto aparecer, a indexação está ativa; se aparecer mas a resposta não citar a aplicação, é porque a indexação não é leitura — para ler, é preciso ligar busca ou ficha.
8. **Revise o que é exposto**: confira na lista quais campos estão em busca/ficha. Qualquer informação que não deva ser dita ao cliente precisa ficar oculta.

## 11. Perguntas frequentes

### Posso mudar a chave ou o tipo de um campo já criado?

Não. Os dois são imutáveis: a alteração é recusada com `PEF_006`. O caminho é criar outro campo com a chave e o tipo corretos, copiar os valores e excluir o antigo — por isso vale planejar a chave antes.

### O campo vale só para um grupo de produtos?

Não. O campo é do cadastro de produtos da instância: depois de criado, aparece para todos os produtos. Quem separa o que é de cada linha é o preenchimento — produto sem valor simplesmente não tem o dado.

### O campo obrigatório trava a importação?

Não. A marcação vale só para o formulário do painel. Importação, fluxos e integrações não exigem o campo, e a linha entra com o valor vazio.

### Quantos campos posso ter?

Cem campos no total, dos quais no máximo 20 indexados para a busca semântica e 10 na busca de produtos do assistente. Os três contadores no topo da tela mostram o consumo.

### Excluí um campo e não consigo criar outro com a mesma chave.

A exclusão remove os valores de todos os produtos em segundo plano. Até a limpeza terminar, a chave fica reservada e a criação devolve `PEF_002`. Aguarde a conclusão e repita.

### O que eu cadastrar aqui pode chegar ao cliente?

Sim, se o campo estiver na busca ou na ficha do assistente — o assistente pode repetir o valor ao conversar. Para dado interno (custo, margem, fornecedor), deixe as três opções desligadas: o valor continua disponível ao painel e às automações, mas não é oferecido à IA.

---

# Documentos a partir de um Modelo

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/documentos-a-partir-de-modelo.html*

**Resumo.** Crie um modelo do Word (.docx) com variáveis do atendimento e gere documentos em DOCX ou PDF — pelo CRM, por uma tarefa ou dentro de uma automação, inclusive disparando um aviso ao cliente.

> **Funciona só no CRM?** Não exatamente. O *cadastro* do modelo fica em **Configurações > Cadastros > Modelos de documentos** e só aparece quando o **CRM está habilitado** na instância (e para Administrador ou quem tem a permissão de editar galeria). Já a *geração* do documento pode ser disparada por três caminhos: uma **oportunidade do CRM**, uma **tarefa** ou uma **automação** (elemento "Gerar documento a partir de um modelo").

## O que é um modelo de documento

É um arquivo do Word (.docx) cadastrado no sistema que serve de molde: dentro dele você escreve o texto e insere **variáveis entre chaves duplas** — por exemplo `{{chat_client_name}}`. Na hora de gerar, o sistema substitui cada variável pelo dado real e entrega o arquivo no formato escolhido (DOCX ou PDF).

- **Arquivo-base:** apenas **.docx**, com até **4 MB**.
- **Formato de saída:** DOCX ou PDF. Mesmo escolhendo PDF, o arquivo enviado continua sendo o.docx — o sistema converte depois de preencher.
- **Campos do modelo:** Nome (obrigatório), Descrição (opcional), Formato de geração, Fila para automações (opcional), Automação pós geração (opcional) e o arquivo Documento.

## Onde fica

A lista de modelos fica em **Configurações > Cadastros > Modelos de documentos**. A grade mostra ID, Nome, Descrição e as Funções (editar e excluir), com o botão **+ Adicionar** no topo.

*Figura: Configurações > Cadastros > Modelos de documentos: lista e botão **+ Adicionar**.*

## Passo 1 — Criar o arquivo-base (.docx) com as variáveis

Escreva o documento no Word normalmente e insira as variáveis onde os dados devem aparecer. Para o exemplo de aviso ao cliente, o conteúdo do `.docx` é este:

```
AVISO DE ATENDIMENTO

Olá, {{chat_client_name}}!

Registramos o seu atendimento sob o protocolo {{chat_protocol}}.
Confirmamos o contato pelo telefone {{chat_client_number}}.

Este é um documento de teste gerado automaticamente a partir de um modelo.
Se precisar de algo, basta responder esta mensagem.

Atenciosamente,
Equipe de Atendimento
```

Variáveis usadas neste exemplo:

| Dado | Variável |
|---|---|
| Nome do cliente | `{{chat_client_name}}` (ou `clientName` ) |
| Número / telefone | `{{chat_client_number}}` (ou `clientNumber` ) |
| Protocolo do atendimento (ID do chat) | `{{chat_protocol}}` |

Baixar o modelo de exemplo (.docx) — pronto, com as três variáveis, para usar como base.

## Passo 2 — Cadastrar o modelo

1. **Abra a tela.** Acesse **Configurações > Cadastros > Modelos de documentos** e clique em **+ Adicionar**.
2. **Nome.** Um nome para identificar o modelo (ex.: *Aviso de atendimento* ). É obrigatório.
3. **Descrição (opcional).** Explique para que o modelo serve.
4. **Formato de geração.** Escolha **DOCX** ou **PDF** — o formato em que o documento final será entregue.
5. **Fila para automações (opcional).** Só aparece quando o recurso de automações está habilitado; é a fila usada pelas automações vinculadas a este modelo.
6. **Automação pós geração (opcional).** Uma automação que roda toda vez que um documento é gerado a partir deste modelo (de forma isolada, apenas com o arquivo pronto).
7. **Documento.** Clique em "Clique para selecionar o arquivo..." e escolha o `.docx` do Passo 1 (máx. 4 MB).
8. **Salvar.** O botão **Adicionar** só habilita com o Nome e o arquivo preenchidos.

*Figura: Formulário "Novo Template": Nome, Descrição, Formato de geração, Fila para automações, Automação pós geração e o campo Documento (upload do.docx).*

## Passo 3 — Gerar o documento

### A) Por automação (atendimento ou URA)

1. Abra **Configurações > Fluxo de Automação e URA** e crie ou abra um fluxo.
2. Adicione o elemento **Gerar documento a partir de um modelo**. Nele, **selecione o modelo** cadastrado no Passo 2 e informe o **nome da variável de resultado** (sem chaves duplas), que vai guardar o ID do arquivo gerado.
3. Adicione o elemento **Enviar mensagem** para levar o aviso ao cliente. O texto aceita variáveis, por exemplo: O arquivo gerado pode ser anexado à mensagem pela variável de resultado definida no passo anterior.
  ```
  Olá, {{chat_client_name}}! Seu atendimento ({{chat_protocol}}) foi registrado. Segue o documento.
  ```
4. Salve e publique o fluxo. Quem dispara a geração é o gatilho do próprio fluxo.

### B) Pelo CRM

1. No formulário do **funil** (aba Geral), marque o modelo em **Templates de Documentos** para que ele apareça nas oportunidades daquele funil.
2. Na tela da **oportunidade**, use a ação de gerar documento — o arquivo é criado a partir dos dados da oportunidade.
3. Se houver **Automação pós geração** configurada no modelo, ela roda em seguida.

### C) Por uma tarefa

A geração também pode partir de uma **tarefa**: o mesmo recurso de modelo é usado, tomando como base os dados da tarefa.

## Passo 4 — Testar e conferir

1. Dispare o fluxo (ou gere pela oportunidade/tarefa) em um atendimento de teste.
2. Confira se a mensagem de aviso chegou com o nome, o telefone e o protocolo preenchidos.
3. Se o documento não for gerado, abra o **Visualizador de debug** do fluxo e verifique o elemento **Gerar documento a partir de um modelo** e o valor das variáveis.

## Variáveis úteis

| Dado | Variável |
|---|---|
| Nome do cliente | `{{chat_client_name}}` (ou `clientName` ) |
| Número / telefone | `{{chat_client_number}}` (ou `clientNumber` ) |
| E-mail | `{{chat_client_email}}` (ou `clientEmail` ) |
| Protocolo do atendimento | `{{chat_protocol}}` |
| Nome do contato (via contato) | `{{chat_contact.contact_name}}` |

A lista completa e atualizada fica no próprio editor de fluxo, nos botões **Informações de variáveis** (barra do editor) e **Ajuda de variáveis** (dentro de cada elemento).

## Observações e limites

- O menu **Modelos de documentos** exige Administrador (ou a permissão de editar galeria) e some quando o **CRM está desabilitado** na instância.
- Arquivo-base: apenas **.docx**, até **4 MB**; o formato PDF é convertido a partir do.docx preenchido.
- O *cadastro* está sob o guarda-chuva do CRM; a *geração* não — vale por oportunidade, tarefa ou automação.
- As variáveis de sistema do atendimento são somente leitura: o fluxo lê o valor, mas não o reescreve (há exceções pontuais em campos do cliente).
- Um modelo só aparece na tela de oportunidades de um funil se tiver sido marcado em **Templates de Documentos** naquele funil.

---
