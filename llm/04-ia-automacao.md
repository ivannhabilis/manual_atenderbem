# Manual Omnichannel — IA & Automação

> Tema 4 de 9 do Manual Omnichannel (AtenderBem / Habilis). Texto extraído das páginas publicadas em https://ivannhabilis.github.io/manual_atenderbem/ (o HTML equivalente traz as capturas de tela; este arquivo traz o conteúdo escrito).
> Capítulos neste arquivo: 19. Cada capítulo é uma página do site com o mesmo nome.

## Capítulos

- Inteligência Artificial: IA Básica e IA Avançada — https://ivannhabilis.github.io/manual_atenderbem/ia.html
- Controle remoto da tela do cliente pelo assistente de IA — https://ivannhabilis.github.io/manual_atenderbem/ia-controle-remoto.html
- Desempenho, versões e custos do assistente de IA — https://ivannhabilis.github.io/manual_atenderbem/ia-assistentes-desempenho-custos.html
- Integrações e Automações Externas — https://ivannhabilis.github.io/manual_atenderbem/integracoes.html
- Automações e URA — Catálogo de Elementos — https://ivannhabilis.github.io/manual_atenderbem/automacoes-elementos.html
- Variáveis e Expressões do Fluxo — https://ivannhabilis.github.io/manual_atenderbem/automacoes-variaveis.html
- Automações: Exemplos Prontos — https://ivannhabilis.github.io/manual_atenderbem/automacoes-exemplos.html
- Mensagens e conteúdo — https://ivannhabilis.github.io/manual_atenderbem/automacoes-mensagens.html
- Fluxo, lógica e gatilhos — https://ivannhabilis.github.io/manual_atenderbem/automacoes-fluxo-logica.html
- Atendimento, fila e bloqueios — https://ivannhabilis.github.io/manual_atenderbem/automacoes-atendimento.html
- Contatos e dados persistentes — https://ivannhabilis.github.io/manual_atenderbem/automacoes-contatos-dados.html
- CRM, oportunidade e carrinho — https://ivannhabilis.github.io/manual_atenderbem/automacoes-crm-carrinho.html
- Catálogo, pedidos e estoque — https://ivannhabilis.github.io/manual_atenderbem/automacoes-catalogo-pedidos.html
- Tickets (mesa de ajuda) — https://ivannhabilis.github.io/manual_atenderbem/automacoes-tickets.html
- IA e assistentes — https://ivannhabilis.github.io/manual_atenderbem/automacoes-ia-assistentes.html
- Telefonia (URA telefônica) — https://ivannhabilis.github.io/manual_atenderbem/automacoes-telefonia.html
- Pesquisas, formulários e WebChat — https://ivannhabilis.github.io/manual_atenderbem/automacoes-pesquisas-webchat.html
- Integrações, webhooks e extensões — https://ivannhabilis.github.io/manual_atenderbem/automacoes-integracoes.html
- Tarefas, instâncias e administração — https://ivannhabilis.github.io/manual_atenderbem/automacoes-admin.html

---

# Inteligência Artificial: IA Básica e IA Avançada

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/ia.html*

**Resumo.** Configuração, operação, assistentes, conhecimento, funções, URAs, voz, consumo, segurança e diagnóstico no AtenderBem.

> **Escopo e atualidade:** este capítulo consolida os módulos “IA Básica”, “IA Avançada/Premium”, o webinar de IA e o Manual de Uso oficial fornecidos com o projeto. O acervo é histórico. Nomes de planos, preços, modelos, limites e disponibilidade devem ser confirmados na instância e com o provedor antes de uma implantação. Modelos citados abaixo são os exemplos registrados no material de origem, não uma promessa de compatibilidade atual.

## 1. Arquitetura dos recursos de IA

Os materiais separam a inteligência artificial em dois níveis. A **IA Básica** assiste o trabalho do agente e executa análises operacionais por fila. A **IA Avançada (Premium)** acrescenta assistentes conversacionais, ferramentas, conectores, procedimentos, processamento em fluxos e participação em URAs.

| Aspecto | IA Básica | IA Avançada / Premium |
|---|---|---|
| Finalidade | Apoio ao agente, transcrição, OCR, reescrita, sugestões, resumo, moderação e análise de qualidade. | Assistentes autônomos ou copilotos, conhecimento, procedimentos, funções, conectores e ações em automações/URAs. |
| Configuração principal | Por fila, na aba Configurações de IA; consumo acompanhado em Configurações > Geral > IA. | Chaves gerais em Configurações > Geral > IA e comportamento no editor de Assistentes. |
| Credenciais e consumo | O material descreve tokens fornecidos pelo sistema e continuidade opcional com chave própria após o fim da cota. | BYOK: chaves, tokens, saldo e cobrança pertencem à conta do cliente no provedor. |
| Plano Lite | No material de origem, aparece como contratação à parte. Funções diretas podem operar, mas gatilhos de automação não executam por falta do motor de automações. | No material de origem, indisponível; menus eventualmente visíveis não tornam o serviço operacional. |
| Plano Padrão / Completo | No material de origem, incluída no plano. | No material de origem, módulo adicional mensal proporcional ao número de agentes contratados. |

> **Token:** o webinar define token como uma fração de palavra e usa a aproximação de **0,75 palavra por token**. Essa relação é apenas estimativa operacional; contexto, histórico, arquivos recuperados e tamanho da resposta também afetam o consumo.

## 2. IA Básica: recursos por fila

As opções são habilitadas individualmente em cada fila, permitindo políticas distintas para setores como Vendas, Suporte ou Financeiro.

| Recurso | Comportamento documentado | Uso operacional |
|---|---|---|
| Extrair informações relevantes | Identifica documentos, e-mails, códigos e dúvidas principais nas mensagens recebidas, exibindo ações de cópia rápida. | Reduzir digitação e localizar dados essenciais da solicitação. |
| Reescrita inteligente | Revê ortografia, gramática e pontuação do texto antes do envio. | Padronizar a comunicação sem substituir a conferência do agente. |
| Processamento de áudio | Transcreve áudios recebidos e gravações enviadas pelo atendente. | Ler, pesquisar e reaproveitar o conteúdo falado. |
| OCR de imagens | Converte em texto pesquisável/copíavel o conteúdo de fotos, comprovantes e capturas de tela recebidos. | Extrair texto sem transcrição manual. |
| Sugestão e melhoria de resposta | O ícone de assistente sugere uma resposta completa ou reescreve o rascunho, inclusive com ajuste de tom. | Acelerar respostas e torná-las mais profissionais ou amigáveis. |
| Resumo manual | Gera, sob solicitação do agente, uma síntese da conversa até aquele momento e a inclui como informação interna no histórico. | Transferências, retomada do caso e passagem de contexto. |

> **Condição registrada no Manual de Uso:** o resumo é disponibilizado depois de mais de quatro mensagens, com pelo menos uma mensagem do atendente e uma do cliente/lead. Como os módulos mais recentes não repetem essa condição, trate-a como comportamento descrito no material de origem e valide na instância.

### 2.1 Análise automática no encerramento

Com **Analisar atendimentos no encerramento** ativo, o sistema processa a conversa concluída e produz:

- resumo do atendimento;
- tema central;
- score quantitativo;
- justificativa da nota;
- sugestões de melhoria para o agente.

Uma automação pode ser executada depois da análise. O módulo de origem exemplifica a variável `ai_result_score`: uma nota baixa pode abrir um atendimento prioritário para retenção, alertar a supervisão ou orientar outra ação; a mesma lógica pode reconhecer avaliações positivas.

### 2.2 Humor e risco de insatisfação

A avaliação de humor acompanha as **mensagens recebidas do cliente** — inclusive o conteúdo dos áudios, pela transcrição — e pode disparar automações separadas para um cliente **levemente insatisfeito** ou **muito insatisfeito/nervoso**. Os exemplos do material incluem prevenção, aviso à supervisão e intervenção.

O resultado dessa avaliação aparece no sistema como uma **sinalização de insatisfação** (o campo interno `aidetectedmood`), que assume três níveis:

| Nível | Leitura | Como aparece |
|---|---|---|
| 0 | Cliente neutro | Nada é exibido. |
| 1 | Cliente insatisfeito | Sinal laranja, com expressão de desagrado. |
| 2 | Cliente muito insatisfeito ou nervoso | Sinal vermelho, com expressão de raiva. |

A sinalização é por atendimento e aparece em quatro pontos do **Painel de agentes** (na linha do agente, resumindo os atendimentos dele; na lista de atendimentos em andamento; na visão Atendimentos; e nos atendimentos que aguardam na fila). Na linha do agente, o sinal mostra sempre o **pior nível** entre os atendimentos dele. A mesma informação existe como coluna **Cliente insatisfeito** no **Histórico de Chats**, disponível apenas para quem tem perfil de Supervisor.

> **O nível só aumenta.** Se um atendimento foi marcado como muito insatisfeito, o sinal continua vermelho até o encerramento, mesmo que as mensagens seguintes sejam cordiais. A sinalização surge assim que a insatisfação é identificada — inclusive enquanto o atendimento ainda aguarda na fila — e não exige recarregar a tela.

> **A avaliação em si não se desliga.** Ela faz parte do *processamento próprio* de IA (servidores da própria plataforma, sem envio do conteúdo a parceiros) e é executada em todos os tipos de fila. A opção da fila escolhe apenas o que acontece *além* da sinalização: sinalizar sem automação, sinalizar e executar a automação na insatisfação leve, ou só quando o cliente estiver muito insatisfeito ou nervoso. A automação roda uma única vez por nível dentro do mesmo atendimento. Como o processamento é próprio, ele continua funcionando mesmo depois de esgotada a cota mensal de IA, embora o que ele processa entre no contador de tokens.

Não confunda essa sinalização em tempo real com a **Avaliação por IA** do atendimento (a nota de satisfação estimada, exibida como coluna própria no Histórico de Chats e nos relatórios): aquela é produzida na *análise de encerramento*, é opcional por fila, gera também um resumo e uma justificativa da nota, e depende de um mínimo de mensagens trocadas. O sinal de humor do chat, por sua vez, é contínuo, aparece durante a conversa e não depende de configuração da fila para ser exibido.

Os critérios finos da avaliação — modelo, limiares e vocabulário considerados — não são publicados nem configuráveis pelo cliente: a plataforma entrega apenas o nível resultante. Na prática, observa-se que a insatisfação leve costuma acompanhar reclamações pontuais (demora, dúvida sem resposta) e que o nível mais alto aparece em casos de problema repetido, escalada ou pedido não atendido dentro da mesma conversa.

### 2.3 Insultos e ofensas enviados pela equipe

| Modo | Efeito |
|---|---|
| Apenas executar automação | Detecta e registra a infração, executa o fluxo de gestão e mantém o envio ao cliente. |
| Impedir envio e executar automação | Inspeciona texto e/ou áudio, bloqueia a entrega e aciona a automação definida. |

> **Latência:** o bloqueio preventivo precisa verificar cada mensagem antes da transmissão e pode introduzir um pequeno atraso no envio. Meça esse efeito na fila antes de expandir a política.

## 3. Configuração da IA Básica

1. **Abra a fila:** acesse **Configurações > Filas**, localize a fila, abra sua edição e entre em **Configurações de IA**.
2. **Ative somente o necessário:** selecione extração, reescrita, áudio, OCR, sugestões e resumo conforme o processo da fila.
3. **Defina análise e moderação:** habilite análise no encerramento, avaliação de humor e detecção de ofensas; vincule as automações correspondentes.
4. **Salve a fila:** a gravação é necessária para que as alterações sejam mantidas.
5. **Confira os agentes:** em **Configurações > Usuários**, edite cada agente, vincule a fila configurada e habilite as funções aplicáveis; salve novamente.
6. **Monitore a cota:** em **Configurações > Geral > IA**, confira limite, tokens usados, percentual e data do próximo reinício.
7. **Planeje contingência:** se desejado, cadastre uma chave própria e ative **Manter as funções de IA básica ativas com a chave do usuário após o fim dos créditos**.

> **Plano Lite:** transcrição, reescrita e resumos manuais são citados como funções diretas que permanecem ativas. Fluxos pós-análise, alertas de humor e demais gatilhos dependem do motor de automações e, conforme o material, não executam em instâncias Lite.

## 4. Provedores, chaves e modelos na IA Avançada

A IA Avançada conecta a instância às contas do próprio cliente. Os provedores explicitamente citados são **OpenAI**, **Google AI / Gemini** e **Groq**. O cadastro geral documentado é:

1. No painel do provedor, crie a conta/projeto, habilite faturamento quando necessário e gere a chave de API.
2. No AtenderBem, acesse **Configurações > Geral > IA**.
3. Cole a chave no campo correspondente ao provedor.
4. Clique em **Salvar** no rodapé. Fechar a tela sem salvar faz as chamadas falharem.
5. Use **Testar Chave** para validar a credencial e verificar se há saldo/crédito disponível.

> **Não copie catálogos antigos como configuração atual:** o Manual de Uso cita Gemini 1.5 Pro, Gemini 1.5 Flash e Gemini 1.5 Flash 8B; o módulo avançado usa como exemplos Gemini 2.5 Flash, GPT-4o-mini e uma voz chamada Puck. Todos são registros do material de origem. A oferta do provedor e as opções exibidas pela instância podem ter mudado.

### 4.1 Capacidades atribuídas aos modelos no material

| Família / exemplo | Uso descrito | Ressalva |
|---|---|---|
| Gemini (Google) | Suporte multimodal a texto, imagem, áudio e vídeo; Gemini 2.5 Flash aparece no exemplo de pré-processamento de mídia. | A capacidade depende do modelo efetivamente selecionado e disponível. |
| GPT (OpenAI) | Interações de texto e análise de imagens; GPT-4o-mini aparece como exemplo de modelo principal de menor custo. | “Principalmente” é a caracterização do módulo, não uma matriz completa de recursos atuais. |
| OpenAI para áudio gerado | O elemento Gerar áudio com IA exige chave OpenAI configurada. | Formato deve ser escolhido conforme o canal. |
| Groq | É listado como provedor; penalidade de frequência é indicada como suportada por OpenAI e Groq. | O material não fornece uma lista de modelos Groq compatíveis. |

## 5. Tipos de assistente e ciclo operacional

Com o módulo avançado habilitado, o menu **Assistentes** fica disponível. O material descreve três papéis:

- **Atendimento reativo:** conversa com o cliente por texto e, quando habilitado, processa imagens, PDFs e áudios; pode ser acionado em uma fila ou por URA.
- **Assistente de voz:** usa configuração Realtime/PABX para atender ou realizar chamadas em tempo real.
- **Copiloto de usuário:** fica associado ao operador e atua como consultor interno para pesquisar vendas, procedimentos e políticas durante o atendimento humano.

### 5.1 Geral: identidade, modelo e comportamento

| Campo | Função e orientação documentada |
|---|---|
| Nome | Identificador interno; use um nome que indique função e escopo. |
| Assinatura | Nome público mostrado no cabeçalho das mensagens ao cliente. |
| Modelo de IA | Seleciona a tecnologia usada no processamento; escolha conforme mídia, custo e previsibilidade necessários. |
| Perfil público | Exclusivo do WebChat V2 no material: foto JPG, PNG, WEBP ou GIF de até 128 KB e descrição de apresentação. |
| Contexto inicial | Define papel, personalidade, tom e limites. Deve ser enxuto; catálogos, manuais e rotinas detalhadas pertencem a Conhecimento e Procedimentos. |
| Marcadores de saída | Tags/motivos usados para classificar encerramento ou transferência. |
| Mídia | Opções para processar automaticamente PDF, áudio, vídeo e imagem recebidos. |
| Espera por novas mensagens | Agrupa mensagens consecutivas durante o intervalo configurado antes de produzir uma única resposta. |
| Limite de mensagens | Ao atingir o teto do atendimento, interrompe a IA e transfere para fila/humano com a marcação `limit_reached`. |
| Mapeamento de resultado | Traduz encerramento e transferência em sucesso, falha ou neutro conforme o objetivo: transferir pode ser falha no Suporte e sucesso na triagem de Vendas. |

### 5.2 Pré-processamento e pós-processamento

- **Pré-processamento:** roda para cada entrada antes que ela chegue ao assistente. O exemplo principal transforma áudio em texto e injeta a transcrição no contexto.
- **Pós-processamento:** intercepta cada saída antes do cliente. Pode filtrar, formatar, auditar, chamar integrações ou converter texto em áudio. Com resposta fracionada, é executado para cada bloco.

## 6. Base de conhecimento e procedimentos

### 6.1 Conhecimento recuperável

A aba **Conhecimento** separa material factual do contexto comportamental. Sua descrição informa ao modelo o que existe na base. As fontes documentadas são **FAQs individuais**, **grupos de FAQs**, **grupos de produtos** e anexos **PDF, DOCX e TXT**.

1. Escreva uma descrição curta e fiel do conteúdo disponível.
2. Associe FAQs, produtos ou arquivos adequados ao escopo do assistente.
3. Aguarde o status de **Indexação Pendente** terminar. A criação do índice é assíncrona e pode levar de minutos a horas, conforme o tamanho do documento.
4. Defina quantos resultados de busca serão recuperados. O material recomenda **6** como padrão: aumentar o número traz mais contexto, mas consome mais tokens.
5. Teste perguntas conhecidas e acompanhe as dúvidas não respondidas para corrigir lacunas.

### 6.2 Procedimentos

Procedimentos são roteiros sequenciais para operações como emitir segunda via ou agendar visita. Cada um contém **nome**, **descrição de quando usar**, **introdução** e **passos**. A condição de uso deve deixar claro o momento de iniciar o roteiro.

> **Chamada de função:** um passo pode invocar uma função com `@` seguido do nome cadastrado, por exemplo `@enviar_pedido`. O nome precisa corresponder à função definida na aba própria.

## 7. Funções, conectores e MCP

### 7.1 Funções do assistente

Uma função permite sair da conversa puramente textual para executar uma automação ou integrar uma API. Cadastre um nome interno inequívoco, explique seu objetivo, associe o fluxo e declare as entradas obrigatórias. O assistente coleta os dados antes da chamada e reaproveita informações que já estejam na conversa.

No fluxo associado, os valores coletados ficam disponíveis com prefixo `assistant_`; para uma entrada chamada `cpf`, o exemplo documentado é `{{assistant_cpf}}`.

### 7.2 Conectores nativos citados

| Categoria | Conectores registrados no material de origem |
|---|---|
| Colaboração | Google Workspace (Docs, Sheets, Drive, Gmail e Agenda), Calendly, Notion e Slack. |
| Pagamentos e ERP | Asaas, PagSeguro/PagBank, Pagar.me, Iugu, Cielo, Omie ERP e Tiny ERP. |
| Dados e utilidades | Google Maps Platform, BrasilAPI, Supabase e busca web com Brave Search. |
| CRM interno | Buscar contatos ( `crm_search_contacts` ), criar oportunidades ( `crm_create_opportunity` ), atualizar valores, vincular produtos e mover negócios. |

> **Dependências externas:** conectores podem exigir API key válida e faturamento ativo. O Google Maps é o exemplo do material: uma consulta eficiente requer endereço completo ou nome do local; somente o CEP pode ser insuficiente.

> **Conector de controle remoto.** Além dos conectores de dados e de sistemas, o catálogo de conectores inclui o **Controle remoto**: o assistente pede licença ao cliente, vê a tela dele e, no modo completo, opera a página (ou a tela do computador, no aplicativo desktop do WebChat). Requisitos, as dezesseis ferramentas, os ajustes de captura e os limites estão em Controle Remoto da Tela pelo Assistente.

### 7.3 MCP (Model Context Protocol)

A aba **MCP** conecta servidores MCP externos para expor ferramentas já existentes — por exemplo, consultas a planilhas, gateways de pagamento e CRMs próprios — ao raciocínio do assistente. O material não define protocolo de autenticação, esquema de servidor ou lista de implementações homologadas; esses detalhes precisam ser validados para o servidor escolhido.

## 8. IA em automações e URAs

| Elemento | Função | Limite ou comportamento importante |
|---|---|---|
| Adicionar contexto ao assistente | Injeta dados obtidos no fluxo na memória do assistente ativo. | Sem assistente associado, é ignorado. Só deve ser usado uma vez no fluxo; se executado várias vezes, somente o último contexto é considerado. |
| Provocar assistente | Adiciona contexto e força reação como se houvesse nova mensagem do cliente. | Útil após evento externo, como confirmação de pagamento. Sem assistente ativo, é ignorado. |
| Interromper assistente | Encerra imediatamente a atuação da IA no atendimento. | Use em transferência, contenção ou fim de escopo. |
| Interromper envio da mensagem | Cancela o texto original gerado pela IA. | Necessário para evitar texto duplicado quando a resposta final será áudio. |
| Definir resultado do assistente | Registra sucesso ou falha para relatório e dashboard. | Sem atendimento/assistente, é ignorado. Somente o primeiro resultado aplicado é registrado. |
| Gerar áudio com IA | Converte texto em arquivo de áudio. | Exige chave OpenAI. O material indica Opus para WAMD, WA Cloud API, WA Smarte, WA Dialog e Telegram; MP3 para Facebook, Instagram e Web Chat. |
| Processar com IA | Executa um prompt pontual para resumo, extração, multimídia ou formatação em JSON. | Escolha modelo e saída de acordo com o tipo de entrada. |
| Processar com Assistente | Delega uma tarefa a um assistente especialista e devolve o resultado ao fluxo principal. | Exemplo do material: leitura especializada de receita médica. |
| Assistente na URA | Entrega a gestão do atendimento à IA e expõe saídas Encerrado e Transferido. | Se não houver assistente selecionado ou disponível, segue pelo nó de transferência e define `assistant_transfer_reason` como `assistant_not_available`. |

### 8.1 Publicação de um assistente em URA

1. Crie e teste o assistente, o conhecimento, os procedimentos e as funções.
2. Abra a fila e edite a URA desejada.
3. Adicione o elemento **Assistente na URA** e selecione o assistente.
4. Ligue explicitamente os ramos **Encerrado** e **Transferido**.
5. No ramo de transferência, trate `assistant_not_available` e encaminhe para humano ou contingência.
6. Salve e faça testes controlados, incluindo indisponibilidade, limite de mensagens e chamadas de função.

### 8.2 Estratégia híbrida para mídia

1. Use como principal um modelo de menor custo adequado ao tráfego predominantemente textual; o módulo cita GPT-4o-mini apenas como exemplo.
2. No pré-processamento, condicione pelo MIME type de `message_file.file_mimetype`.
3. Para áudio ou imagem, use **Processar com IA** com um modelo multimodal; Gemini 2.5 Flash é o exemplo do material.
4. Grave a transcrição ou leitura com **Adicionar contexto ao assistente** antes da resposta principal.

### 8.3 Resposta em áudio no chat

1. No pós-processamento, use **Gerar áudio com IA** e passe o texto da resposta em `{{message_text}}`.
2. Envie o arquivo resultante no formato compatível com o canal.
3. Execute **Interromper envio da mensagem** para impedir que o texto original também seja entregue.

> **Assistente de Programação por IA:** no construtor de automações, essa ferramenta **limpa e substitui todos os blocos existentes na tela** ao montar um fluxo por instrução textual. Use somente em fluxo novo ou vazio.

## 9. Voz e Realtime

O módulo avançado documenta assistentes telefônicos com modelos de voz e integração Realtime/PABX para receber e realizar chamadas em tempo real. Na aba Geral do assistente, as opções citadas são:

- modelo de voz;
- voz utilizada — **Puck** é apenas o exemplo do material;
- duração máxima da chamada;
- **Iniciar conversa proativamente**: ativo, a IA inicia; desativado, aguarda o cliente falar.

> **Limite da evidência:** as fontes confirmam a existência do modo de voz/Realtime e das opções acima, mas não fornecem matriz de modelos/operadoras, requisitos de tronco, codecs de telefonia, tarifação ou procedimento completo de vinculação ao PABX. Valide esses pontos na instância antes de produção.

## 10. Ajustes avançados do modelo

| Parâmetro | Faixa no material | Efeito documentado |
|---|---|---|
| Limite de tokens por resposta | 0 a 4096+ | Controla o tamanho máximo. O valor 0 mantém o padrão do provedor. O material aproxima 4096 tokens de 3.000 palavras. |
| Etapas por resposta | 0 (padrão do produto: 15) ou 5 a 40 | Quantas rodadas de consulta o assistente pode dar para preparar uma única resposta. Cada rodada pode acionar várias ferramentas ao mesmo tempo, e a redação da resposta também consome uma etapa. |
| Temperatura | 0,0 a 1,2 | 0,0–0,3 favorece respostas objetivas e previsíveis; 0,8–1,2 aumenta criatividade e risco de alucinação. |
| Penalidade de frequência | -2,0 a 2,0 | Valores positivos, como 0,2–1,0, reduzem repetição. O material indica suporte em OpenAI e Groq. |
| Penalidade de presença | -2,0 a 2,0 | Valores positivos incentivam a introdução de novos tópicos. |
| Filtros de segurança | Sem Bloqueio, Permissivo, Equilibrado ou Rigoroso | Controlam a retenção de conteúdo potencialmente sensível ou ofensivo. |

> **Responsabilidade:** o material recomenda manter o padrão de segurança do provedor. Selecionar **Sem Bloqueio** transfere a responsabilidade operacional pelo comportamento da IA à empresa administradora.

### 10.1 Etapas por resposta

Nem toda mensagem do cliente se resolve em uma única ida ao modelo. Para montar a resposta, o assistente pode precisar consultar a base de conhecimento, procurar produtos, ler ou gravar o carrinho, executar funções e falar com conectores ou servidores MCP. Cada uma dessas rodadas é uma **etapa**: uma chamada ao modelo que pode acionar *várias* ferramentas ao mesmo tempo. Agrupar consultas dentro da mesma etapa é o que segura o custo e o tempo.

A redação da resposta também ocupa uma etapa — e é por isso que o número precisa de folga. Um assistente que gasta todas as etapas apurando dados chega ao fim sem margem para escrever. Ao atingir o teto sem ter falado com o cliente, ele responde com o que já apurou, ou transfere/encerra com o motivo, e não abre novas consultas: o cliente recebe uma resposta parcial em vez de silêncio, e o atendimento não fica preso em laço.

| Valor | Significado |
|---|---|
| 0 | Padrão do produto: 15 etapas. |
| 5 a 40 | Limite explícito, gravado por assistente. |

O ajuste é por assistente: fica no campo `turnmaxsteps` do cadastro e volta em toda leitura dele. O valor **0** quer dizer “usar o padrão”, não “sem etapas”. A mudança passa a valer a partir do **turno seguinte** ao salvamento; um turno já em andamento termina com o valor anterior.

> **Aumente quando** o pedido é longo — orçamento com muitos itens, comparação de vários produtos — ou quando a apuração passa por mais de um sistema. **Não aumente por reflexo:** cada etapa a mais pesa em tempo de resposta e em consumo. Depois de mudar, confira o efeito em Custos do assistente.

Duas exceções de escopo: o atendimento por **voz** não usa esse limite, e o **Controle remoto** da tela aplica um teto próprio. Se a queixa é “a IA para no meio de uma consulta comprida”, este é o primeiro número a conferir; se a queixa é custo, o caminho é o inverso — baixar etapas, encurtar o contexto e revisar quantos resultados a busca recupera.

## 11. Observabilidade, testes e qualidade

### 11.1 Langfuse

As fontes registram suporte nativo ao **Langfuse**. Com endpoint e chaves configurados, ele permite rastrear chamadas, medir latência, auditar prompts, observar custos por requisição e avaliar ajustes no contexto e no conhecimento. A aba **Debug** concentra essa integração.

### 11.2 Indicadores do assistente

- **Perguntas não respondidas:** pergunta, frequência e link para o chat de origem; use a lista para priorizar lacunas na base.
- **Últimos atendimentos:** data/hora, duração e desfecho.
- **Dashboard:** sucesso, falha, transferências, duração média, CX Score, avaliação da pesquisa, mapa de calor por dia e hora e distribuição por fila — com comparação ao período anterior de mesmo tamanho.
- **Histórico de alterações e versões:** cada salvamento do assistente, o que mudou (diff com antes e depois) e o desempenho de cada versão no período em que esteve em vigor.
- **Custos do assistente:** consumo por atendimento, contexto, modelo e versão, com custo por sucesso e cotação do dólar para leitura em reais.

O funcionamento detalhado das três visões — definições dos indicadores, leitura do diff, avisos de valor parcial e os endpoints de leitura — está em Desempenho e Custos dos Assistentes.

### 11.3 Simulador

> **A aba Testar atua em produção:** não é sandbox. Uma simulação pode criar oportunidades reais, alterar cadastros, chamar conectores e disparar webhooks. Use registros controlados, confirme o escopo das ferramentas e reverta os efeitos depois do teste.

## 12. Limites, segurança e controle de custos

| Risco | Controle comprovado nas fontes |
|---|---|
| Esgotamento da cota básica | Acompanhar limite, uso, percentual e renovação; opcionalmente ativar continuidade com chave própria. |
| Conta excessiva no provedor | O webinar recomenda limites de cobrança/uso para reduzir impacto de ataque ou consumo anormal. |
| Loop ou abuso por conversa | Definir limite de mensagens, que transfere com `limit_reached`. |
| Muitas rodadas por resposta | Rever o teto de etapas por resposta e o tamanho do contexto; juntar consultas na mesma rodada evita etapas extras. |
| Prompt extenso e caro | Manter contexto inicial curto e mover fatos para Conhecimento e processos para Procedimentos. |
| Recuperação excessiva | Começar com 6 resultados de busca e aumentar apenas quando os testes justificarem. |
| Alucinação | Usar baixa temperatura em suporte e rotinas rígidas, base bem descrita, procedimentos explícitos e filtros do provedor. |
| Ação real indesejada | Tratar o simulador como produção; testar conectores e webhooks com escopo controlado. |
| Conteúdo ofensivo | Manter filtros de segurança e, na IA Básica, escolher entre alertar ou impedir o envio feito pelo agente. |
| Fluxo destruído | Usar o Assistente de Programação somente em automação nova ou vazia. |

## 13. Troubleshooting

| Sintoma | Verificação | Ação indicada pelas fontes |
|---|---|---|
| Chamadas de IA falham | A chave foi salva? O teste confirma credencial ativa e saldo? | Volte a Configurações > Geral > IA, salve, execute Testar Chave e confira crédito no provedor. |
| Teste de chave parece falhar de modo intermitente | O webinar registra ocorrência em que a chave voltava após recarregar a página. | Atualize a tela e teste novamente; se persistir, trate como falha real de chave, saldo ou provedor. |
| Automação de IA não dispara no Lite | A instância tem motor de automações? | Não confunda menu visível com recurso operacional. Conforme o material, Lite não executa os gatilhos e não suporta IA Avançada. |
| Agente não vê recursos básicos | A fila foi configurada e salva? O usuário está vinculado à fila e com as funções habilitadas? | Refaça as etapas da fila e do usuário e salve ambas. |
| Assistente responde sem o documento novo | O arquivo ainda mostra Indexação Pendente? | Aguarde o processamento assíncrono; só valide o conteúdo depois de concluído. |
| URA transfere imediatamente | Leia `assistant_transfer_reason`. | Se for `assistant_not_available`, confirme se um assistente foi selecionado e está disponível; mantenha rota de contingência. |
| Assistente para após várias entradas | O limite de mensagens foi atingido? | Procure a marcação `limit_reached`; ajuste o teto apenas depois de avaliar custo e risco. |
| Contexto injetado está incompleto | Há mais de um Adicionar contexto no mesmo fluxo? | Consolide o conteúdo em uma única execução; somente a última é considerada. |
| Resultado do dashboard não muda | Mais de um resultado foi definido no atendimento? | Somente o primeiro é registrado; corrija a ordem e as condições dos ramos. |
| Resposta em áudio chega também como texto | O pós-processamento contém Interromper envio da mensagem? | Inclua o elemento após gerar/enviar o áudio. |
| Respostas lentas | Há moderação preventiva, contexto extenso, muitos resultados de busca, mídia ou chamadas externas? | Use Langfuse para medir latência e simplifique prompt, recuperação e cadeia de ferramentas conforme o ponto observado. |
| Google Maps retorna pouco | A consulta envia apenas CEP? | Forneça endereço completo ou nome do local e confirme API key/faturamento. |

## 14. Novidades dos Assistentes de IA (v14.1 e patches 14.1.x)

A linha **14.1** concentrou a maior parte das mudanças recentes dos Assistentes de IA. O ciclo divulgado pelos comunicados oficiais foi:

| Versão | Marco | Conteúdo relevante para IA |
|---|---|---|
| 14.1 (11/08/2026) | Primeiro beta liberado apenas a parceiros. | Subagentes; busca de ferramentas nos assistentes; novo provedor de LLMs (OpenRouter); novos modelos Anthropic; novos endpoints; melhorias no MCP; novas variáveis de campanhas (Instagram). |
| 14.1.4 (03/09/2026) | Versão final da 14.1 em funcionalidades (patches seguintes só com correções). | Novos presets de assistente; pré-carregamento de procedimentos no início do atendimento; follow-up automático do assistente em atendimento externo com carrinho sincronizado ativo. |
| 14.1.9 (15/09/2026) | Liberação a todos os clientes. | Sem novidades em relação à versão anterior — apenas ajustes e otimizações internas. |
| 14.1.10 (18/09/2026) | Patch liberado a todos os clientes. | Delay e agregação de mensagens enviadas em filas Cloud API, para redução de custos; correções, entre elas `Processar com IA` passando a tratar PDFs na URA/automação e motivo real de transferência do assistente. |

> **Fontes desta seção:** [1] Comunicados de Versões (doc oficial) — seções *Versão 14.1*, *14.1.4*, *14.1.9* e *14.1.10*; [2] planilha “Versões Do Sistema”; [3] Módulo — IA Avançada; [4] Módulo — IA Básica; [5] WEBINAR IA. As descrições de tela das subseções *14.11.1 a 14.11.4* seguem a documentação oficial do fornecedor; confirme os rótulos exatos de menu na sua instância.

### 14.1 Subagentes

O assistente passa a poder **usar subagentes** — ou seja, delegar parte do trabalho a assistentes especializados em vez de resolver tudo em uma única cadeia de raciocínio. Na prática, o assistente principal (mais genérico) aciona um subagente com escopo restrito para uma tarefa específica e devolve o resultado à conversa.

**Quando usar:** quando um único assistente teria de carregar conhecimento, procedimentos e ferramentas de várias áreas ao mesmo tempo. Dividir a responsabilidade entre subagentes tende a reduzir o contexto carregado por chamada e a melhorar a precisão de tarefas bem delimitadas.

### 14.2 Busca de ferramentas nos assistentes

Foi adicionada a **capacidade de busca de ferramentas** pelos assistentes: em vez de todas as ferramentas ficarem disponíveis de uma vez no contexto da chamada, o assistente localiza sob demanda as que precisa para a tarefa.

**Quando usar:** em assistentes com **muitas ferramentas (mais de aproximadamente 50)**. Carregar todas simultaneamente consome tokens de contexto e pode degradar a escolha da ferramenta correta; a busca sob demanda evita esse carregamento integral e poupa contexto.

> **Regra prática:** assistentes enxutos (poucas ferramentas) não precisam da busca sob demanda; ela passa a valer a pena à medida que o catálogo de ferramentas cresce, sendo indicada para assistentes com mais de ~50 ferramentas.

### 14.3 Novos provedores e modelos de LLM

A 14.1 introduziu o **OpenRouter** como novo provedor de LLMs e **novos modelos da Anthropic**. Isso amplia a escolha de modelo por assistente.

**Quando usar:** para ampliar opções de custo, contexto ou capacidade multimodal sem trocar de arquitetura. As chaves e o saldo continuam pertencendo à conta do cliente no provedor (modelo BYOK já descrito no capítulo 4). Os nomes de modelo disponíveis mudam rápido: confirme no provedor e na instância antes de fixar uma configuração.

### 14.4 Novos endpoints

- **GET para abrir atendimentos no navegador:** permite abrir um atendimento diretamente pela URL/navegador, sem depender só de automação ou do editor.
- **Listar templates do sistema.**
- **Listar usuários do sistema.**

**Quando usar:** em integrações e rotinas de suporte que precisam abrir conversas ou consultar templates e usuários por API. Consulte a documentação de API da instância para os parâmetros exatos; o comunicado não detalha o schema de cada endpoint.

### 14.5 Melhorias no MCP

Houve **melhorias no servidor/uso de MCP** (Model Context Protocol) e, na 14.1.4, **capacidades ampliadas do servidor MCP**. O MCP é a via pela qual o assistente acessa ferramentas já existentes em servidores próprios (planilhas, gateways, CRMs externos).

**Quando usar:** quando a empresa já tem microsserviços ou ferramentas prontas que devem ser expostas ao raciocínio da IA sem reescrever integrações. O material não descreve protocolo de autenticação nem lista de implementações homologadas — valide por servidor.

### 14.6 Novas variáveis com dados de campanhas (Instagram)

A versão adiciona **novas variáveis com dados de campanhas** em filas no **Instagram**, tornando disponíveis no atendimento informações da campanha de origem.

**Quando usar:** para personalizar a resposta e alimentar automações com o contexto da campanha que trouxe o cliente (relatórios, roteamento, mensagens segmentadas). Os nomes exatos das variáveis não constam do comunicado; confirme os disponíveis na instância.

### 14.7 Novos presets de assistente (14.1.4)

Foram adicionados **novos presets no cadastro de assistentes**, incluindo preset para **gestão de atendimento e carrinho** e para **envio de mensagens especiais**. Presets já haviam sido citados antes na linha de versões (ex.: “Acesso a dados de atendimentos e mensagens”).

**Quando usar:** como ponto de partida para configurações comuns, evitando montar do zero contexto, ferramentas e comportamento. Trate o preset como base: revise prompts, ferramentas e permissões antes de colocar em produção.

### 14.8 Pré-carregar procedimentos no início do atendimento

A 14.1.4 trouxe a **possibilidade de pré-carregar procedimentos em assistentes no início de um atendimento**. Na tela do assistente, a opção é apresentada como **“Carregar no início do atendimento”** no cadastro do procedimento.

**O que faz:** força o assistente a executar um procedimento específico logo na **primeira interação**, sem depender de a IA interpretar o prompt e decidir quando iniciar o roteiro.

**Quando usar:** fluxos com abertura obrigatória e sempre igual — por exemplo, triagem inicial, coleta de dados fixos ou um script de saudação + verificação que deve rodar para todo mundo. É a alternativa determinística ao “quando usar” descrito no texto do procedimento (capítulo 6.2).

### 14.9 Follow-up automático em atendimento externo

O assistente que atende em **atendimento externo** passa a fazer **follow-up automático quando o carrinho sincronizado está ativo**. O carrinho sincronizado (introduzido na 14.1.4) cria automaticamente oportunidades e mantém os produtos sincronizados com um carrinho externo no catálogo.

**Quando usar:** em jornadas de compra ou retomada de carrinho, para o assistente voltar a contatar o cliente quando o carrinho sincronizado está em uso, sem depender de ação manual do agente. A fonte descreve a existência e a condição (carrinho sincronizado ativo), não o intervalo nem o texto do follow-up; valide na instância.

### 14.10 Delay e agregação de mensagens em filas Cloud API (14.1.10)

A 14.1.10 acrescentou **delay e agregação de mensagens enviadas em filas Cloud API**, com o objetivo explícito de **reduzir custos**. Em vez de enviar cada fragmento como uma chamada separada, as mensagens enviadas em sequência são agrupadas dentro da janela configurada.

**Quando usar:** em filas Cloud API com tráfego alto ou respostas que saem em vários blocos, para diminuir o número de envios cobrados. Ajuste o tempo de agregação com cuidado: agrupar demais pode atrasar a resposta percebida pelo cliente.

### 14.11 Configurações de assistente ligadas a estas novidades

Os recursos a seguir aparecem na tela do assistente e dialogam diretamente com as novidades acima. Uma **subseção por recurso**, com o que faz e quando usar:

#### 14.11.1 Considerar mensagens recebidas durante as consultas

**O que faz:** se o cliente envia uma nova pergunta enquanto o assistente ainda está “pensando” (processando a consulta anterior), o assistente **inclui a nova mensagem na resposta** ao finalizar o processamento em curso.

**O que NÃO faz:** não cancela nem reinicia a primeira consulta — ela termina normalmente e só então a nova mensagem é incorporada. Isso evita respostas órfãs e reduz a chance de o cliente ficar esperando uma resposta que ignore o que acabou de escrever.

**Quando usar:** atendimentos em que o cliente costuma mandar mensagens picadas ou complementos enquanto espera; melhora a sensação de continuidade sem descartar o trabalho já em andamento.

#### 14.11.2 Expandir alternativas

**O que faz:** quando um produto não está disponível, o sistema identifica o **produto alternativo correto** com base no **“CÓDIGO INTERNO”** cadastrado, que vincula o produto indisponível à sua alternativa. O assistente amplia a resposta com essa alternativa em vez de simplesmente informar a falta.

**Quando usar:** catálogos com itens substitutos. Depende de o vínculo (código interno ↔ alternativa) estar cadastrado corretamente no catálogo; sem esse vínculo, a expansão não tem como escolher a alternativa certa.

#### 14.11.3 Proatividade: acompanhamento automático e despertar próprio

**O que faz:** o assistente **retoma a conversa após um período de inatividade**, em vez de ficar em silêncio. A documentação descreve duas opções: **“Acompanhamento automático do cliente”** e **“Despertar próprio”**.

> **Atenção — perda de agendamento:** o agendamento do **“Despertar próprio”** pode ser **perdido** se houver o **encerramento do atendimento** ou uma **reinicialização do sistema**. Ou seja, um despertar programado não é garantido após essas ocorrências — projete o fluxo assumindo que ele pode não disparar nesses casos.

**Quando usar:** recuperação de conversas abandonadas e retomada de funil. Combine com as regras de encerramento e com os ciclos de reinicialização da instância para não contar com um despertar que pode ter sido perdido.

#### 14.11.4 Variáveis do atendimento (recursos avançados)

**O que faz:** na aba de **recursos avançados** do assistente, o recurso **“Variáveis do atendimento”** permite ao assistente **criar e manipular variáveis** para armazenar resultados de processamentos intermediários.

**Quando usar:** quando o assistente precisa reter um valor calculado/concluído (ex.: um dado extraído, um retorno de ferramenta) para reusar depois, sem manter todo esse histórico dentro do prompt. O ganho documentado é a **economia de espaço no contexto do chat**: guarda-se o resultado na variável em vez de reenviá-lo integralmente a cada turno.

## 15. Checklist de implantação e boas práticas

1. **Confirme o plano:** valide se a instância tem o motor necessário e se o módulo avançado está contratado.
2. **Separe os papéis:** prompt base para identidade e limites; Conhecimento para fatos; Procedimentos para sequências; Funções para ações.
3. **Escolha o modelo pelo trabalho:** considere mídia, previsibilidade e custo; não assuma que exemplos históricos continuam disponíveis.
4. **Valide credenciais:** salve e teste cada chave, confira saldo e estabeleça limites no provedor.
5. **Restrinja o comportamento:** use baixa temperatura em operações rígidas, filtro de segurança e limite de mensagens.
6. **Aguarde a indexação:** não aprove respostas sobre documentos ainda pendentes.
7. **Teste o caminho completo:** sucesso, falha, transferência, indisponibilidade, mídia, função, conector e limite.
8. **Proteja produção:** o simulador executa ações reais; use dados controlados e confira cada efeito externo.
9. **Meça:** acompanhe perguntas não respondidas, resultados, volume, consultas à base, latência e custo.
10. **Melhore por evidência:** corrija primeiro as lacunas recorrentes da base, as descrições ambíguas de função e os procedimentos incompletos.

## 16. Assistente de IA em grupos (WhatsApp e Telegram)

Um assistente pode ser associado a um grupo de WhatsApp ou do Telegram de uma fila e responder ali dentro, quando citado. Ele não atende o grupo inteiro: responde à mensagem que o chamou, citando quem perguntou, com as ferramentas que você liberou para ele — base de conhecimento, produtos, conectores e funções.

| Cenário | Como o grupo é usado |
|---|---|
| Grupo de plantão com o time comercial | “@financeiro qual o faturamento de hoje?” — o assistente consulta a fonte e responde no grupo. |
| Grupo de suporte com o cliente | O assistente responde dúvidas citado por qualquer participante; o time acompanha e assume quando quiser. |
| Grupo interno de operação | Só usuários do sistema podem acionar ( `internal` ), e o grupo serve de painel de consulta. |

Pré-requisitos: **IA avançada** na instância, fila conectada e os grupos ligados na fila (`wagroupsenabled=1`). Valem filas de WhatsApp com múltiplos dispositivos (2 e 3) e filas de Telegram com bot — grupos e supergrupos. Canais de transmissão do Telegram ficam de fora.

### 16.1 Os grupos de que a fila participa

A lista por fila devolve, para cada grupo, quatro identificadores e quatro estados — e é essa lista que diz se dá para enviar agora:

| Campo | Uso |
|---|---|
| `catalogId` | Id do grupo no catálogo da instância — é o que `users_create` / `users_update` recebem em `wagroups` para dar acesso ao grupo a um usuário. |
| `groupId` | Identificador usado no envio de mensagem, no elemento de fluxo “Enviar mensagem a grupo” e na API de integração. |
| `name`, `participants` | Nome do grupo e quantidade de participantes. |
| `isAdmin`, `onlyAdminsCanSend` | A fila é administradora do grupo e/ou o grupo só aceita mensagens de administradores. |
| `active`, `canSend` | A fila ainda participa e, agora, uma mensagem pode ser enviada (é esta a condição que o envio verifica). |
| `assistant` | `{assistantId, assistantName, handle, trigger}` ou nulo. Um assistente por grupo. |

A lista funciona com a fila desconectada: os grupos já conhecidos continuam aparecendo, com `canSend` falso. Sem `queueId`, ela devolve todas as filas com grupos ligados.

### 16.2 Associar o assistente e definir quem pode acionar

```
queue_groups_set_assistant {
  "queueId": 45,
  "groupId": "1203630...@g.us",
  "assistantId": 12,
  "handle": "financeiro",
  "trigger": "admins"
}
```

| `trigger` | Quem aciona | Quando usar |
|---|---|---|
| `all` | Qualquer participante do grupo | Grupo com cliente. Todos passam a usar as ferramentas configuradas no assistente — base de conhecimento, produtos, conectores e funções —, então confirme com o responsável antes de ligar. |
| `admins` | Administradores do grupo e usuários do sistema | Time interno com muitas pessoas no grupo. |
| `internal` | Só usuários do sistema, escrevendo pelo Chat interno | Consulta de indicadores sem expor o assistente ao cliente. |

- O assistente só responde quando a mensagem traz `@<handle>` (ex.: `@financeiro, qual o faturamento de hoje?` ) ou quando é resposta a uma mensagem dele. O gatilho vale também para quem escreve no grupo pelo Chat interno.
- Para remover, envie `assistantId: null`.
- **No grupo, o assistente não transfere, não encerra, não mostra botões, não monta carrinho e não cria acompanhamentos** — essas ações continuam existindo apenas no atendimento individual. Se o roteiro precisa delas, o caminho é o grupo abrir um atendimento e continuar no privado.
- Só age com a fila conectada e os grupos ligados.

> **Tetos de acionamento:** 30 por grupo por hora, 10 por pessoa por grupo por hora, 8 por grupo em 2 minutos e 300 por instância por hora. Mensagem com mais de 5 minutos (acumulada durante uma reconexão) não aciona o assistente — é proteção contra rajada de histórico.

### 16.3 Enviar mensagem ao grupo pela fila

Além do assistente, a fila pode publicar no grupo em nome do sistema, sem nome de agente: é o que o elemento de fluxo “Enviar mensagem a grupo” e a ferramenta de envio fazem.

- A mensagem chega às **pessoas reais** do grupo e não pode ser desfeita — envie apenas o que foi pedido. Ela também aparece no Chat interno para quem tem acesso ao grupo.
- No Telegram sai pela conta da fila, nunca pelo bot; em supergrupo com tópicos, vai ao tópico Geral.
- Condições: fila conectada, a fila participa do grupo e, se o grupo só aceita mensagens de administradores, a fila é administradora. Tudo isso está em `canSend`.
- No máximo **1 envio por segundo por fila**: envios em sequência esperam a vez e, com muitos pendentes, são recusados ( `RATE_LIMITED` ).

### 16.4 Exemplo ponta a ponta

1. Liste os grupos da fila e confirme `canSend` verdadeiro no grupo de interesse.
2. Prepare o assistente com a fonte do dado: uma tabela no Datastore ou um relatório, expostos como ferramenta dele (ver Datastore — assistentes e extensões ).
3. Associe com `handle` curto e fácil de digitar ( `financeiro` ) e `trigger: "admins"` para o primeiro teste.
4. No grupo, escreva `@financeiro qual o faturamento de hoje?`. A resposta chega citando quem perguntou.
5. Confira o comportamento no histórico do atendimento do grupo e, se o resultado estiver correto, avalie mudar o gatilho para `all`.
6. Para publicar um aviso programado, use o elemento de fluxo na automação agendada, com o `groupId` do grupo — respeitando o limite de um envio por segundo.

---

# Controle remoto da tela do cliente pelo assistente de IA

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/ia-controle-remoto.html*

**Resumo.** O assistente pede licença ao cliente no meio da conversa e, aceito o pedido, vê a tela dele — e no modo completo clica, digita e rola por ele. É o recurso que transforma “não estou conseguindo” em uma orientação feita dentro da própria página, sem pedir que o cliente instale algo.

## 1. O que o recurso faz

O **Controle remoto** é um conector de assistente: entra na configuração do assistente como qualquer outra ferramenta (catálogo, CRM, mensagens) e entrega ao modelo um conjunto de ações sobre a tela do cliente. O gatilho é conversacional — o cliente relata um problema e o assistente decide pedir acesso. Nada acontece na tela sem resposta positiva a um cartão de consentimento.

O alcance depende do canal em que o cliente está falando:

- **No site**, com o WebChat incorporado e o carregador atualizado: o assistente opera a *página* do site. A permissão vale para todas as abas abertas do mesmo site, mas ele vê e opera **uma aba por vez** e pode trocar de aba. A janela do chat também pode ser ocultada enquanto ela cobre justamente o que precisa ser visto.
- **No aplicativo desktop** do WebChat: o assistente opera a tela do computador e, só nesse contexto, também lê e grava a área de transferência — útil para levar um código de barras ou um número entre a conversa e o sistema do cliente.

> **O recurso é exclusivo de atendimento externo em fila de WebChat 2.0.** Não existe em WhatsApp, Telegram, Instagram, e-mail nem em ligação. Se a operação atende por WhatsApp, o caminho equivalente continua sendo o Suporte Remoto com vídeo descrito em Suporte Visual Remoto.

## 2. Três recursos que parecem o mesmo

“Acesso à tela do cliente” aparece em três lugares diferentes do produto, com atores diferentes. Confundir os três é a origem da maior parte dos chamados de suporte — inclusive de reclamação de que “o botão não aparece”.

| Recurso | Quem opera | O que o cliente vê | Onde é acionado |
|---|---|---|---|
| Suporte Remoto | O atendente, com vídeo e áudio ao vivo, desenhando sobre a imagem da câmera do cliente | Um link que abre a câmera no navegador, sem instalar nada | Menu de assistência remota do atendimento, opção Iniciar suporte remoto |
| Assistência remota | O atendente, vendo e operando a tela ou a página do cliente | Um pedido de acesso a esta tela, com opção de interromper a qualquer momento | Mesmo menu, opção Iniciar assistência remota; só o titular do atendimento pode iniciar |
| Controle remoto (este capítulo) | O assistente de IA, a partir da conversa | O mesmo pedido de acesso, identificado como assistente virtual | Conector cadastrado no assistente; nenhum botão no painel do atendente |

Os três dependem da mesma permissão de fila e do mesmo saldo de licenças, mas o recurso de IA não é acionado à mão: quem decide pedir acesso é o modelo, e apenas quando o cliente descreve uma dificuldade que exige ver a tela. No painel do atendente não existe botão de “enviar controle remoto do assistente” — procurá-lo é perda de tempo.

## 3. Pré-requisitos

Faltando qualquer item desta lista, o conector é **ignorado em silêncio**: o assistente continua atendendo, mas sem nenhuma ferramenta de tela. Não há mensagem de erro na conversa, o que torna a conferência prévia obrigatória.

| Requisito | Como conferir | O que acontece se faltar |
|---|---|---|
| Modelo com entrada de imagem | O catálogo de conectores devolve a lista de modelos compatíveis em `imageModels`; no editor, o modelo do assistente precisa aceitar imagem | O conector é ignorado. Um modelo só de texto não tem como ler as capturas — de nada adianta habilitar as ferramentas |
| Fila de WebChat 2.0 | Tipo da fila igual a 26 (WebChat 2.0), e não uma fila de WhatsApp ou de telefonia | O conector não entra em operação; o requisito de tipo é declarado pelo próprio catálogo |
| Assistência remota permitida na fila | Cadastro da fila, campo `allowremotesupport` | Sessão recusada; é a mesma trava que impede o atendente de iniciar assistência |
| Licença de assistência remota livre | Saldo de licenças da instância — o mesmo dos atendentes | Sem vaga, o assistente é avisado da recusa e passa a orientar por mensagens, sem acesso |
| Cliente pronto | Página do site com o carregador atualizado do WebChat, ou o aplicativo desktop instalado | O cartão de consentimento não chega; o pedido expira |

> **O assistente precisa estar configurado para usar a fila certa.** Um assistente que atende várias filas ao mesmo tempo só exerce o controle remoto quando a conversa acontece em uma fila de WebChat 2.0. Nas demais, o conector fica inerte — o que costuma ser lido como “funciona em um número e não em outro”.

## 4. O pedido de consentimento

O acesso começa com uma pergunta ao cliente, não com uma captura. O assistente chama a ferramenta de pedido de acesso e o cliente recebe um cartão na tela; a ferramenta **fica esperando a resposta** dentro do mesmo passo do assistente.

*Figura: O caminho feliz importa menos que os três atalhos de saída: recusa, silêncio e interrupção. Todos precisam estar previstos no texto do assistente, porque o retorno de cada um é diferente.*

O tempo de espera é configurável (30 a 300 segundos, padrão 120). Sem resposta nesse intervalo, o pedido é cancelado e o assistente recebe a informação de que não houve aceite — o que ele faz com isso é decisão do prompt, não do recurso. O padrão recomendado é seguir com orientação por texto e oferecer outra forma de ajuda.

Do lado do cliente, a interface deixa um aviso permanente enquanto o acesso está ativo, com a opção de encerrar. O texto é o mesmo componente usado na assistência feita por uma pessoa, com a identificação trocada para “assistente virtual”: *“Pedido de acesso do suporte a esta tela. Clique para ver e responder.”* e, durante a sessão, *“Assistente virtual do suporte com acesso a esta tela. Clique para interromper.”* Em instâncias com a marca do fornecedor, as mesmas frases aparecem com o nome da marca no lugar de “suporte”.

## 5. Modos de acesso: ver e controlar

O modo é uma escolha de configuração do conector, não do modelo. Ele define o que o pedido de consentimento pede ao cliente e, principalmente, quais ferramentas são carregadas:

| Modo | O pedido ao cliente | Ferramentas disponíveis | Quando usar |
|---|---|---|---|
| `control` (padrão) | Ver e operar a tela | Todas as permitidas no canal, incluindo clique, digitação, teclas, rolagem, arraste e área de transferência | Cliente travado em um formulário, erro em etapa específica, dificuldade de localizar um botão |
| `view` | Só ver a tela | As de entrada não são carregadas; as de abas continuam disponíveis | Diagnóstico e conferência de dados na tela, com postura mais conservadora de privacidade |

> **Comece em `view`.** O modo somente visualização resolve a maior parte dos casos (“o botão fica no canto superior”, “o campo está marcado como pendente”) sem que o assistente toque em nada do cliente. Trocar para `control` depois é uma alteração de um campo, sem reinstalar nada.

## 6. As ferramentas do conector

O conector expõe dezesseis ferramentas. As três primeiras são o núcleo e entram em qualquer lista de permissões; as demais podem ser liberadas ou bloqueadas uma a uma. A coluna **entrada** marca as ferramentas de operação — justamente as que desaparecem no modo `view`.

| Ferramenta | O que faz | Entrada | Onde existe | Geração |
|---|---|---|---|---|
| `remote_request_access` | Pede ao cliente permissão para ver (e, no modo controle, operar). O cliente vê o cartão e responde; a ferramenta aguarda | não | site e aplicativo | 1 |
| `remote_screenshot` | Captura a tela atual em JPEG. Todas as coordenadas das ações se referem à captura completa mais recente | não | site e aplicativo | 1 |
| `remote_end_access` | Devolve o controle ao cliente e encerra o acesso remoto | não | site e aplicativo | 1 |
| `remote_zoom` | Amplia uma região da última captura para leitura de detalhes, sem mudar o espaço de coordenadas | não | site e aplicativo | 1 |
| `remote_mouse_move` | Move o ponteiro até um ponto da tela (passar por cima) | sim | site e aplicativo | 1 |
| `remote_click` | Clique em um ponto: esquerdo, direito ou do meio; simples, duplo ou triplo | sim | site e aplicativo | 1 |
| `remote_drag` | Arrasta de um ponto a outro | sim | site e aplicativo | 1 |
| `remote_type` | Digita um texto no campo em foco | sim | site e aplicativo | 1 |
| `remote_key` | Pressiona uma tecla ou combinação ( `Enter`, `Tab`, `ctrl+a` ) | sim | site e aplicativo | 1 |
| `remote_scroll` | Rola a tela ou o painel sob um ponto | sim | site e aplicativo | 1 |
| `remote_wait` | Espera até cinco segundos e captura de novo, para carregamentos | não | site e aplicativo | 1 |
| `remote_clipboard_get` | Lê o texto da área de transferência do computador do cliente | não | só aplicativo desktop | 1 |
| `remote_clipboard_set` | Grava um texto na área de transferência do computador do cliente | sim | só aplicativo desktop | 1 |
| `remote_list_tabs` | Lista as abas do site abertas pelo cliente: título, endereço, em qual ele está e qual está sob controle | não | só no site | 2 |
| `remote_switch_tab` | Passa a ver e operar outra aba do mesmo site e captura a tela dela | não | só no site | 2 |
| `remote_chat_window` | Oculta ou reexibe a janela do chat quando ela cobre o que é preciso ver ou clicar | sim | só no site | 3 |

> **Coordene as ações pelas coordenadas da captura.** O modelo trabalha com o retângulo da última captura completa: ampliar com `remote_zoom` ajuda a ler, mas não desloca o sistema de coordenadas. Depois de uma rolagem ou de uma troca de aba, a referência muda — a captura seguinte é que vale. Essa é a causa mais comum de clique no lugar errado quando o prompt não instrui o modelo a capturar antes de cada ação.

Um detalhe de operação: fechar a janela do chat pelo `remote_chat_window` é reversível e temporário. O botão do chat continua na página e a janela volta sozinha ao fim do acesso — por isso a ferramenta é classificada como de entrada, e não existe no modo somente visualização.

## 7. Ajustes de custo e legibilidade

Seis campos controlam o comportamento do conector. Os quatro últimos existem porque captura de tela é imagem enviada a um provedor de IA: cada captura é cobrada como entrada de visão, e a diferença entre uma configuração econômica e uma configuração generosa aparece na fatura antes de aparecer em qualquer relatório.

| Campo | Faixa e padrão | Efeito prático |
|---|---|---|
| `controlMode` | `control` (padrão) ou `view` | Define o pedido de consentimento e as ferramentas de entrada carregadas |
| `maxScreenshotsInContext` | 1 a 5; padrão 2 | Quantas capturas recentes o modelo continua vendo dentro do mesmo turno. As mais antigas são trocadas por um aviso, em lotes. Entre turnos nenhuma imagem é mantida |
| `consentTimeoutSec` | 30 a 300; padrão 120 | Tempo que o cartão de consentimento fica aberto. Sem resposta, o pedido é cancelado |
| `autoScreenshot` | verdadeiro (padrão) / falso | Verdadeiro: depois das ações de um passo (clique, digitação, rolagem) o modelo recebe uma captura nova automaticamente, economizando uma chamada. Falso: ele precisa pedir |
| `screenshotMaxEdge` | 768 a 1920 px; padrão 1280 | Maior lado da captura enviada ao modelo. Maior é mais legível e mais caro |
| `jpegQuality` | 40 a 90; padrão 70 | Compressão JPEG. Abaixo de 50, texto pequeno e ícones finos começam a borrar |

Uma configuração que funciona bem na prática: `view` com `maxScreenshotsInContext: 2`, `screenshotMaxEdge: 1280` e `jpegQuality: 70` para diagnóstico; ao passar para `control`, subir a resolução para 1600 apenas se o site tiver texto pequeno ou tabelas densas. Aumentar o número de capturas no contexto ajuda em fluxos de vários passos, mas multiplica o custo de cada turno — quatro capturas é o teto razoável para formulários longos.

## 8. Como configurar

O conector é um item do catálogo de conectores do assistente. No editor, ele aparece na lista de conectores pré-definidos, na categoria **Atendimento**, com o nome **Controle remoto**. Habilitar significa adicionar o item ao assistente, preencher os campos do modo e salvar — não há instalação, licença por conector nem chave de API.

1. Abra o assistente que atende a fila de WebChat 2.0 e confirme que o modelo escolhido aceita imagem.
2. Na aba de conectores, localize **Controle remoto** e adicione. Dê um nome que faça sentido no prompt (“Acesso à tela do cliente”) e uma descrição que diga *quando* usar — o modelo decide a chamada lendo esse texto.
3. Ajuste o modo e os campos de captura conforme a seção anterior.
4. Acrescente ao prompt a regra de conduta: pedir acesso apenas quando o cliente relatar dificuldade visual, encerrar o acesso ao terminar, e não insistir depois de uma recusa.
5. Salve e faça um atendimento de teste real em uma fila de WebChat 2.0 — a aba de teste do assistente não suporta o recurso.

Pela API, o conector vive no array `presets` do assistente. Cada item tem um `id` (UUID) próprio, o `type` igual ao identificador do catálogo (`remote-control`), o `enabled` em 1 e os campos do modo no mesmo nível. O exemplo abaixo é o payload de atualização de um assistente com o conector em modo visualização:

```
{
  "id": 42,
  "presets": [
    {
      "id": "0b0c3a52-6f7d-4d59-9a8e-2f3b6c1d9e4a",
      "type": "remote-control",
      "name": "Acesso à tela do cliente",
      "description": "Use quando o cliente não conseguir concluir uma ação no site e precisar de ajuda para localizar um campo, um botão ou uma mensagem de erro.",
      "enabled": 1,
      "params": {},
      "controlMode": "view",
      "maxScreenshotsInContext": 2,
      "consentTimeoutSec": 120,
      "autoScreenshot": true,
      "screenshotMaxEdge": 1280,
      "jpegQuality": 70,
      "progresslabel": "Analisando a sua tela"
    }
  ]
}
```

Quatro cuidados ao editar por API:

- Leia o assistente antes de gravar. O item já existente tem um `id` (UUID da instância) próprio — reenviar sem ele cria um segundo conector, e **só o primeiro conector habilitado deste tipo é usado**.
- Ao criar o conector por API, informe um `id` próprio (UUID) no item. Sem ele o conector fica salvo na configuração do assistente mas não é carregado: o atendimento termina sem nenhuma mensagem do assistente.
- `progresslabel` é o texto que o cliente vê enquanto a ferramenta roda. Sem ele, aparece o rótulo padrão da ferramenta. É a diferença entre “Analisando a sua tela” e um rótulo técnico em inglês.
- Habilitar o conector sem `enabledTools` libera todas as ferramentas do modo. Para restringir, veja a seção seguinte.

Se o assistente for criado pela API, confira o campo `msgslimit` (Limite de mensagens) antes do teste: um assistente novo pode vir com zero e encerrar o primeiro atendimento com `limit_reached`.

## 9. Gerações de ferramentas e o campo enabledTools

As ferramentas do conector cresceram em três levas: treze na primeira geração, as duas de abas na segunda e a da janela do chat na terceira. Como conector é configuração gravada em banco, o produto precisou de uma regra para que instalações antigas recebessem ferramentas novas *sem* que ninguém fosse obrigado a reeditar a lista.

| Situação da lista `enabledTools` | O que o produto faz |
|---|---|
| Omitida ou vazia | Todas as ferramentas do modo são liberadas |
| Contém exatamente todas as ferramentas das gerações anteriores, e nenhuma da geração nova | É tratada como “lista completa de antes”: recebe automaticamente as ferramentas novas da geração |
| Já cita alguma ferramenta da geração nova, ou está sem alguma das anteriores | Fica exatamente como está — é uma escolha deliberada de quem configurou |
| Quaisquer casos | `remote_request_access`, `remote_screenshot` e `remote_end_access` entram sempre |

O campo `toolsGeneration` registra quantas gerações a lista já considera. Ele é gravado pelo editor e serve para os dois lados: para *manter* deliberadamente uma ferramenta nova fora, envia-se `toolsGeneration` igual ao número de gerações do catálogo — assim a lista passa a ser lida ao pé da letra. Ao reenviar um conector lido da instância, mantenha o `toolsGeneration` que veio; reescrever esse número é o jeito mais fácil de liberar ou bloquear ferramentas sem querer.

> **Isso importa em auditoria de privacidade.** Uma lista antiga que não citava a área de transferência passa a citar, se o conector tiver todas as treze originais e nenhuma das novas. Se a política da operação não admite leitura de área de transferência, a lista precisa ser editada de forma explícita — não basta confiar no que estava gravado no ano anterior.

## 10. Site e aplicativo desktop: o que muda

| Capacidade | Site com WebChat incorporado | Aplicativo desktop do WebChat |
|---|---|---|
| O que o assistente vê | A página do site, em uma aba por vez | A tela do computador |
| Trocar de contexto | `remote_list_tabs` e `remote_switch_tab`: lista as abas do mesmo site e alterna entre elas | Não se aplica |
| Janela do chat atrapalhando | `remote_chat_window` oculta e reexibe | Não se aplica |
| Área de transferência | Não disponível | `remote_clipboard_get` e `remote_clipboard_set` |
| Limite de alcance | Só o mesmo site: outra aba de outro domínio fica fora | A tela inteira do computador |

Na prática, o site é o cenário de co-navegação: o cliente está no meio de um cadastro, o assistente vê a mesma página e aponta o campo. O aplicativo desktop é o cenário de suporte a sistema instalado, quando o problema está em um programa que não é o site — e aí a área de transferência resolve o vai-e-vem de códigos.

## 11. Limites do recurso

| Situação | Comportamento |
|---|---|
| Aba “Testar” do assistente | Não funciona — o recurso exige um atendimento real em fila de WebChat 2.0 |
| Modo copiloto (envio em nome do agente) | Não funciona |
| Ligação de voz | Não funciona; o conector não entra em atendimento telefônico |
| Execução única de fluxo (teste de automação) | Não funciona |
| Histórico da conversa | As capturas vão para o provedor de IA do assistente e não ficam no histórico; sobra apenas um recibo de texto da ação |
| Dois conectores de controle remoto habilitados | Só o primeiro é usado; o segundo é ignorado |
| Busca de ferramentas (assistentes com muitas ferramentas) | As ferramentas de controle remoto contam para o limiar que passa a esconder parte das ferramentas atrás da busca, mas elas próprias nunca são escondidas |
| Saldo de licenças | Cada sessão consome uma licença de assistência remota, do mesmo saldo dos atendentes; sem vaga, o assistente é avisado e orienta por mensagens |

## 12. Casos de uso

| Cenário | Modo | Como o assistente conduz |
|---|---|---|
| Cadastro travado no site | `control` | Cliente diz que “o botão de finalizar não funciona”. O assistente pede acesso, captura, identifica o campo obrigatório em branco e preenche ou aponta; encerra o acesso ao concluir |
| Leitura de mensagem de erro | `view` | O cliente não consegue copiar o código do erro. O assistente captura, amplia a região com `remote_zoom` e lê o texto — sem tocar em nada |
| Segunda aba com o pedido | `control` | A informação necessária está em outra aba do mesmo site. O assistente lista as abas, muda para a certa, lê o dado e volta |
| Chat cobrindo o menu | `control` | A janela do chat fica em cima do menu que precisa ser clicado. O assistente oculta a janela, opera e a janela volta ao final |
| Sistema instalado no computador | `control` | Cliente usa o aplicativo desktop. O assistente lê o número do pedido na área de transferência, confere na tela e devolve o código de rastreio já copiado |
| Onboarding assistido | `view` | Primeiro acesso do cliente à área restrita: o assistente acompanha a tela e orienta etapa por etapa, sem operar |

## 13. Roteiro de teste ponta a ponta

1. Confirme os quatro pré-requisitos: modelo com imagem, fila de WebChat 2.0, assistência remota permitida na fila e licença livre.
2. Cadastre o conector em modo `view` e publique a versão do assistente.
3. Abra o WebChat no site com o carregador atualizado (não use a aba de teste) e inicie uma conversa na fila correta.
4. Escreva algo que exija ver a tela (“não acho o campo de e-mail”). O cartão de consentimento deve aparecer; aceite.
5. Verifique se a captura chegou: a resposta do assistente deve descrever um elemento real da página, não uma suposição.
6. Peça uma ação de clique. Em `view`, o assistente deve orientar em vez de agir — é o sinal de que as ferramentas de entrada não foram carregadas.
7. Troque para `control`, repita e observe o clique acontecer. Depois peça para encerrar: a tela deve voltar ao cliente e o pedido de novo acesso deve funcionar na sequência.
8. Teste a recusa: recuse o cartão e confirme que o assistente volta a orientar por texto, sem insistir.
9. Teste a interrupção: durante a sessão, clique para interromper e confirme que o acesso cai imediatamente e que o assistente percebe a interrupção.
10. Por último, confira o consumo de licenças durante a sessão e o custo de visão no painel do provedor depois de uma conversa típica.

## 14. Problemas comuns

### O assistente nunca pede acesso

Na ordem: o modelo aceita imagem? a fila é WebChat 2.0? a assistência remota está permitida no cadastro da fila? o conector está com `enabled` em 1 e é o primeiro do tipo? Por fim, o prompt menciona a possibilidade e descreve quando usar — sem isso, o modelo simplesmente não escolhe a ferramenta.

### O cartão não aparece para o cliente

O cliente está na página com o carregador antigo do WebChat ou em um navegador embutido de aplicativo que bloqueia o componente. O cartão só é entregue com o carregador atualizado; no aplicativo desktop, com o aplicativo instalado.

### Funciona em um atendimento e não em outro

Provavelmente são filas diferentes. O recurso é exclusivo de WebChat 2.0; em qualquer outro tipo de fila o conector fica inerte, mesmo habilitado no assistente.

### O assistente clica no lugar errado

As coordenadas valem para a última captura completa. Se o prompt não instrui a capturar antes de cada ação — ou se houve rolagem, troca de aba ou carregamento entre a captura e o clique — o alvo muda. Com `autoScreenshot` ligado, boa parte disso desaparece; a instrução explícita no prompt resolve o resto.

### A sessão não abre e o assistente avisa que não conseguiu

Saldo de licenças de assistência remota esgotado. A sessão do assistente consome do mesmo saldo dos atendentes — duas sessões simultâneas precisam de duas licenças livres. Libere uma sessão ativa ou amplie o saldo.

### O assistente vê a tela mas não consegue operar

O conector está em `view`. Nesse modo as ferramentas de entrada não são carregadas de propósito — não é falha, é a configuração. Mude para `control` e publique a versão.

### A captura chega ilegível

Resolução e qualidade baixas para o tipo de tela. Suba `screenshotMaxEdge` para 1600 e `jpegQuality` para 75–80. Em contrapartida, cada captura passa a custar mais — vale medir antes de generalizar a mudança.

## 15. O que não é público

Alguns pontos são decisão do modelo, não configuração: quando pedir acesso, como redigir o pedido, quanto detalhe descrever e quando encerrar. Isso vem do prompt do assistente, e não existe campo no conector para fixar esse comportamento. Da mesma forma, o custo exato por captura depende do provedor e do modelo escolhidos — o que o produto controla é o tamanho e a quantidade de imagens enviadas, exatamente os campos da seção 7.

---

# Desempenho, versões e custos do assistente de IA

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/ia-assistentes-desempenho-custos.html*

**Resumo.** Cada assistente tem um painel próprio com o que aconteceu nos atendimentos, um histórico do que mudou a cada salvamento e um relatório de custo por atendimento, por contexto e por modelo. Os três respondem perguntas diferentes — e é justamente por isso que precisam ser lidos juntos.

## 1. As três visões e onde elas ficam

Na tela **Assistentes de atendimento**, cada linha da grade traz, à direita, os atalhos do assistente daquela linha. Os dois que interessam a este capítulo são o gráfico e a moeda:

| Atalho na linha | O que abre | Para que serve |
|---|---|---|
| Dashboard de estatísticas (ícone de barras) | Janela Dashboard, com as abas Desempenho, Histórico de alterações e Versões | Entender o comportamento do assistente: volume, resultado, motivo de saída, horários, filas e o que mudou entre uma configuração e outra. |
| Custos do assistente (ícone de moedas) | Janela Custos do assistente, com as abas Visão geral, Atendimentos, Copiloto e grupos, Modelos e Versões | Ver quanto o assistente consumiu, onde esse consumo aconteceu e quanto custou cada atendimento resolvido. |
| Perguntas não respondidas | Lista de perguntas que o assistente não soube responder | Priorizar lacunas de conhecimento. Ver o capítulo de IA. |
| Últimos atendimentos | Lista dos atendimentos recentes do assistente | Conferir caso a caso o que o painel mostra agregado. |
| Configurar assistente | Editor do assistente | Alterar prompt, conhecimento, funções e conectores. Cada salvamento passa a aparecer no histórico. |

*Figura: Os atalhos ficam no fim de cada linha, sempre visíveis: o gráfico abre o *Dashboard* e a moeda abre *Custos do assistente*. Os nomes dos assistentes foram desfocados nesta imagem.*

## 2. Qual é a base dos números

Antes de comparar dois assistentes — ou o mesmo assistente em dois meses — vale fixar quatro regras que explicam quase toda leitura errada:

- **O recorte é por data de início do atendimento.** Um atendimento que começou em março e terminou em abril entra em março.
- **O resultado é o que o assistente registrou.** Enquanto ele não fecha um desfecho, o atendimento conta como *Em andamento* — inclusive quando já foi encerrado por outra pessoa ou por uma regra. Isso é o que faz um assistente parecer “sem sucesso” mesmo tendo conversado muito.
- **A comparação é com o período anterior de mesmo tamanho.** Um recorte de 1 a 31 de agosto é comparado com 1 a 31 de julho; um recorte de 30 dias é comparado com os 30 dias imediatamente anteriores.
- **O período escolhido vale apenas para a aba Desempenho.** A própria janela avisa isso com a etiqueta *O período vale só para a aba Desempenho*. Histórico e versões são sempre completos; no relatório de custo, a aba *Versões* também não depende do período.

### 2.1 Períodos disponíveis

O seletor **Período** abre com *Últimos 30 dias* e oferece *Este mês*, *Mês anterior*, *Últimos 7 dias*, *Últimos 90 dias* e *Personalizado*. No modo personalizado aparecem os campos **De** e **Até** e o botão **Aplicar**. O intervalo é validado na hora:

- *Informe as duas datas do período.* — falta uma das pontas.
- *A data inicial é posterior à data final.* — as datas estão invertidas.
- *O período pode ter no máximo 366 dias.* — recortes maiores precisam ser fatiados.

> **Sem dados, a tela diz o que fazer.** Quando o recorte não tem atendimentos suficientes para desenhar os gráficos, eles são substituídos por *Nenhum atendimento neste período* e pela sugestão *Escolha um período maior para ver os gráficos.* Para ver tendência use 90 dias; para investigar um dia específico, use o modo personalizado.

## 3. Aba Desempenho

É o retrato do assistente no período: oito indicadores no topo, cinco contadores de apoio, quatro gráficos e uma tabela por fila. Cada indicador traz um ícone de informação com a definição oficial — o texto abaixo reproduz o que a tela explica.

### 3.1 Indicadores principais

| Indicador | O que conta | Como interpretar |
|---|---|---|
| Atendimentos | Atendimentos e ligações em que o assistente atuou, iniciados no período. | Quando há ligações, a linha de apoio mostra quantas foram por voz. É o denominador de todos os percentuais. |
| Taxa de sucesso | Atendimentos que o assistente concluiu com resultado de sucesso. | Fica “—” quando não há resultado registrado no período — o que é diferente de 0%. |
| Taxa de falha | Atendimentos que terminaram com resultado de falha. | Sucesso + falha + neutro + em andamento fecham o total de atendimentos. |
| Transferências | Atendimentos que saíram do assistente por transferência — feita por ele ou por fora dele. | Transferir não é erro: é o desfecho esperado quando o assunto exige uma pessoa. O que se acompanha é a proporção. |
| Duração média | Tempo médio dos atendimentos encerrados no período. | A linha de apoio traz Até o resultado: …, o tempo médio até o assistente registrar o desfecho. |
| CX Score médio | Nota de 1 a 5 dada pela análise de IA de cada atendimento. | A linha de apoio mostra quantas notas entraram na média. Sem notas, aparece Sem notas no período. |
| Avaliação média | Média das avaliações dadas pelos clientes na pesquisa de satisfação. | Depende da pesquisa estar ativa na fila e de o cliente responder. Sem respostas, Sem avaliações no período. |
| Em andamento agora | Atendimentos com este assistente ainda abertos neste momento. | Recorte de agora, não do período: serve para saber se há conversa travada em andamento. |

### 3.2 Contadores de apoio

Abaixo dos indicadores principais há uma faixa menor, com o volume de trabalho do assistente: **Mensagens enviadas** (enviadas pelo assistente aos clientes), **Mensagens recebidas** (dos clientes), **Consultas à base de conhecimento**, **Funções executadas** (funções, conectores e procedimentos) e **Tempo em ligações**, que mostra também quantas ligações compõem o total.

Essa faixa é o melhor lugar para descobrir *por que* o custo subiu sem o volume de atendimentos subir: mais consultas por atendimento, mais funções executadas ou chamadas de voz mais longas explicam consumo mesmo com a mesma quantidade de conversas.

### 3.3 Dia a dia

Barras de *Atendimentos* e *Transferências* no eixo da esquerda e uma linha de *Taxa de sucesso* no eixo da direita, com os dias organizados na ordem do calendário. Duas leituras úteis:

- Pico de barras com linha de sucesso baixa indica dia atípico — vale abrir o mesmo recorte na aba *Por fila* para descobrir se o volume veio de uma fila específica.
- Barras de transferência acompanhando o volume, com taxa de sucesso estável, indicam que o assistente está triando e encaminhando como deveria.

### 3.4 Distribuição de resultados

Rosca com os quatro desfechos possíveis: **Sucesso**, **Falha**, **Neutro** e **Em andamento**. Só aparecem as fatias com valor maior que zero — uma rosca dominada por *Em andamento* é o sintoma clássico de assistente que conversa e não conclui: o desfecho nunca é registrado.

### 3.5 Motivo de saída

A segunda rosca mostra *por onde* o atendimento saiu do assistente. São quatro rótulos fixos:

| Motivo | Definição na tela |
|---|---|
| Transferido fora do assistente | Transferido por um atendente ou por uma regra fora do assistente. |
| Transferido pelo assistente | O próprio assistente transferiu o atendimento. |
| Encerrado fora do assistente | Encerrado por um atendente, pelo cliente ou por uma regra fora do assistente. |
| Encerrado pelo assistente | O próprio assistente encerrou o atendimento. |

A diferença entre “pelo assistente” e “fora do assistente” é o que separa autonomia de intervenção humana. Uma proporção alta de *Transferido fora do assistente* costuma significar que o time assume a conversa antes de o assistente terminar — normalmente por falta de confiança no roteiro, não por falha técnica.

### 3.6 Quando os atendimentos acontecem

Mapa de calor de segunda a domingo por hora do dia (0 a 23). A legenda vai de *menos* a *mais* e cada quadro mostra, ao passar o mouse, o dia, a hora, o total de atendimentos e a taxa de sucesso daquela combinação. Use para decidir janela de atendimento e escala: blocos escuros fora do horário comercial indicam demanda que hoje cai em fila sem gente.

### 3.7 Por fila

Fecha a aba com a distribuição por fila: **Fila**, **Total** e os percentuais de **Sucesso**, **Falha** e **Transf.** sobre o total daquela fila, ordenado do maior volume para o menor. Atendimentos sem fila aparecem como *Sem fila*.

> **Percentual, não contagem.** Nas colunas Sucesso, Falha e Transf. o número é a fatia da fila, não a quantidade. Uma fila com 1.046 atendimentos e 0% de sucesso tem 1.046 conversas sem desfecho registrado — o problema está no encerramento, não no volume.

*Figura: Um recorte de seis meses com dados reais: volume concentrado em poucos dias, rosca de resultado dominada por *Em andamento* e transferências aparecendo em uma única fila. Nome do assistente e nomes das filas foram desfocados.*

## 4. Aba Histórico de alterações

O histórico não é um log técnico: é a linha do tempo das configurações salvas do assistente, com o que mudou em cada uma. A tela explica o próprio escopo — *Todas as alterações salvas neste assistente, independentemente do período escolhido.*

### 4.1 O que é registrado

- **Cada salvamento, de qualquer origem.** A própria tela diz: *Cada vez que alguém salvar este assistente, pelo painel ou pelo MCP, a alteração aparece aqui com o que mudou.* O rótulo de origem aparece como *Painel* ou *MCP*.
- **Quem salvou.** O nome do usuário; quando não há identificação, aparece *Usuário não identificado*.
- **Quais campos mudaram.** Um conjunto de etiquetas resume os campos alterados (até quatro na lista; o restante no detalhe).
- **O antes e o depois.** Selecionar uma alteração abre o detalhe com *Antes* e *Depois*.

### 4.2 Como ler a diferença

Textos longos — contexto inicial, descrição da base, procedimentos — aparecem como diff, linha a linha: `+` para o que entrou, `−` para o que saiu e *… N linhas sem alteração …* para os trechos preservados. Três avisos merecem atenção:

- **Credencial alterada (o valor não é exibido).** Chaves e senhas entram no histórico como evento, nunca como conteúdo — o histórico não é caminho para recuperar segredo.
- **Diferenças demais para comparar linha a linha.** Em mudanças grandes, a tela mostra o texto anterior inteiro e o novo inteiro, sem diff. É sinal de reescrita, não de ajuste fino.
- **Esta alteração não tem detalhes registrados.** O evento existe, mas o conteúdo da alteração não foi guardado — normalmente ajustes anteriores à entrada do recurso.

| Etiqueta | Campo do assistente |
|---|---|
| Criação do assistente | Evento inicial do cadastro |
| Nome do assistente | Nome exibido na lista |
| Assinatura | Assinatura usada nas mensagens |
| Descrição do perfil / Descrição interna | Textos de caracterização do assistente |
| Contexto inicial | Prompt principal |
| Descrição da base de conhecimento / Resultados da busca | Como a base é descrita e quantos resultados a busca traz |
| Automação de pré-processamento / pós-processamento | Fluxos ligados antes e depois da resposta |
| Limite de mensagens | Teto de mensagens por atendimento |
| Funções, Servidores MCP, Conectores, Procedimentos | Ferramentas que o assistente pode executar |
| FAQs e grupos de FAQ | Conteúdo de conhecimento vinculado |

### 4.3 O bloco de impacto

Depois do diff, a alteração mostra o efeito medido: *Depois desta alteração:* com o número de **Sucesso** e o **Custo por sucesso** do período seguinte àquele salvamento. É o único lugar do produto que responde “essa mudança de prompt melhorou alguma coisa?” com número em vez de opinião. Dois avisos qualificam a leitura:

- **amostra pequena (N atendimentos)** — abaixo de vinte atendimentos a taxa e o custo ainda variam muito.
- **parcial** — parte do consumo usou modelo sem preço conhecido; o custo está subestimado.

### 4.4 Quando a aba está vazia

*Nenhuma alteração registrada ainda* significa que o assistente ainda não foi salvo depois que o recurso entrou em operação. Criar o assistente e nunca editar produz exatamente esse estado. O detalhe à direita mostra *Escolha uma alteração na lista para ver o que mudou.* até você selecionar uma entrada.

*Figura: Estado inicial do histórico: a aba existe desde o primeiro dia, mas só ganha conteúdo a partir do próximo salvamento do assistente.*

## 5. Aba Versões

Cada salvamento que muda a configuração gera uma versão. A aba cruza, versão por versão, o desempenho e o custo do período em que aquela configuração esteve em vigor — e é o lugar correto para responder “a versão nova é melhor que a anterior?”.

- **Até as 15 alterações mais recentes.** O histórico completo continua na aba anterior; aqui entram as quinze últimas.
- **As setas comparam cada versão com a anterior.** Verde é melhora (mais sucesso, menos custo), vermelho é piora.
- **Custos das versões são estimados em dólar** — o mesmo critério do relatório de custo.
- **A primeira versão não tem com o que comparar.** Ela aparece com *Período anterior à primeira alteração registrada.*
- **Menos de 20 atendimentos em uma versão** gera o aviso de que a taxa e o custo ainda podem mudar muito.

O botão **Ver o que mudou nesta versão** leva ao detalhe da alteração correspondente, com o diff da seção 4.

*Figura: Enquanto não há alteração salva, a aba explica a própria regra de funcionamento em vez de mostrar uma grade vazia.*

## 6. Custos do assistente

O relatório de custo responde onde o dinheiro foi consumido, com que modelo e com qual resultado. Ele não é um espelho da fatura do provedor: é uma estimativa calculada a partir do consumo registrado.

### 6.1 Pré-requisito: a chave da empresa

A medição só existe para consumo feito com a **chave própria** cadastrada na IA Avançada. Sem isso a janela abre com *Nenhum consumo neste período* e a explicação: *Este assistente não usou a chave da empresa no período escolhido. Experimente um período maior. A aba Versões não depende do período.* Quando a medição começou no meio do recorte, o aviso muda para *O consumo deste assistente passou a ser medido em dd/mm/aaaa.*

### 6.2 Cotação do dólar

O campo **Cotação do dólar (R$)**, na barra superior, converte os valores estimados em dólar para reais na leitura corrente. O botão ao lado remove a cotação e volta a exibir apenas dólar. É um recurso de leitura: não altera o valor gravado nem a origem do cálculo.

### 6.3 Visão geral

Seis indicadores e três blocos:

| Indicador | Como é calculado |
|---|---|
| Custo total | Soma do consumo do período, com a linha de apoio mostrando quantas chamadas ao modelo entraram. |
| Atendimentos | Atendimentos que começaram no período, com custo atribuído. |
| Custo médio por atendimento | Média por atendimento iniciado. Traz também a mediana (metade custou menos que isso) e 90% até (teto de nove em cada dez atendimentos). |
| Custo por sucesso | Custo de todos os atendimentos — inclusive falhas, neutros e em andamento — dividido pelo número de sucessos. |
| Custo por mensagem | Custo dividido pelas mensagens trocadas. |
| Custo por minuto de voz | Custo das ligações dividido pelos minutos de conversa por voz. |

Os blocos fecham a visão: **Custo dia a dia** (série diária), **Onde o assistente foi usado** — contexto, custo e parte do total, com contextos como Agente, Assistente de IA, URA, Automação, Campanha, API e agendamentos, Celular e Sistema e integrações — e **No que o custo foi gasto**, por categoria, com chamadas, custo e participação.

### 6.4 Atendimentos

Transforma o custo em decisão operacional: **Custo por resultado** (sucesso, falha, neutro, em andamento), **Custo por motivo de saída**, **Custo por fila** e **Os N atendimentos mais caros**, com início, fila, canal, resultado, motivo de saída, duração, mensagens e custo. Em cada linha há o atalho **Ver histórico do atendimento**. O custo mostrado é só deste assistente — não é o custo total daquele atendimento.

### 6.5 Copiloto e grupos

Separa dois usos que não passam pelo fluxo normal: **Copiloto, por usuário** — *Uso do assistente pelos atendentes, dentro dos atendimentos*, com dias com uso, chamadas e custo por usuário — e **Grupos do WhatsApp e do Telegram** — *Respostas do assistente em grupos*, por grupo e por fila. É assim que se descobre se o custo está vindo do atendimento automático ou do apoio ao time.

### 6.6 Modelos

Tabela **Consumo por modelo de IA** com **Modelo**, **Provedor**, **Chamadas**, **Entrada**, **Do cache**, **Saída**, **Raciocínio**, **Áudio**, **Custo** e **Origem do valor**. A dica da tela resume o uso: *Passe o mouse sobre um número para ver a quantidade exata.*

Duas colunas explicam a maior parte das divergências: **Do cache** mostra o que foi reaproveitado (token em cache custa uma fração do token novo) e **Origem do valor** diz se o custo veio do provedor ou do preço de tabela.

### 6.7 Versões

**Efetividade e custo por versão** repete, no relatório de custo, o cruzamento da aba Versões do painel: cada configuração com o desempenho e o custo do período em que esteve em vigor, comparada com a anterior. Não depende do período selecionado.

### 6.8 Avisos que mudam a leitura

| Aviso na tela | O que significa |
|---|---|
| Valores estimados em dólar pelo preço de tabela de dd/mm/aaaa; confira os valores oficiais no painel do provedor. | O cálculo usa tabela de preço, não a fatura. Divergência de centavos é esperada. |
| N chamada(s) usaram um modelo sem preço conhecido e não entram no total: o custo real é maior que o mostrado. | Modelo sem preço cadastrado. O consumo existe, o valor não é somado. |
| O período tem atendimentos demais para uma única consulta: as métricas de atendimento consideram só parte deles. | Recorte excessivo: reduza o período para ter números completos. |
| Nenhum atendimento com este assistente começou no período: todo o custo veio de … | Houve consumo (testes, copiloto, grupos) sem atendimento iniciado — por isso as médias aparecem como “—”. |
| “Testes” é o uso na aba “Testar” do editor e não entra nas métricas de atendimento. | Simulações do editor aparecem como consumo, mas ficam fora das métricas de atendimento. |
| Valor parcial: parte das chamadas usou um modelo sem preço conhecido. | Marca as linhas em que o valor está subestimado. |

*Figura: Sem consumo medido com a chave da empresa, a janela mostra a etiqueta *sem medição ainda* e explica o motivo em vez de exibir zeros.*

### 6.9 Rodadas por resposta

O custo de uma mensagem não é o custo de uma chamada ao modelo: é o custo de quantas rodadas o assistente precisou para responder. Cada rodada consulta ferramentas — base de conhecimento, produtos, carrinho, funções, conectores, MCP — e a redação final também ocupa uma rodada. Por isso a coluna **Chamadas** da tabela de modelos cresce mais rápido que o número de mensagens enviadas.

O teto de rodadas é configurado por assistente (`turnmaxsteps`): 0 usa o padrão de 15, valores explícitos vão de 5 a 40. Quando ele sobe para atender pedidos longos, o consumo por atendimento sobe junto sem que o volume de conversas mude — e é esse descolamento que a faixa de **Consultas à base de conhecimento** e **Funções executadas** mostra na aba Desempenho.

Leitura prática: antes de subir o limite, verifique se o assistente está repetindo consultas que já fez; depois de subir, compare o custo por sucesso do período seguinte com o anterior na aba Versões. Teto maior sem ganho de resolução é custo sem retorno.

O comportamento do limite — o que acontece quando as etapas acabam e por que a resposta final conta como uma delas — está em IA Básica e IA Avançada, seção 10.1.

## 7. Custo por sucesso não é custo médio dos sucessos

> **Custo por sucesso:** custo de *todos* os atendimentos do período — inclusive falhas, neutros e em andamento — dividido pelo número de sucessos. Responde “quanto custou, de fato, cada atendimento resolvido”.
>
> **Custo médio dos atendimentos com sucesso:** média apenas entre os atendimentos que terminaram com sucesso. Responde “quanto custa um atendimento quando dá certo”.
>
> Os dois números são diferentes por definição, e o segundo é sempre menor ou igual ao primeiro. Comparar um com o outro como se fossem o mesmo indicador é o erro mais comum em relatório de custo de IA.

## 8. Roteiro de leitura em sete passos

1. **Escolha o período e olhe só os indicadores.** Um mês fechado costuma ser melhor que “últimos 30 dias”: a comparação com o período anterior fica alinhada ao calendário.
2. **Confira a taxa de sucesso contra a rosca de resultados.** Se *Em andamento* domina, o problema é de desfecho registrado, não de qualidade da conversa — corrija o encerramento antes de mexer no prompt.
3. **Abra Motivo de saída.** Muita transferência “fora do assistente” indica que o time assume antes do fim; muita transferência “pelo assistente” indica roteiro de escalonamento funcionando.
4. **Vá para Por fila.** Uma fila concentrando o volume explica sozinha o resultado geral; ajuste a leitura por fila antes de concluir qualquer coisa sobre o assistente.
5. **Abra Histórico de alterações e veja a última mudança.** O bloco de impacto mostra sucesso e custo por sucesso depois daquela alteração — é a evidência para manter ou reverter.
6. **Abra Versões** quando houver mais de duas mudanças no período: a comparação entre versões mostra tendência, o histórico mostra causa.
7. **Feche no relatório de custo.** Confira *Custo por sucesso*, depois *Modelos* e *Copiloto e grupos*. Se o custo subiu sem o volume subir, a resposta está em *Modelos* (modelo trocado, mais tokens de entrada, menos cache) ou em *Copiloto*.

## 9. Os mesmos dados pela API

As três abas leem endpoints próprios do backend, autenticados com o mesmo token do login (`POST /login` devolve `token`; use `Authorization: Bearer <token>`). Todos são de leitura e devolvem o objeto dentro de `data`.

| Endpoint | Parâmetros | Devolve |
|---|---|---|
| `/assistantchathistory/performance` | `fk_assistant`, `from`, `to` (AAAA-MM-DD) | Período atual e anterior, indicadores, série diária, mapa de calor e distribuição por fila. |
| `/assistantchathistory/costReport` | `fk_assistant`, `from`, `to` | Totais de consumo, custo por atendimento, por contexto, por categoria, por modelo, copiloto, grupos e atendimentos mais caros. |
| `/assistantchathistory/revisions` | `fk_assistant` | Lista de alterações salvas, com autor, origem e campos alterados. |
| `/assistantchathistory/revision` | `fk_assistant`, `id` | Detalhe da alteração, com o conteúdo anterior e o novo. |
| `/assistantchathistory/versions` | `fk_assistant` | Versões com desempenho e custo do período em que estiveram em vigor. |

Exemplo de leitura do painel de um assistente em um mês fechado:

```
TOKEN=$(curl -s -X POST https://sua-instancia.atenderbem.com/login \
  -H 'Content-Type: application/json' \
  -d '{"username":"usuario","password":"senha"}' | jq -r .token)

curl -s "https://sua-instancia.atenderbem.com/assistantchathistory/performance?fk_assistant=12&from=2026-08-01&to=2026-08-31" \
  -H "Authorization: Bearer $TOKEN"
```

Resposta recortada (chaves reais; valores de exemplo de um assistente em operação):

```
{
  "data": {
    "period": { "from": "2026-08-01", "to": "2026-08-31", "days": 31 },
    "previousPeriod": { "from": "2026-07-01", "to": "2026-07-31" },
    "current": {
      "total": 1067, "success": 0, "failure": 0, "neutral": 1, "inProgress": 1066,
      "successRate": 0, "failureRate": 0, "transferRate": 0.0937,
      "exitReasons": { "externalTransfer": 1, "assistantTransfer": 0,
                       "externalClose": 0, "assistantClose": 0 },
      "avgDurationSeconds": 1287, "avgTimeToResultSeconds": 0,
      "kbQueries": 0, "funcExecutions": 0,
      "msgsSent": 0, "msgsReceived": 0, "calls": 0, "voiceSeconds": 0,
      "avgAiScore": 0, "avgGrade": null, "aiScoreCount": 1, "gradeCount": 0
    },
    "inProgressNow": 0,
    "daily": [ { "day": "2026-08-12", "total": 41, "success": 0, "failure": 0,
                 "transfers": 0, "avgDurationSeconds": 0 } ],
    "heatmap": [ { "weekday": 3, "hour": 15, "total": 84, "success": 0 } ],
    "byQueue": [ { "queueId": 174, "total": 1046, "success": 0, "failure": 0, "transfers": 0 } ]
  }
}
```

> **Leia `inProgress` antes de acusar falha.** No exemplo, 1.066 de 1.067 atendimentos não têm desfecho registrado — o painel mostra 0% de sucesso e isso não quer dizer que o assistente não atendeu: quer dizer que ninguém fechou o resultado. O número que denuncia o problema é `inProgress`, não `successRate`.

## 10. Perguntas frequentes

### O painel mostra 0% de sucesso, mas o assistente responde

Quase sempre é desfecho não registrado. Olhe a fatia *Em andamento* na aba Desempenho e o campo `inProgress` na API: se ela concentra o volume, o assistente conversa e não conclui. Ajuste o roteiro para registrar o resultado (ou encerrar) antes de concluir que a qualidade caiu.

### A taxa de sucesso aparece com traço e não com 0%

Traço significa “não há base de cálculo” — nenhum atendimento com desfecho no período. 0% significa que houve atendimentos e nenhum terminou com sucesso. São leituras diferentes: a primeira pede mais dados, a segunda pede correção.

### O custo não aparece, mesmo com atendimentos

O relatório de custo só mede consumo feito com a chave própria da empresa. Se o assistente rodou com a cota ou a chave compartilhada, a janela mostra *Nenhum consumo neste período*. Verifique também se a medição começou depois do início do recorte — a etiqueta *sem medição ainda* e o aviso de data inicial de medição indicam isso.

### As médias por atendimento mostram “—”

Acontece quando houve consumo sem nenhum atendimento iniciado no período (testes no editor, copiloto ou respostas em grupo). A própria tela explica: *Nenhum atendimento com este assistente começou no período: todo o custo veio de …*. Dividir custo por zero atendimento não é um número válido — por isso o traço.

### O histórico está vazio, mas o assistente já foi editado

O registro começa a valer a partir do primeiro salvamento feito com o recurso em operação. Edições anteriores não são reconstruídas. O assistente criado e nunca editado também aparece vazio — não há alteração para listar.

### A versão nova não aparece na comparação

Duas causas: a aba mostra **até as 15 alterações mais recentes** — em assistentes com muitas edições, a versão antiga sai da lista; ou a versão ainda não teve atendimentos no período em que esteve em vigor, e nesse caso não há número para comparar.

### O histórico mostra “MCP” em vez do nome da pessoa

A origem *MCP* indica alteração feita por integração, não pelo painel. O autor aparece quando o sistema o identifica; caso contrário, a entrada traz *Usuário não identificado*. Para auditoria nominal, combine o histórico com o Log de Auditoria.

### Posso recuperar uma credencial pelo histórico

Não. Credenciais aparecem como *Credencial alterada (o valor não é exibido)*. O histórico registra o evento para auditoria, não guarda o segredo — a chave precisa ser cadastrada novamente na configuração do assistente.

## 11. Checklist de acompanhamento

- Definir um período fechado (mês anterior) e manter o mesmo recorte em todas as leituras.
- Conferir *Taxa de sucesso* junto de *Em andamento* antes de qualquer conclusão.
- Ler *Transferências* separando “pelo assistente” de “fora do assistente”.
- Olhar *Por fila* quando o número geral mudar sem explicação.
- Ler o bloco de impacto da última alteração antes de mexer no prompt de novo.
- Comparar *Custo por sucesso* entre versões, não entre assistentes diferentes.
- Registrar, no próprio histórico, o motivo de cada mudança — o próximo a ler o diff é você mesmo.

---

# Integrações e Automações Externas

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/integracoes.html*

**Resumo.** Referência operacional para conectar canais, ERPs, formulários, planilhas e bases analíticas sem perder segurança, rastreabilidade e consistência dos dados.

> **Valide na sua instância antes de implantar:** a documentação de *Generic Queue 2* descreve um recurso técnico que pode ser legado, experimental ou não estar habilitado em todas as versões. Confirme com o administrador ou suporte a disponibilidade, os campos exibidos, a URL de webhook gerada e o contrato vigente. Não presuma que exemplos deste capítulo representam o estado atual da sua instalação.

> **Exemplos seguros:** todos os domínios, identificadores, números e chaves abaixo são fictícios. Nunca copie uma URL real de webhook, token, chave JSON, telefone de cliente ou credencial para documentação, chamados, capturas de tela ou repositórios.

## 1. Arquitetura e escolha da integração

Uma integração liga a plataforma a outro sistema para que dados e ações circulem sem digitação repetida. O mecanismo correto depende de quem inicia a comunicação, da urgência e do volume.

| Mecanismo | Direção típica | Use quando | Ponto de atenção |
|---|---|---|---|
| Requisição HTTP | Automação → sistema externo | É preciso consultar ou alterar um ERP, CRM ou serviço durante o fluxo. | Timeout, autenticação, contrato do payload e tratamento de falhas. |
| Captura de Webhook | Sistema externo → plataforma | O sistema de origem deve notificar um evento em tempo real. | URL exclusiva, autenticação, repetição de eventos e validação de origem. |
| API nativa | Bidirecional | O integrador precisa criar, consultar ou atualizar registros de forma controlada. | Use a documentação disponível em Filas › Documentação da API da própria instância. |
| Generic Queue 2 | Canal externo ⇄ fila | Um sistema de mensagens externo precisa operar como canal de atendimento. | Recurso técnico/possivelmente legado; valide disponibilidade e contrato na instância. |
| Sincronização BigQuery | Plataforma → Google Cloud | O objetivo é análise histórica, BI e processamento de grande volume. | Custo de streaming/consulta, permissões da conta de serviço e política de retenção. |

### Padrão recomendado para CRM e ERP

1. **Defina uma chave de associação única:** grave, nos dois sistemas, um identificador estável, como o `ID da Oportunidade`. Não use nome ou telefone como única chave de vínculo.
2. **Envie mudanças em tempo real:** em eventos de ganho, perda, entrada, saída ou estagnação, uma automação pode chamar a API do ERP.
3. **Faça reconciliação periódica:** consulte o registro externo, compare os dados com Código JS e atualize apenas campos divergentes.
4. **Receba mudanças externas:** o ERP pode chamar a API nativa ou uma Captura de Webhook vinculada a um fluxo.
5. **Registre correlação:** salve IDs dos dois lados, horário, operação e resultado para permitir auditoria e reprocessamento.

> **Anexos em oportunidades:** a sequência indicada no material técnico é enviar o arquivo por `uploadFile`, consultar a oportunidade com `getOpportunity`, acrescentar o novo ID à lista existente e atualizar a lista completa com `updateOpportunity`. Confirme nomes, autenticação e schemas na documentação da API da sua instância antes de usar.

## 2. Generic Queue 2

A Generic Queue 2 é descrita no material técnico como uma interface REST para transformar um sistema de mensagens externo em uma fila bidirecional. O contrato contempla texto, mídia, localização, interações, citações, leitura e estados de entrega.

### 2.1. Parâmetros documentados

| Campo | Obrigatório | Finalidade |
|---|---|---|
| `serverurl` | Sim | URL base do servidor do integrador, para onde a fila envia mensagens e eventos. |
| `apikey` | Sim | Chave usada no esquema documentado de autenticação nas duas direções. |
| `source` | Sim | Identificador único do canal externo, como número ou ID de conta. |

Depois da criação, o material informa que a plataforma fornece uma URL única de webhook. O integrador envia para essa URL os eventos de mensagem recebida e de alteração de status. A URL exata deve ser copiada da própria instância e tratada como informação sensível.

### 2.2. Fluxo bidirecional

| Origem | Destino | Operação documentada | Uso |
|---|---|---|---|
| Plataforma | Servidor do integrador | `POST /messages` | Solicita o envio de uma mensagem ao destinatário externo. |
| Plataforma | Servidor do integrador | `POST /messages/read` | Informa que uma mensagem foi marcada como lida. |
| Servidor do integrador | Webhook da fila | `message.received` | Entrega à plataforma uma mensagem recebida no canal externo. |
| Servidor do integrador | Webhook da fila | `message.status` | Atualiza o estado de uma mensagem para `sent`, `delivered`, `read` ou `failed`. |

### 2.3. Autenticação e respostas

O contrato fornecido usa o header `Authorization` em todas as requisições. Armazene a chave em cofre ou variável de ambiente, nunca no código-fonte.

```
Authorization: Bearer <CHAVE_ARMAZENADA_EM_SEGREDO>
Content-Type: application/json
```

Em caso de sucesso no envio, o servidor pode conservar o `messageId` recebido ou retornar o ID gerado pelo canal externo:

```
{
  "success": true,
  "messageId": "canal_msg_01JEXEMPLO"
}
```

Para falhas permanentes de negócio, o material descreve uma resposta estruturada. O código abaixo é ilustrativo e não contém dados reais:

```
{
  "success": false,
  "error": {
    "code": "INVALID_RECIPIENT",
    "message": "Destinatário inválido para este canal"
  }
}
```

### 2.4. Payloads mínimos seguros

Mensagem de saída recebida pelo servidor do integrador em `POST /messages`:

```
{
  "event": "message.send",
  "messageId": "msg_01JEXEMPLO",
  "from": "canal_exemplo_001",
  "to": "contato_exemplo_042",
  "timestamp": 1735603200,
  "type": "text",
  "content": {
    "text": "Olá, como posso ajudar?"
  }
}
```

Mensagem de entrada enviada pelo integrador para a URL de webhook fornecida pela instância:

```
{
  "event": "message.received",
  "messageId": "externo_01JEXEMPLO",
  "from": "contato_exemplo_042",
  "to": "canal_exemplo_001",
  "timestamp": 1735603200,
  "type": "text",
  "content": {
    "text": "Preciso consultar meu pedido."
  }
}
```

Atualização de falha:

```
{
  "event": "message.status",
  "messageId": "canal_msg_01JEXEMPLO",
  "from": "contato_exemplo_042",
  "status": "failed",
  "timestamp": 1735603260,
  "error": {
    "code": "RECIPIENT_UNAVAILABLE",
    "message": "Destinatário indisponível"
  }
}
```

### 2.5. Tipos documentados

| Tipo | Campos relevantes de `content` | Observação |
|---|---|---|
| `text` | `text`, `preview`, `quotedMessageId` | A prévia pode incluir URL, título, descrição e miniatura. |
| `image`, `video`, `audio`, `document` | `url`, `mimeType`, `size`, `sha256`, além de campos específicos | `mimeType` e `size` são documentados como obrigatórios; `sha256` é recomendado. |
| `location` | `latitude`, `longitude`, opcionalmente `name` e `address` | Trate coordenadas como dado pessoal quando puderem identificar alguém. |
| `interactive` (saída) | `interactiveType`, `buttons`, `button` ou `items` | O contrato cita `button`, `cta_url` e `list`. |
| `button` / `list` (entrada) | `buttonId` ou `listItemId`, mais `text` | Use os IDs, e não apenas o texto, para decidir o próximo passo. |

> **Mídia:** embora o material original mencione token na query string, prefira URLs assinadas, de curta duração e com escopo somente de leitura. Parâmetros de URL podem aparecer em logs, histórico e ferramentas de monitoramento. Não exponha credenciais permanentes nem permita que a URL acesse outros arquivos.

## 3. Requisições HTTP, webhooks e automações

Os fluxos de automação podem combinar **Requisição HTTP** para enviar ou buscar dados, **Código JS** para transformar variáveis e **Captura de Webhook** para receber eventos externos. Automações podem ser acionadas por eventos de oportunidade — ganho, perda, atraso, entrada, saída e estagnação — ou executadas periodicamente.

### 3.1. Publicar um endpoint receptor

1. **Defina o contrato:** método, caminho, headers, schema, códigos HTTP e limite de tamanho.
2. **Proteja o endpoint:** aceite somente HTTPS, valide autenticação antes do corpo e aplique limite de requisições.
3. **Valide a entrada:** rejeite campos ausentes, tipos inválidos, eventos desconhecidos e identificadores fora do escopo.
4. **Garanta idempotência:** registre `messageId` ou outro ID do evento; repetição deve devolver sucesso sem repetir o efeito.
5. **Responda rápido:** confirme o recebimento e processe tarefas longas em fila interna, quando a arquitetura permitir.
6. **Registre com segurança:** use ID de correlação, código HTTP, duração e resultado; mascare tokens, telefones, conteúdo e dados pessoais.

### 3.2. Enviar dados por uma automação

Monte o payload apenas com os campos necessários e utilize um domínio fictício durante a especificação:

```
POST https://api.exemplo.invalid/v1/oportunidades/sincronizar
Authorization: Bearer <SEGREDO_FORA_DO_FLUXO_E_DOS_LOGS>
Content-Type: application/json
Idempotency-Key: oportunidade-9001-versao-7

{
  "opportunityId": 9001,
  "externalId": "erp-negocio-2042",
  "status": "ganha",
  "updatedAt": "2026-09-14T15:00:00Z"
}
```

> O domínio especial `.invalid` é usado aqui para impedir chamadas acidentais. Substitua-o somente em ambiente controlado, depois da homologação do contrato e da autorização do proprietário do sistema externo.

### 3.3. Semântica de erro e repetição

No contrato documentado da Generic Queue 2, falhas de rede, timeout de 30 segundos e respostas `5xx` acionam repetição com backoff exponencial, chegando a até 15 tentativas ao longo de aproximadamente três horas. Respostas `4xx` não são repetidas; inclusive `429` é listado como falha sem retry nesse contrato específico.

| Situação | Resposta recomendada no contrato GQ2 | Ação operacional |
|---|---|---|
| Payload inválido ou campo ausente | `400` | Corrigir o emissor; repetição automática não resolve. |
| Chave ausente ou inválida | `401` | Conferir segredo e prefixo `Bearer`; rotacionar se houver suspeita. |
| Ação fora do escopo | `403` | Revisar permissões sem ampliar acesso desnecessariamente. |
| Limite excedido | `429` | Reduzir a taxa no emissor; não contar com retry automático da GQ2. |
| Falha transitória do receptor | `503` | Permitir a repetição automática e monitorar recuperação. |
| Erro permanente de negócio | `200` com `success: false`, conforme material GQ2 | Registrar código de aplicação e não processar novamente. |

> **Não generalize:** a semântica acima é do contrato fornecido para Generic Queue 2. Outras APIs podem exigir códigos e políticas diferentes. Leia sempre a documentação da integração alvo.

## 4. Google Forms para Captura de Webhook

O fluxo documentado envia as respostas de um Google Form para uma Captura de Webhook da instância por meio do Google Apps Script.

1. **Na plataforma:** crie uma Captura de Webhook em **Configurações › Automação › Captura de Webhook**; copie a URL e a chave para um cofre temporário.
2. **No Google Forms:** abra o formulário com a conta proprietária e acesse **Apps Script**.
3. **No script:** configure a URL e a autenticação usando propriedades protegidas do projeto, sem gravar segredos diretamente no código.
4. **Nos acionadores:** adicione um acionador para a função `onSubmit` com o tipo de evento **Ao enviar formulário** e conceda apenas as permissões necessárias.
5. **Homologue:** envie uma resposta fictícia, confirme o recebimento na captura e valide os nomes e tipos das perguntas.

### Exemplo adaptado sem segredo embutido

```
function onSubmit(e) {
  const props = PropertiesService.getScriptProperties();
  const postUrl = props.getProperty('WEBHOOK_URL');
  const apiKey = props.getProperty('WEBHOOK_API_KEY');
  const forms = {};

  e.response.getItemResponses().forEach(function (itemResponse) {
    const question = itemResponse.getItem().getTitle();
    forms[question] = itemResponse.getResponse();
  });

  UrlFetchApp.fetch(postUrl, {
    method: 'post',
    contentType: 'application/json',
    headers: { Authorization: 'Bearer ' + apiKey },
    payload: JSON.stringify(forms),
    muteHttpExceptions: true
  });
}
```

> **Por que usar o evento `e`?** o material-base consulta todas as respostas e escolhe a última. Em submissões próximas, isso pode associar o evento à resposta errada. Usar `e.response` vincula o processamento à resposta que acionou a função. Valide essa abordagem no Apps Script do formulário antes de publicar.

> Os títulos das perguntas viram chaves JSON. Renomear uma pergunta altera o contrato. Para integrações duráveis, mapeie cada título para um nome técnico estável e não envie respostas sensíveis sem base legal, finalidade e retenção definidas.

## 5. Consulta ao Google Sheets

O material de apoio apresenta a API Google Sheets v4 para consultar um intervalo de células. O formato documentado é:

```
GET https://sheets.googleapis.com/v4/spreadsheets/<ID_DA_PLANILHA>/values/<ABA>!<INICIO>:<FIM>?key=<CHAVE>
```

Exemplo fictício, deliberadamente não funcional:

```
GET https://sheets.googleapis.com/v4/spreadsheets/ID_PLANILHA_EXEMPLO/values/Clientes!A2:F200?key=CHAVE_RESTRITA
```

### 5.1. Configuração orientada pelo material

1. No Google Cloud, selecione o projeto responsável pela integração.
2. Em **APIs e serviços**, habilite a Google Sheets API.
3. Crie a credencial adequada e aplique restrições de API, origem e uso sempre que disponíveis.
4. Obtenha o ID da planilha, o nome exato da aba e o intervalo necessário.
5. Configure a Requisição HTTP no fluxo e trate a matriz `values` retornada.

### 5.2. Compartilhamento e segurança

> O tutorial de apoio sugere liberar a planilha para “qualquer pessoa com o link” em modo leitura. Isso torna o conteúdo acessível a quem obtiver o link e não deve ser o padrão para dados de clientes, atendimentos ou operação. Em produção, prefira identidade autenticada, conta de serviço ou OAuth com menor privilégio e compartilhe a planilha somente com essa identidade. Se a integração disponível na instância aceitar apenas chave de API e conteúdo público, use uma planilha exclusiva, sanitizada e sem dados pessoais; valide o risco com segurança e privacidade.

- Limite o intervalo: consultar `A2:F200` é mais previsível que linhas ou colunas inteiras.
- Não coloque chaves em mensagens, prints, parâmetros registrados em logs ou código público.
- Restrinja a chave à Sheets API e às origens permitidas quando o Google Cloud oferecer essa opção.
- Defina cabeçalhos estáveis e trate linha vazia, coluna ausente e alteração de ordem.
- Use cache e periodicidade razoável para evitar cota excedida e latência no atendimento.

## 6. Google Cloud e BigQuery

O BigQuery recebe dados da plataforma para análise em SQL, BI e processamento em escala. O material informa que a sincronização cria um *dataset* com tabelas do sistema e ocorre diariamente de madrugada.

### 6.1. Preparação do projeto

1. **Crie ou selecione o projeto:** copie o ID do projeto; ele será usado no campo `ProjectID do BigQuery`.
2. **Prepare uma conta de serviço:** conceda somente as permissões necessárias para criar/escrever no dataset previsto. O material cita *Proprietário de Dados BigQuery*, mas esse papel é amplo; valide um conjunto de menor privilégio com a equipe Google Cloud.
3. **Crie uma chave JSON apenas se exigida:** baixe-a em estação segura, limite o acesso e defina rotação. Prefira credenciais de curta duração quando a arquitetura da instância oferecer essa alternativa.
4. **Habilite faturamento e orçamento:** o material alerta que inserções de streaming geram custo e não são compatíveis com uma operação estritamente gratuita. Configure alertas de orçamento antes da sincronização.
5. **Na plataforma:** acesse **Configurações › Geral**, preencha `ProjectID do BigQuery` e `Auth Key`, e salve.
6. **Valide a primeira carga:** confira dataset, tabelas, datas, quantidade aproximada de registros e política de localização/retenção.

> **`Auth Key` é segredo:** o JSON pode conter uma chave privada. Cole-o somente no campo oficial da instância; nunca o anexe a chamado, e-mail, documento ou repositório. Se houver exposição, revogue a chave no Google Cloud, crie outra e atualize a integração.

### 6.2. Registros atualizados e histórico

| Opção “Excluir registros atualizados” | Comportamento descrito | Indicação |
|---|---|---|
| Marcada | Ao sincronizar a versão nova de um atendimento, o registro antigo é removido e permanece o estado mais recente. | Visão operacional atual, menor duplicidade aparente. |
| Desmarcada | As versões são acumuladas; um atendimento aberto hoje e fechado amanhã pode aparecer em dois registros. | Análise histórica, desde que as consultas saibam escolher a versão correta. |

Ao trocar o projeto de uma instância já sincronizada, o material orienta substituir os dados, acionar **Limpar sincronização** e reiniciar a instância. Essa é uma operação administrativa com impacto; agende janela, registre o projeto anterior e confirme com suporte o procedimento vigente antes de executar.

### 6.3. Usos e controles

- Conectar Looker Studio, Tableau, Power BI ou Google Sheets para visualização, respeitando os controles de acesso.
- Executar SQL e rotinas de ETL; evitar `SELECT *` em tabelas grandes para reduzir custo.
- Particionar e filtrar por data quando a estrutura das tabelas permitir.
- Monitorar custo de armazenamento, streaming e bytes processados por consulta.
- Separar ambientes e projetos de homologação e produção.
- Documentar quais tabelas contêm dados pessoais e quem pode consultá-las.

## 7. Variáveis em templates

Para templates da Meta usados pela fila WhatsApp Cloud API, o material específico informa suporte, no sistema, a variáveis posicionais numéricas — `{{1}}`, `{{2}}` e assim por diante — e alerta que variáveis do tipo nome não são suportadas nesse fluxo documentado.

1. **Na Meta:** crie o template usando placeholders numéricos sequenciais e informe valores de exemplo durante a submissão.
2. **No sistema:** no campo **Corpo** do template, use o mesmo nome posicional definido na Meta, como `{{1}}`.
3. **No valor do parâmetro:** associe a variável interna que fornecerá o conteúdo em tempo de envio.
4. **Teste:** confira ordem, conteúdo ausente, tamanho e formatação com dados fictícios antes do disparo real.

### Exemplo conceitual

| Camada | Configuração fictícia |
|---|---|
| Corpo aprovado na Meta | `Olá! O pedido {{1}} está com o status {{2}}. Consulte os detalhes no portal.` |
| Nome do parâmetro 1 no sistema | `{{1}}` |
| Valor do parâmetro 1 | Variável interna que contém o identificador do pedido. |
| Nome do parâmetro 2 no sistema | `{{2}}` |
| Valor do parâmetro 2 | Variável interna que contém o status do pedido. |

> **Não misture contratos:** a Meta pode oferecer outros formatos na interface, mas o material do sistema registra suporte apenas a placeholders numéricos para esse fluxo. Valide isso na fila e na versão atuais. Nunca use variável para inserir senha, token, cartão completo, documento ou outro dado sensível em mensagem.

## 8. Segurança, privacidade e governança

| Controle | Aplicação prática |
|---|---|
| HTTPS | Exija TLS válido em endpoints, webhooks e mídias; não use HTTP ou localhost fora de laboratório isolado. |
| Menor privilégio | Uma chave por fila/integração, conta de serviço dedicada e permissões somente nos recursos necessários. |
| Gestão de segredos | Cofre ou variável de ambiente; rotação periódica e imediata após suspeita de exposição. |
| Validação | Confira autenticação, evento, schema, tamanho, `source` / `to`, tipo de mídia e domínio de URL. |
| Idempotência | Armazene o ID do evento com expiração adequada e impeça efeitos duplicados. |
| Proteção contra SSRF | Se o sistema baixa URLs de mídia ou consulta URLs recebidas, use allowlist de hosts, bloqueie redes privadas/loopback e limite redirecionamentos. |
| Logs mínimos | Registre metadados operacionais, não corpos completos; mascare `Authorization`, query strings e dados pessoais. |
| LGPD e retenção | Defina finalidade, base legal, acesso, prazo de retenção, descarte e resposta a solicitações do titular. |
| Separação de ambientes | Filas, endpoints, projetos, chaves e dados distintos para homologação e produção. |
| Plano de revogação | Mantenha procedimento para desativar captura, revogar chave, interromper automação e reprocessar eventos. |

### Checklist antes de liberar produção

1. Responsável técnico e proprietário dos dados identificados.
2. Contrato de campos, tipos, códigos HTTP e versionamento aprovado.
3. Segredos exclusivos, armazenados corretamente e testados sem aparecer em logs.
4. Teste de evento duplicado, ordem invertida, timeout, `4xx`, `5xx` e mídia indisponível.
5. Alertas para aumento de falhas, latência, fila acumulada, cota e custo.
6. Plano de rollback e janela de mudança definidos.
7. Dados fictícios usados na homologação; qualquer dado real autorizado e minimizado.

## 9. Diagnóstico e solução de problemas

| Sintoma | Verificações | Correção provável |
|---|---|---|
| `401 Unauthorized` | Header presente, prefixo `Bearer`, chave da fila correta, espaços e rotação recente. | Atualizar o segredo nos dois lados; não imprimir seu valor durante o teste. |
| `403 Forbidden` | Identidade autenticada, mas sem permissão para a fila, planilha, dataset ou ação. | Conceder somente a permissão específica necessária. |
| `400` ou `422` | JSON válido; `event`, `messageId`, `from`, `to`, `timestamp`, `type` e `content`. | Comparar o payload ao schema vigente e corrigir tipos/campos. |
| Webhook recebido duas vezes | Mesmo `messageId`, retry após timeout ou resposta tardia. | Aplicar idempotência e devolver o mesmo resultado sem repetir o efeito. |
| Status fora de ordem | `read` antes de `delivered`, atrasos de rede, duplicatas. | Tornar atualização monotônica e ignorar regressões já processadas. |
| Mídia não abre | HTTPS, expiração, acesso público/assinado, `Content-Type`, `mimeType`, `size` e hash. | Renovar URL assinada, corrigir metadados e garantir validade suficiente. |
| Apps Script não envia | Acionador instalado, permissões, função correta, propriedades do script e histórico de execuções. | Reautorizar o acionador e corrigir URL/chave sem expô-las. |
| Sheets retorna vazio ou erro | ID, nome da aba, intervalo, API habilitada, identidade e compartilhamento. | Corrigir o intervalo e conceder acesso explícito à identidade da integração. |
| BigQuery não atualiza | Projeto, conta de serviço, faturamento, dataset, última sincronização e logs. | Corrigir acesso/cobrança; ao trocar projeto, validar com suporte a limpeza e reinício. |
| Variável aparece como `{{1}}` | Template aprovado, placeholder numérico, associação e valor disponível. | Alinhar posição na Meta e no sistema; tratar valor vazio antes do envio. |

### Sequência de diagnóstico

1. **Correlacione:** localize um único evento pelo `messageId`, ID da oportunidade ou ID de execução.
2. **Confirme a direção:** determine se a falha está na saída da plataforma, no receptor externo ou no retorno por webhook.
3. **Cheque transporte:** DNS, certificado TLS, método, caminho, timeout e código HTTP.
4. **Cheque autenticação:** identidade, escopo e validade sem revelar o segredo.
5. **Cheque contrato:** evento, campos, tipos, encoding, tamanho e versão.
6. **Cheque efeito:** confirme no sistema de destino se a operação ocorreu antes de reprocessar.
7. **Documente:** registre causa, impacto, IDs de correlação, correção e prevenção; remova qualquer dado sensível.

## 10. Boas práticas de implementação

- **Comece pequeno:** na Generic Queue 2, homologue texto e status antes de mídia, botões, listas e citações.
- **Versione o contrato:** mudanças de campo não devem quebrar consumidores existentes.
- **Use IDs globais e imutáveis:** nunca reutilize `messageId`; mantenha o mapeamento com o ID externo.
- **Projete para repetição:** webhooks e automações distribuídas podem ser entregues mais de uma vez.
- **Não confunda aceite com conclusão:** resposta HTTP de sucesso confirma o recebimento; use estados e reconciliação para confirmar o efeito final.
- **Respeite a ordem de status:** `sent → delivered → read`; `failed` deve conter código e mensagem úteis, sem dados sensíveis.
- **Defina timeouts:** o material GQ2 cita 30 segundos para requisições e 60 segundos para downloads de mídia; valide os limites reais da versão em uso.
- **Evite dependência de texto visível:** use IDs técnicos de botão, lista, oportunidade, usuário e arquivo.
- **Reconcilie:** uma rotina periódica detecta eventos perdidos e divergências entre CRM, ERP e base analítica.
- **Monitore custo e capacidade:** cotas do Google, volume de BigQuery, armazenamento de mídia e acúmulo de retries.
- **Mantenha runbook:** inclua contatos, dashboards, como pausar, como rotacionar segredo e como reprocessar com segurança.

> **Critério de aceite:** considere a integração pronta somente quando um caso completo tiver sido comprovado nos dois sentidos, com autenticação, idempotência, falha controlada, auditoria e leitura do estado final no sistema de destino.

---

# Automações e URA — Catálogo de Elementos

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-elementos.html*

**Resumo.** Os 153 elementos do editor de Fluxo de Automação e URA, com campos, ramos, variáveis e exemplos verificados.

> **O que este capítulo cobre.** Os **153 elementos** do catálogo de Fluxo de Automação e URA, com o que fazem, em que tipo de fluxo funcionam, os campos de configuração, as saídas e ramos, e exemplos de uso encadeado. Cobre também as **variáveis e expressões** que se escrevem entre `{{ }}` e a **linguagem de fluxo** usada para montar tudo isso. O `startCall`, que origina uma chamada de saída, integra o catálogo dos três tipos de fluxo. Um elemento ainda existe só no editor e não consta do catálogo da API — o `sentDTMF` — e aparece no grupo da telefonia com a ressalva técnica dele.

*Figura: A tela **Fluxo de Automação e URA**: contadores por tipo no topo, os botões de importação e a lista de fluxos, com as colunas de capacidade e as funções por linha (entre elas a agenda e o histórico de versões).*

## 1. Como ler as fichas de elemento

Cada elemento tem uma ficha com o seguinte conteúdo:

| Parte da ficha | O que traz |
|---|---|
| O que faz | A função do elemento e as observações de comportamento que a própria plataforma registra. |
| Disponível em | Em quais filas o elemento pode ser usado (alguns só existem na voz, outros só na automação). |
| Como se escreve | A forma dele na linguagem de fluxo, com o rótulo e os campos. |
| Saídas e ramos | Para onde o fluxo vai depois dele: seta, ramo `case`, `else` ou a porta `body` do laço. |
| Campos | Cada campo com o tipo e se é obrigatório. |
| Exemplo de uso | Um fluxo completo e verificado que usa o elemento. |

## 2. Os três tipos de fluxo

Ao criar um fluxo escolhe-se o tipo. O tipo define quais elementos ficam disponíveis:

| Tipo | Para que serve | Exemplo de elemento exclusivo |
|---|---|---|
| URA | Fluxo de atendimento por mensagem — conversa com o cliente no chat, com perguntas, opções e espera de resposta. | `question`, `options` |
| Automação | Fluxo de bastidor: roda por gatilho (mensagem recebida, abertura de atendimento, encerramento, tempo, mudança no CRM) sem prender a conversa. | `addOpportunity`, `addPersistent` |
| URA telefônica | Fluxo de voz: toca áudio, lê o teclado do telefone e desvia a chamada. | `callPlayAudio`, `sentDTMF` |

> **Atenção:** o tipo escolhido na criação é imutável. Para mudar o canal, crie outro fluxo.

## 3. A linguagem do fluxo

Todo fluxo pode ser lido e escrito como texto. É esse mesmo texto que a importação e a exportação usam, e é ele que aparece nos exemplos deste capítulo.

1. **Um elemento por linha:** `rotulo: tipoDoElemento campo=valor outroCampo=valor`.
2. **A linha seguinte continua o fluxo.** Nada de escrever "próximo elemento": a queda é implícita.
3. **Desvios e fim:** `-> outroRotulo` desvia; `-> end` encerra a cadeia.
4. **Valores entre aspas duplas.** Texto longo aceita `"""... """`.
5. **Ramos abrem na mesma linha do elemento:** `checa: varCondition value="{{total}}" { case alto conditionOperator=">" conditionValue="100" {... } else {... } }`.
6. **Laço:** `laco: loop mode="forEach" list="{{lista}}" { body {... -> laco } }` — o último elemento do corpo volta para o laço.
7. **Elemento já existente:** o que não for escrito permanece como está; para apagar um campo, escreva `!campo`.

> **Por que isso importa:** com o texto em mãos, dá para versionar, comparar e restaurar fluxos — e para reaproveitar um exemplo deste capítulo importando-o direto no seu ambiente.

## 4. Índice dos 154 elementos

| Elemento | O que faz | Grupo |
|---|---|---|
| message | Envia uma mensagem para o cliente. Não aguarda resposta e segue para o próximo elemento imediatamente. | Mensagens e conteúdo |
| question | Enviar uma mensagem com uma pergunta para o cliente. Interrompe o fluxo de execução da URA até que o cliente envie uma nova mensagem. | Mensagens e conteúdo |
| options | Envia uma mensagem com múltiplas opções para o cliente e segue o fluxo de execução de acordo com a opção escolhida pelo cliente. | Mensagens e conteúdo |
| info | Adiciona uma mensagem de informação ao atendimento. A mensagem de informação só poderá ser vista pelo atendente. | Mensagens e conteúdo |
| terminate | Encerra o atendimento associado, quando este existir. O elemento terminate não possui um próximo elemento, pois ele encerra o fluxo de execução — e... | Fluxo, lógica e gatilhos |
| transfer | Transfere o atendimento associado, quando este existir. O elemento transfer não possui um próximo elemento, pois ele encerra o fluxo de execução —... | Fluxo, lógica e gatilhos |
| marker | Adiciona uma etiqueta de atendimento ao atendimento. As etiquetas são utilizadas para classificar e priorizar os atendimentos, além de fornecer ide... | Fluxo, lógica e gatilhos |
| timetable | Controla o fluxo de acordo com a data / horário. Permite que o fluxo de execução siga por caminhos diferentes dependendo do dia e horário. | Fluxo, lógica e gatilhos |
| url | Envia uma mensagem com um botão de ação para o cliente. O botão pode ser uma URL ou um dado para ser copiado. Em fila Telegram vale para o tipo atu... | Mensagens e conteúdo |
| varCondition | Controla o fluxo de acordo com o valor de uma variável ou com expressões lógicas. Cada item de options é um ramo; os ramos são testados NA ORDEM e... | Fluxo, lógica e gatilhos |
| request | Envia uma requisição HTTP para um servidor externo. O resultado da requisição é salvo em variáveis e pode ser utilizado em outras partes do fluxo d... | Integrações, webhooks e extensões |
| protocol | Associa um protocolo ao atendimento. O protocolo pode ser gerado automaticamente ou pré-definido. | Fluxo, lógica e gatilhos |
| searchContact | Busca um contato na base de dados do sistema. O contato pode ser buscado por CPF/CNPJ, telefone ou email. | Contatos e dados persistentes |
| addContact | Adiciona um novo contato na base de dados do sistema. | Contatos e dados persistentes |
| userAvailable | Verifica o estado de um agente de atendimento com base em seu ID, salvando o resultado em uma variável. | Atendimento, fila e bloqueios |
| sleep | Pausa a execução do fluxo por um determinado período de tempo. | Fluxo, lógica e gatilhos |
| setTriggers | Aplica um conjunto de gatilhos ao atendimento corrente. Se não houver atendimento associado, esse elemento será ignorado. | Fluxo, lógica e gatilhos |
| newVar | Cria uma variável com o valor informado, ou altera o valor de uma variável criada pelo fluxo. Com o prefixo "global." no nome, grava uma variável g... | Fluxo, lógica e gatilhos |
| jscode | Executa um código JavaScript no servidor. O código pode ser utilizado para realizar operações complexas que não são possíveis com os elementos padrão. | Fluxo, lógica e gatilhos |
| sendAlert | Envia um alerta para um conjunto de usuários do sistema. | Atendimento, fila e bloqueios |
| cancelMessage | Interrompe o envio de uma mensagem que será enviada. | Mensagens e conteúdo |
| removeTrigger | Remove o gatilho que provocou a execução da automação. | Fluxo, lógica e gatilhos |
| lock | Aplica um bloqueio ao atendimento associado, vinculando a um agente específico, de forma que o atendimento não possa ser | Atendimento, fila e bloqueios |
| waitMessage | Interrompe o fluxo de execução da automação até que o cliente envie uma nova mensagem. | Fluxo, lógica e gatilhos |
| execAutomation | Executa uma automação específica como parte do fluxo. O fluxo de execução será transferido para a automação selecionada. | Fluxo, lógica e gatilhos |
| editContact | Edita um contato existente na base de dados do sistema. | Contatos e dados persistentes |
| openChat | Abre um novo atendimento com base no número de telefone informado. Em fila Telegram, o número é resolvido para a conta correspondente no Telegram a... | Atendimento, fila e bloqueios |
| searchChat | Busca um atendimento atualmente em aberto, em andamento, com base no dado informado e associa-o ao fluxo corrente. | Atendimento, fila e bloqueios |
| openChatCloud | Abre um novo atendimento com base no número de telefone informado. | Atendimento, fila e bloqueios |
| sendMail | Envia um e-mail para o cliente com base em um modelo pré-cadastrado. | Mensagens e conteúdo |
| sendNotification | Envia uma notificação para um ou mais usuários do sistema (agentes, supervisores ou administradores). | Atendimento, fila e bloqueios |
| createTask | Criar uma nova tarefa no sistema. | Tarefas, instâncias e administração |
| addOpportunity | Adiciona uma nova oportunidade no sistema. | CRM, oportunidade e carrinho |
| winOpportunity | Encerra uma oportunidade existente marcando-a como ganha. Se o estágio onde a oportunidade está associada não for um estágio que permite o ganho, e... | CRM, oportunidade e carrinho |
| loseOpportunity | Encerra uma oportunidade existente marcando-a como perdida. Em fila de WebChat V2 com CARRINHO SINCRONIZADO, não aponte este elemento para a oportu... | CRM, oportunidade e carrinho |
| editOpportunity | Edita uma oportunidade existente no sistema. | CRM, oportunidade e carrinho |
| cloneOpportunity | Clona uma oportunidade existente, criando uma nova oportunidade com os mesmos dados da oportunidade original. | CRM, oportunidade e carrinho |
| moveOpportunity | Move uma oportunidade existente para um novo estágio do funil de vendas. Em fila de WebChat V2 com CARRINHO SINCRONIZADO, NÃO use este elemento par... | CRM, oportunidade e carrinho |
| searchOpportunity | Busca uma oportunidade na base de dados do sistema e disponibiliza seus dados em uma variável. | CRM, oportunidade e carrinho |
| transferOpportunity | Transfere uma oportunidade para um novo responsável. | CRM, oportunidade e carrinho |
| insertFileOpportunity | Associa um arquivo a uma oportunidade do sistema. | CRM, oportunidade e carrinho |
| showForm | Exibe um formulário pré cadastrado para que o agente possa preencher. | Pesquisas, formulários e WebChat |
| clearOpportunityTasks | Limpa todas as tarefas associadas a uma oportunidade. As tarefas são excluídas. | CRM, oportunidade e carrinho |
| freezeOpportunity | Congela uma oportunidade, ocultando ela da visualização do agente. | CRM, oportunidade e carrinho |
| unfreezeOpportunity | Descongela uma oportunidade congelada. | CRM, oportunidade e carrinho |
| shareContact | Compartilha um contato com o cliente, enviando seus dados na forma de uma mensagem. | Mensagens e conteúdo |
| removeAllTriggers | Remove todos os gatilhos associados ao atendimento corrente. Se não houver atendimento corrente, esse elemento é ignorado. | Fluxo, lógica e gatilhos |
| reopenOpportunity | Reabre uma oportunidade que foi fechada anteriormente. | CRM, oportunidade e carrinho |
| addPersistent | Adiciona um valor persistente ao banco de dados. Valores persistentes são armazenados no banco de dados e podem ser acessados em qualquer, inclusiv... | Contatos e dados persistentes |
| searchPersistent | Busca um valor persistente no banco de dados e disponibiliza seu valor em uma variável. | Contatos e dados persistentes |
| removePersistent | Remove um valor persistente do banco de dados. | Contatos e dados persistentes |
| replyComment | Responde a um comentário recebido em uma publicação do instagram. | Mensagens e conteúdo |
| searchInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. | Tarefas, instâncias e administração |
| createInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. | Tarefas, instâncias e administração |
| editInstanceContactDetails | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. | Tarefas, instâncias e administração |
| markInstanceForExclusion | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. | Tarefas, instâncias e administração |
| reactivateInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. | Tarefas, instâncias e administração |
| blockInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. | Tarefas, instâncias e administração |
| unblockInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. | Tarefas, instâncias e administração |
| restartInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. | Tarefas, instâncias e administração |
| restartInstanceContainer | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. | Tarefas, instâncias e administração |
| updateInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. | Tarefas, instâncias e administração |
| sendTemplate | Envia um template de mensagem pré aprovada para o cliente. | Mensagens e conteúdo |
| markTaskAsDone | Marca uma tarefa como concluída. | Tarefas, instâncias e administração |
| addToWaitingList | Envia o atendimento associado ao fluxo para a fila de espera. | Atendimento, fila e bloqueios |
| removeFromWaitingList | Remove o atendimento associado ao fluxo da fila de espera. | Atendimento, fila e bloqueios |
| addInformationCard | Adiciona um cartão de informações ao atendimento associado ao fluxo. | Pesquisas, formulários e WebChat |
| removeInformationCard | Remove um cartão de informações do atendimento associado ao fluxo. | Pesquisas, formulários e WebChat |
| showSnackNotification | Exibe uma notificação de snack para o agente responsável pelo atendimento associado ao fluxo. | Atendimento, fila e bloqueios |
| addInformationCardToMessage | Adiciona um cartão de informações a uma mensagem. | Pesquisas, formulários e WebChat |
| removeInformationCardFromMessage | Remove um cartão de informações associado a uma mensagem. | Pesquisas, formulários e WebChat |
| sendFlow | Envia uma mensagem com um Whatsapp Flow pré-aprovado para o cliente. | Mensagens e conteúdo |
| clearFlowDataFromMessage | Limpa os dados da resposta de um Whatsapp Flow da mensagem mais recente recebida, excluindo inclusive do banco de dados. | Mensagens e conteúdo |
| aiAssistant | Entrega o controle do atendimento para o assistente de IA. | IA e assistentes |
| aiAddContextToAssistant | Esse elemento adiciona informação ao contexto do assistente de IA. | IA e assistentes |
| aiProcessFile | Processa um arquivo ou uma informação de texto utilizando uma Inteligência Artificial (LLM, como gpt4o ou similar). | IA e assistentes |
| aiStopAssistant | Interrompe a execução do assistente de IA, mesmo que esse não tenha concluído o atendimento nem solicitado o encerramento ou transferência. | IA e assistentes |
| aiStopMessage | Interrompe o envio de uma mensagem gerada pelo assistente de IA. | IA e assistentes |
| aiTts | Converte um texto em um arquivo de áudio utilizando um modelo de Inteligência Artificial (TTS) da OpenAI, do Google ou da OpenRouter. | IA e assistentes |
| generateDocumentFromTemplate | Gera um documento a partir de um modelo pré cadastrado no sistema. O modelo é um documento com variáveis posicionadas ao longo do conteúdo, que ser... | IA e assistentes |
| blockChatManualEnd | Impede que o atendimento associado ao fluxo seja encerrado manualmente por um agente humano. Se nenhum atendimento associado estiver disponível, es... | Atendimento, fila e bloqueios |
| unblockChatManualEnd | Remove o impedimento de encerramento manual por um agente humano do atendimento associado ao fluxo. Se nenhum atendimento associado estiver disponí... | Atendimento, fila e bloqueios |
| callPlayAudio | Toca um áudio na chamada, que pode ou não ser interrompido se o cliente digitar algo, conforme a configuração. | Telefonia (URA telefônica) |
| callWaitClientReply | Interrompe o fluxo de automação aguardando uma entrada do usuário pelo teclado numérico. | Telefonia (URA telefônica) |
| callTransfer | Transfere a chamada para o destino numérico especificado. | Telefonia (URA telefônica) |
| callTerminate | Encerra a chamada com um hangup. | Telefonia (URA telefônica) |
| requestLocation | Envia uma mensagem solicitando que o cliente compartilhe sua localização. | Mensagens e conteúdo |
| aiAssistantSingleRequest | Envia uma solicitação única direta a um assistente virtual por IA e aguarda a resposta. Diferente do aiAssistant, esse elemento não guarda contexto... | IA e assistentes |
| webhookReply | Define a resposta que será enviada quando o fluxo estiver sendo executado como resultado de uma captura de webhook. | Integrações, webhooks e extensões |
| aiDefineAssistantResult | Define o resultado de um atendimento por assistente virtual por IA (sucesso ou falha), para fins de estatística. Sem assistantId, aplica ao assiste... | IA e assistentes |
| sendProductMessage | Envia uma mensagem de catálogo de produtos para o cliente. Permite enviar um ou mais produtos do catálogo da empresa; com vários, pode-se apresenta... | Catálogo, pedidos e estoque |
| addOrEditProductToOpportunity | Adiciona ou modifica um produto a uma oportunidade no CRM do sistema. Permite definir quantidade, desconto e estratégia de conflito quando o produt... | CRM, oportunidade e carrinho |
| removeProductFromOpportunity | Remove um produto de uma oportunidade no CRM do sistema. O produto é completamente removido da lista de produtos da oportunidade. | CRM, oportunidade e carrinho |
| clearProductListOfOpportunity | Limpa completamente a lista de produtos associados a uma oportunidade no CRM do sistema. Todos os produtos serão removidos da oportunidade. | CRM, oportunidade e carrinho |
| sendOrder | Envia uma mensagem de pedido (order) para o cliente. Funciona em filas WhatsApp Cloud API (cartão de pedido nativo) e também em filas de WebChat V2... | Catálogo, pedidos e estoque |
| updateOrderStatus | Atualiza o status de um pedido (order) enviado para o cliente. Funciona em filas WhatsApp Cloud API (status de pedido nativo) e também em filas de... | Catálogo, pedidos e estoque |
| showFormSync | Exibe um formulário para o atendente preencher e aguarda o preenchimento antes de continuar o fluxo. Diferente do showForm, esse elemento interromp... | Pesquisas, formulários e WebChat |
| showConfirmationDialogSync | Exibe uma caixa de diálogo de confirmação para o atendente e aguarda a resposta antes de continuar o fluxo. O resultado (positivo ou negativo) é sa... | Pesquisas, formulários e WebChat |
| showInformationDialog | Exibe uma caixa de diálogo de informação para o atendente. Esse elemento não aguarda resposta, apenas exibe a informação. | Pesquisas, formulários e WebChat |
| cancelOpportunityMove | Cancela o movimento de etapa de uma oportunidade que estava em andamento. Esse elemento só tem efeito quando executado em uma automação disparada p... | CRM, oportunidade e carrinho |
| cancelOpportunityWin | Cancela o processo de ganho de uma oportunidade que estava em andamento. Esse elemento só tem efeito quando executado em uma automação disparada po... | CRM, oportunidade e carrinho |
| generateQrCode | Gera um código QR a partir de um texto e salva o ID do arquivo gerado em uma variável. | Integrações, webhooks e extensões |
| getProductDetails | Busca um produto no catálogo do sistema, pelo ID ou pelo código interno, e disponibiliza seus detalhes em variáveis. | Catálogo, pedidos e estoque |
| pmScreenshot | Envia um comando para o aplicativo desktop do usuário alvo capturar uma screenshot da tela. Elemento do módulo de monitoramento de produtividade (PM). | IA e assistentes |
| pmVideoCapture | Envia um comando para o aplicativo desktop do usuário alvo gravar um vídeo da tela, com a duração configurada. Elemento do módulo de monitoramento... | IA e assistentes |
| businesshoursCheck | Verifica se o momento atual está dentro do horário de funcionamento de uma configuração de horários cadastrada no sistema (considerando horário sem... | Fluxo, lógica e gatilhos |
| addTicket | Cria um novo ticket no sistema de tickets, com status Aberto. | Tickets (mesa de ajuda) |
| editTicket | Edita os campos de um ticket existente a partir do seu ID. Podem ser alterados o assunto, a prioridade e o sub-motivo, além de adicionar etiquetas... | Tickets (mesa de ajuda) |
| searchTicket | Busca tickets no sistema de tickets. A busca pode ser feita por ID ou número do ticket (busca direta), ou por telefone ou e-mail (busca os contatos... | Tickets (mesa de ajuda) |
| resolveTicket | Marca um ticket como resolvido a partir do seu ID. O ticket tem seu status alterado para Resolvido, a data de resolução registrada e o cumprimento... | Tickets (mesa de ajuda) |
| reopenTicket | Reabre um ticket resolvido a partir do seu ID. O ticket volta ao status Aberto e o prazo de SLA é recalculado com base no tempo que restava no mome... | Tickets (mesa de ajuda) |
| assignTicket | Atribui um ticket a um responsável a partir do seu ID. A atribuição pode ser direta para um agente específico (assignType 1) ou por distribuição au... | Tickets (mesa de ajuda) |
| escalateTicket | Escala um ticket para o próximo nível de atendimento a partir do seu ID. O ticket é movido para uma fila ativa do próximo nível de escalonamento co... | Tickets (mesa de ajuda) |
| contactClientTicket | Move um ticket para o status "Aguardando cliente" (3), a partir do ID do ticket. Opcionalmente registra um comentário público no ticket informando... | Tickets (mesa de ajuda) |
| addCommentTicket | Adiciona um comentário a um ticket, a partir do ID do ticket. O comentário pode ser externo (público, dispara o evento "commented", que pode aciona... | Tickets (mesa de ajuda) |
| linkContactTicket | Vincula um contato a um ticket existente, a partir do ID do ticket. O contato pode ser o contato associado ao atendimento atual ou um contato espec... | Tickets (mesa de ajuda) |
| unlinkContactTicket | Remove a vinculação entre um contato e um ticket, a partir do ID do ticket. O contato pode ser o contato associado ao atendimento atual ou um conta... | Tickets (mesa de ajuda) |
| changeStatusTicket | Altera o status de um ticket, a partir do ID do ticket. Aceita apenas os status 1 (Aberto), 2 (Em andamento), 4 (Resolvido) e 6 (Aguardando recurso... | Tickets (mesa de ajuda) |
| addTagTicket | Adiciona uma tag previamente cadastrada no sistema a um ticket existente, a partir do ID do ticket e do ID da tag. | Tickets (mesa de ajuda) |
| changeStageTicket | Altera o estágio de um ticket, a partir do ID do ticket e do ID do novo estágio. A transição do estágio atual para o novo precisa estar permitida n... | Tickets (mesa de ajuda) |
| aiProvokeAssistant | Esse elemento adiciona um contexto ao assistente de IA associado ao atendimento e dispara o processamento do assistente, fazendo-o reagir ativament... | IA e assistentes |
| generateSurveyFormLink | Gera um link público de pesquisa do módulo Pesquisas e grava a URL gerada em variáveis do fluxo. A pesquisa precisa estar publicada. O link recebe... | Pesquisas, formulários e WebChat |
| submitSurveyFormResponse | Submete uma resposta de pesquisa do módulo Pesquisas diretamente, sem que o cliente precise acessar o link público. A pesquisa precisa estar public... | Pesquisas, formulários e WebChat |
| editSurveyFormResponse | Preenche perguntas ocultas (marcadas como is_hidden na pesquisa) de uma resposta de pesquisa já submetida, com valores vindos de variáveis do fluxo... | Pesquisas, formulários e WebChat |
| changeMessageVisualGroup | Altera o grupo de visualização (fk_visualgroup) de uma mensagem do chat atual, restringindo quem pode vê-la. Somente mensagens do próprio atendimen... | Mensagens e conteúdo |
| scheduleAutomation | Agenda a execução de uma automação sobre o atendimento atualmente associado ao fluxo, após o número de segundos informado. O id do agendamento gera... | Fluxo, lógica e gatilhos |
| cancelSchedule | Cancela um agendamento de execução de automação previamente criado (pelo elemento "Agendar execução de automação"), a partir do id do agendamento.... | Fluxo, lógica e gatilhos |
| startCall | Faz o PABX ligar para um número e, quando a pessoa atende, entrega a chamada num destino — ramal, fila de chamadas, URA telefônica ou grupo de toque. Dispara e segue, sem aguardar o atendimento. | Fluxo, lógica e gatilhos |
| sendForm | Envia um formulário personalizado (pré cadastrado no sistema) para o visitante do WebChat (V2). | Pesquisas, formulários e WebChat |
| sendFormFlow | Envia um fluxo de formulários (multi-etapas, pré cadastrado no sistema) para o visitante do WebChat (V2). | Pesquisas, formulários e WebChat |
| sendInformationCard | Envia uma MENSAGEM de cartão de informação para o visitante do WebChat V2 (type 26). A própria mensagem é o cartão, renderizado no design do client... | Pesquisas, formulários e WebChat |
| requestPushPermission | Envia ao visitante do WebChat V2 (type 26) uma MENSAGEM com um botão que abre o diálogo de notificações do cliente, onde ele pode ativar (subscreve... | Pesquisas, formulários e WebChat |
| generateWebchatMigrationLink | Gera um link EFÊMERO DE USO ÚNICO para MIGRAR o atendimento atual para uma fila WebChat V2 (type 26), e grava a URL gerada numa variável do fluxo.... | Pesquisas, formulários e WebChat |
| publishToExtension | Publica uma mensagem no CANAL de uma INSTALAÇÃO DE EXTENSÃO, entregue em tempo real às telas dos usuários de destino. Serve para o fluxo avisar a i... | Integrações, webhooks e extensões |
| lockOpportunityCart | Bloqueia o carrinho de uma oportunidade do CRM: a lista de produtos e o valor do frete passam a ser somente leitura para TODOS os usuários do siste... | CRM, oportunidade e carrinho |
| unlockOpportunityCart | Desfaz o bloqueio aplicado por lockOpportunityCart: a lista de produtos e o valor do frete voltam a ser editáveis pelos usuários no formulário da o... | CRM, oportunidade e carrinho |
| sendCartButton | Envia ao cliente uma MENSAGEM com um botão que ABRE O CARRINHO dele para conferência. | CRM, oportunidade e carrinho |
| replaceOpportunityCart | Substitui o carrinho INTEIRO de uma oportunidade pelo conteúdo de um objeto JSON. Serve para reescrever a lista de itens de uma vez a partir da res... | CRM, oportunidade e carrinho |
| sendSurveyFormMessage | Envia ao cliente do atendimento atual uma MENSAGEM DE PESQUISA do módulo Pesquisas. A pesquisa precisa estar publicada. | Pesquisas, formulários e WebChat |
| loop | Laço de repetição declarado — o jeito certo de repetir um trecho do fluxo (em vez de ligar a saída de um elemento de volta a um elemento anterior).... | Fluxo, lógica e gatilhos |
| queueChats | Lista os atendimentos ABERTOS de uma fila no momento da execução e grava o resultado em variáveis, sem alterar nada. Só leitura; tem saída única. | Atendimento, fila e bloqueios |
| blockChatManualTransfer | Impede que o atendimento associado ao fluxo seja transferido manualmente por um agente humano — para outro agente, para a fila ou por filtro de dis... | Atendimento, fila e bloqueios |
| unblockChatManualTransfer | Remove o impedimento de transferência manual por um agente humano do atendimento associado ao fluxo. Se nenhum atendimento associado estiver dispon... | Atendimento, fila e bloqueios |
| decrementProductStock | Diminui a "Quantidade em estoque" do CADASTRO de cada produto — não mexe no carrinho. Serve para o chatcommerce: ao fechar o pedido (por exemplo, n... | Catálogo, pedidos e estoque |
| incrementProductStock | Aumenta a "Quantidade em estoque" do CADASTRO de cada produto — não mexe no carrinho. Serve para devolver ao estoque o que foi baixado por decremen... | Catálogo, pedidos e estoque |
| sendWebappMessage | Envia ao cliente do atendimento atual uma MENSAGEM COM O LINK de um webapp instalado nesta instância — uma aplicação web de um parceiro que o clien... | Integrações, webhooks e extensões |
| aiDecision | Classifica um texto com um MODELO DE DECISÃO (Jev, da TypeSafe, ou Microsoft Decision-1, pelo OpenRouter). Esses modelos não geram texto: respondem... | IA e assistentes |
| addChatGuests | Convida um ou mais agentes para o atendimento, com o mesmo efeito do diálogo "Convidados" da tela do agente: os convidados passam a ver o atendimen... | Atendimento, fila e bloqueios |
| removeChatGuests | Remove agentes convidados do atendimento, com o mesmo efeito de o agente desmarcá-los no diálogo "Convidados": o convidado deixa de ver o atendimen... | Atendimento, fila e bloqueios |
| sendWaGroupMessage | Envia uma mensagem a um GRUPO do WhatsApp em nome do sistema (sem o nome de um agente). Não depende de atendimento: roda em URA e em automação, com... | Mensagens e conteúdo |
| manageProducts | Gerencia produtos do CADASTRO do catálogo (o mesmo do menu Produtos): cria, atualiza e remove, gravando pelo mesmo caminho do painel (o painel é av... | Catálogo, pedidos e estoque |
| datastoreQuery | Executa uma instrução no Datastore (o banco SQLite da instância): leitura, escrita e upsert, com os valores sempre em parâmetros. Saída única — o desfecho fica nas variáveis de resultado e de erro. | Datastore |
| datastoreScript | Executa um script SQL no Datastore, em transação única: criar e alterar tabelas, índices, visões e gatilhos, e manutenção em lote. Sem variáveis e sem parâmetros. | Datastore |
| setPriceTable | Define a tabela de preço do atendimento (e da oportunidade em contexto). A partir daí carrinho, catálogo do WebChat, assistente e variáveis de produto usam os valores da tabela. | Tabelas de preço |

## 5. Como testar antes de publicar

1. Monte ou edite o texto do fluxo.
2. Valide antes de salvar: o próprio sistema compila o texto e devolve erro de sintaxe com **linha e coluna**, e os erros de configuração por elemento.
3. Só depois grave. Ao gravar, cada versão fica no histórico e pode ser comparada e restaurada.

Todos os exemplos deste capítulo passaram por essa compilação antes de serem publicados.

## 6. Do texto ao arquivo.ivr

O mesmo fluxo existe em duas formas, e vale entender a diferença para não perder tempo:

| Forma | Onde aparece | Para que serve |
|---|---|---|
| Linguagem de fluxo (texto) | Nos exemplos deste capítulo e nas telas de importação/exportação por API e no histórico de versões. | Ler, comparar, versionar e criar/atualizar o fluxo por API. |
| Arquivo `.ivr` | Botão Exportar da tela Fluxo de Automação e URA; é o que o botão Importar aceita. | Levar um fluxo pronto de um ambiente para outro, com os elementos já ligados. |

Por dentro, o `.ivr` é o **registro do fluxo codificado**: um JSON com os dados do cabeçalho (nome, tipo, timeout) e o campo `options` com a lista de elementos. Cada elemento tem `id`, `type` (o número do tipo), posição na tela (`x`/`y`) e `config` (os campos da ficha). As ligações ficam em `config.nextElementId`; os ramos de uma condição ficam em `config.options`, cada um com o seu `nextElementId`.

> **O número do tipo é o mesmo em todo lugar.** `0` é Enviar mensagem, `4` é Encerrar atendimento, `5` é Transferir atendimento, `13` é Gerar protocolo e assim por diante — é exatamente o *tipo interno* mostrado em cada ficha deste capítulo.

Todo exemplo deste capítulo tem as duas formas: o texto (para ler e entender) e o arquivo `.ivr` (para importar e usar).

---

# Variáveis e Expressões do Fluxo

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-variaveis.html*

**Resumo.** Como escrever {{expressões}}: sintaxe, operadores, filtros e as 455 variáveis do sistema, por categoria.

> **O que é uma variável.** Praticamente todo campo de um fluxo aceita `{{expressão}}`. O caso mais simples é `{{nome_da_variavel}}`, que devolve o valor daquela variável no momento da execução. Este capítulo reúne as variáveis que o sistema oferece e as expressões que se pode montar com elas.

## 1. Sintaxe das expressões

| Regra | Exemplo |
|---|---|
| Tudo entre chaves duplas é uma expressão avaliada. | `{{chat_client_name}}` |
| Texto entre aspas, concatenado com `+`. | `{{"Olá, " + contact_name + "!"}}` |
| Acesso a propriedade de objeto e a item de lista. | `{{chat_contact.contact_name}}` · `{{chat_opportunities_list[0].opportunity_title}}` |
| Não é permitido chamar método nem função — a chamada devolve vazio. Para converter texto em número use `x * 1`. | `{{pedido_valor * 1 + 10}}` |
| Variável global vale em todos os fluxos da mesma fila e usa o prefixo `global.`. | `{{global.contador}}` |

> **As variáveis vivem em memória.** Elas se perdem se o serviço for reiniciado — para guardar algo que precisa durar, use o banco de valores persistentes.

## 2. Operadores

| Tipo | Operadores | Exemplo |
|---|---|---|
| Aritméticos | `+ - * / %` | `{{product_quantity * product_value}}` |
| Comparação | `==!= > >= < <=` | `{{opportunity_value > 1000}}` |
| Lógicos | `&& \|\|!` | `{{opportunity_value > 0 && contact_email!= ""}}` |
| Ternário | `condição? "se verdadeiro": "se falso"` | `{{opportunity_value >= 1000? "VIP": "Padrão"}}` |
| Agrupamento | parênteses | `{{(opportunity_products_subtotal - opportunity_products_discount_total) * 1.1}}` |

## 3. Filtros (pipes)

Sintaxe `{{valor | filtro:param1:param2}}`, encadeáveis da esquerda para a direita.

| Filtro | O que faz |
|---|---|
| `toUpperCase` / `toLowerCase` | Caixa alta / caixa baixa. |
| `capitalize` | Primeira letra de cada palavra em maiúscula. |
| `truncate:tamanho[:sufixo]` | Limita o texto (sufixo padrão "..."). |
| `default:"alternativa"` | Devolve a alternativa quando o valor é vazio, nulo ou indefinido. |
| `phone:"BR"\|"US"` | Formata telefone (o BR aceita com ou sem DDI 55). |
| `split:"separador"[:indice]` | Quebra o texto; sem índice devolve a lista, com índice devolve só aquele trecho (base 0; negativo conta do fim). |
| `substring:inicio[:tamanho]` | Extrai um trecho do texto. |
| `toFixed:casas` | Fixa as casas decimais. |
| `currency:"MOEDA":casas` | Formata como moeda (BRL, USD, EUR, GBP e outras). |
| `formatDate:"DD/MM/YYYY"` | Formata data (padrões do moment). |
| `addToDate:qtd:"unidade"` / `subtractToDate` | Soma/subtrai tempo (seconds, minutes, hours, days, weeks, months, years). |
| `sortBy:"campo"` | Ordena uma lista de objetos. |
| `where:"expressao"` | Filtra uma lista de objetos — `{{opportunity_products_list \| where:"product_quantity > 1"}}` |

> **Exemplos úteis:** `{{general_now_date | addToDate:1:"days" | formatDate:"DD/MM/YYYY"}}` · `{{(opportunity_products_subtotal + opportunity_freight) | toFixed:2 | currency:"BRL":2}}` · `{{contact_name | default:"cliente" | capitalize}}`

## 4. Expressão avaliada como valor

Vale para o ramo `expression` da condição e para a lista/contagem do laço. Aqui a expressão é pura, sem chaves, com as variáveis pelo nome.

- `conditionValue="pedido_valor * 1 > 100 && cidade == "SP""` — o ramo vale quando o resultado é verdadeiro.
- `list="{{chat_opportunities_list}}"` e `count="{{quantidade}}"` no laço.
- O resultado não vira texto: a lista chega como lista e a condição vale no sentido do JavaScript — `false`, `0`, `""`, `null` e variável inexistente são falsos; qualquer texto não vazio é verdadeiro, inclusive `"0"`. Para checar número, compare `x * 1 > 0`.
- Variável inexistente não é igual a `""`: para "vazia ou inexistente" use `!x`.
- Não é permitido: atribuição, mais de um comando, chaves dentro da expressão, função ou método.

## 5. Variáveis do sistema são somente leitura

As variáveis que o sistema fornece — as que descrevem o atendimento, a mensagem, a fila e o momento — refletem o estado atual e **não podem ser gravadas** pelo fluxo. Gravar num nome de sistema (com `newVar`, no retorno do `jscode`, no `varName` de uma pergunta ou no `itemVar` de um laço) não tem efeito: o valor continua o do sistema, e a gravação ignorada aparece como alerta na depuração do elemento.

**Exceção — dados do cliente do atendimento**, graváveis apenas pelo elemento `newVar` ou pelo retorno do `jscode`, que os gravam no próprio atendimento: `chat_client_name`, `chat_client_number`, `chat_client_email`, `chat_client_profile_name`, `chat_client_data` e `clientDocument`.

Para os seus próprios dados, use nomes próprios (ex.: `pedido_total`, `cliente_cpf`) — esses são variáveis do fluxo, livres para gravar e regravar.

## 6. Armadilhas

- **Expressão que falha vira texto vazio, silenciosamente.** Vazio no resultado é sinal de expressão errada, não de valor ausente.
- **`toFixed` e `currency` só operam sobre número.** Aplicados a texto derrubam a expressão inteira; e com o valor 0 devolvem 0 sem formatar.
- **O filtro tem precedência menor que o ternário:** `{{x? "a": "b" | toUpperCase}}` aplica o filtro só ao "b". Use parênteses.
- **Vírgula decimal não é número:** converta antes de somar ou comparar.

## 7. Catálogo de variáveis por categoria

As 19 categorias abaixo são as que o próprio sistema oferece ao escrever um fluxo.

### Gerais (sempre disponíveis) 4

| Variável | Tipo | Descrição |
|---|---|---|
| `general_salutation` | `string` | Saudação padrão (Bom dia, Boa tarde, Boa noite) |
| `general_salutation_lower_case` | `string` | Saudação em minúsculo |
| `general_now_date` | `date` | Data e hora atual |
| `general_now_timestamp` | `number` | Timestamp atual |

### Contato 29

| Variável | Tipo | Descrição |
|---|---|---|
| `contact_id` | `number` | ID do contato |
| `contact_name` | `string` | Nome |
| `contact_number` | `number` | Telefone |
| `contact_facebook` | `string` | Facebook |
| `contact_instagram` | `string` | Instagram |
| `contact_gbid` | `string` | Identificador do Google Business Messages |
| `contact_email` | `string` | E-mail |
| `contact_external` | `string` | ID externo |
| `contact_address` | `string` | Endereço |
| `contact_city` | `string` | Cidade |
| `contact_housenumber` | `string` | Número |
| `contact_house_number` | `string` | Número (mesmo valor de contact_housenumber — as duas grafias existem desde sempre e as duas são entregues) |
| `contact_addresscomp` | `string` | Complemento |
| `contact_neighborhood` | `string` | Bairro |
| `contact_postal_code` | `string` | CEP |
| `contact_state` | `string` | Estado |
| `contact_country` | `string` | País |
| `contact_document` | `string` | Documento |
| `contact_free1` | `string` | Campo livre 1 |
| `contact_free2` | `string` | Campo livre 2 |
| `contact_birth_date` | `date` | Data de nascimento |
| `contact_birth_date_YYYYMMDD` | `string` | Data de nascimento no formato YYYYMMDD |
| `contact_birth_date_MMDD` | `string` | Data de nascimento no formato MMDD |
| `contact_dot_not_disturb` | `number` | Não perturbe (0/1) |
| `contact_preferred_agents_array` | `list` | IDs agentes preferidos |
| `contact_preferred_agent` | `number` | ID agente preferencial |
| `contact_tags` | `string` | Tags separadas por vírgula |
| `contact_extradata` | `object` | Dados extras |
| `contact_company_id` | `number` | ID da empresa principal do contato (0 = sem empresa) |

### Atendimento (chat) 66

| Variável | Tipo | Descrição |
|---|---|---|
| `chat_id` | `number` | ID do atendimento |
| `chat_remote_id` | `string` | ID no serviço de mensageria |
| `chat_on_waiting_room` | `number` | Na sala de espera (0/1) |
| `chat_assistant_id` | `number` | ID do assistente de IA (0 se não houver) |
| `chat_client_id` | `string` | ID do cliente |
| `chat_page_id` | `string` | ID da página |
| `chat_page_name` | `string` | Nome da página |
| `chat_client_name` | `string` | Nome do cliente |
| `chat_client_number` | `string` | Número do cliente |
| `chat_client_profile_name` | `string` | Nome do perfil |
| `chat_client_data` | `object` | Dados do cliente |
| `chat_client_email` | `string` | E-mail do cliente |
| `chat_agent_id` | `number` | ID do agente atribuído |
| `chat_agent` | `object` | Dados do agente |
| `chat_contact_id` | `number` | ID do contato |
| `chat_contact` | `object` | Dados do contato |
| `chat_protocol` | `string` | Protocolo |
| `chat_last_chat_ai_score` | `number` | Nota IA último atendimento |
| `chat_last_chat_ai_summary` | `string` | Resumo IA |
| `chat_last_chat_ai_suggestion` | `string` | Sugestões IA |
| `chat_last_agent_id` | `number` | ID último agente |
| `chat_last_agent` | `object` | Dados último agente |
| `chat_recent_agent_id` | `number` | ID do atendente humano atual; se não houver, o do último atendente humano que esteve associado a ESTE atendimento (0 se nunca houve). Diferente de chat_last_agent_id, que vem do atendimento anterior do cliente |
| `chat_recent_assistant_id` | `number` | ID do assistente de IA atual; se não houver, o do último assistente que atuou neste atendimento (0 se nunca houve) |
| `chat_responded` | `number` | Foi respondido (0/1) |
| `chat_responded_by_agent` | `number` | Respondido por agente (0/1) |
| `chat_locked` | `number` | Bloqueado (0/1) |
| `chat_locked_agent_id` | `number` | ID agente bloqueado |
| `chat_open_time_seconds` | `number` | Tempo aberto em segundos |
| `chat_open_time_minutes` | `number` | Tempo aberto em minutos |
| `chat_open_time_formatted` | `string` | Tempo formatado |
| `chat_begin_timestamp` | `number` | Timestamp abertura |
| `chat_queue_id` | `number` | ID da fila |
| `chat_queue_type` | `string` | Tipo da fila |
| `chat_queue_name` | `string` | Nome da fila |
| `chat_queue_open_count` | `number` | Atendimentos ABERTOS agora na fila do atendimento (todos os estados abaixo somados). Contadores ao vivo, sem lista; para a lista, use o elemento queueChats (só em automações). Numa automação sem atendimento, a fila é a fila técnica em que ela roda. Na aba "Testar" valem 0 |
| `chat_queue_waiting_count` | `number` | Aguardando atendente na fila (sem atendente, fora da URA e da sala de espera; inclui o recém-aberto ainda não distribuído). Diferente do "Aguardando atendimento na fila" do SLA, que conta também a URA |
| `chat_queue_assigned_count` | `number` | Com atendente (inclui atendente robô), fora da URA e da sala de espera |
| `chat_queue_waiting_room_count` | `number` | Na sala de espera, fora da URA |
| `chat_queue_on_ivr_count` | `number` | Em URA (inclui atendimento com assistente de IA; automação rodando sobre o atendimento não conta) |
| `chat_from_comment` | `number` | Aberto por comentário (0/1) |
| `chat_session_locked` | `number` | Sessão bloqueada (0/1) |
| `chat_opportunities_count` | `number` | Quantidade de oportunidades |
| `chat_opportunities_list` | `list` | Lista de oportunidades |
| `chat_cart_active` | `number` | A fila do atendimento tem o Carrinho sincronizado ativo e configurado (0/1). É o que distingue "esta fila não trabalha com carrinho" de "o carrinho ainda não nasceu". Vale 0 numa automação executada sem atendimento real, ainda que a fila esteja configurada; o atendimento de teste da aba "Testar" conta como real |
| `chat_cart_id` | `number` | ID da oportunidade que É o carrinho sincronizado neste atendimento, 0 se não houver. ATALHO DIRETO — dispensa procurar o carrinho dentro de chat_opportunities_list, o que com mais de uma oportunidade associada acertava por sorte. Segue exatamente o que o painel do agente e a tela do cliente reconhecem como carrinho: volta a 0 se a oportunidade sair da etapa de carrinho (arrastada no kanban, ou já convertida em pedido) ou se o atendimento passar para uma fila cujo carrinho aponta para outro funil. NÃO serve para ler o carrinho ABANDONADO na automação de fim de atendimento: quando ela roda, o carrinho já foi fechado ou excluído e as chaves valem 0 — para esse caso existe o aviso próprio de carrinho abandonado |
| `chat_cart_items_count` | `number` | Total de itens no carrinho (soma das quantidades de todas as linhas), 0 sem carrinho |
| `chat_cart_lines_count` | `number` | Produtos distintos (linhas) no carrinho, 0 sem carrinho |
| `chat_cart_subtotal` | `number` | Preço x quantidade dos itens, SEM desconto e SEM frete, 0 sem carrinho |
| `chat_cart_discount` | `number` | Total de descontos dos itens, 0 sem carrinho |
| `chat_cart_freight` | `number` | Frete do carrinho, 0 sem carrinho ou sem frete informado |
| `chat_cart_total` | `number` | Subtotal - descontos + frete. É o número que o atendente e o cliente veem, 0 sem carrinho |
| `chat_cart_recurrent_total` | `number` | Total recorrente (mensalidades) já com descontos recorrentes, sem frete, 0 sem carrinho |
| `chat_cart_locked` | `number` | Carrinho bloqueado para edição pelos usuários (0/1). Ver opportunity_cart_locked |
| `chat_cart_converted_count` | `number` | Pedidos já fechados neste atendimento a partir do carrinho, 0 enquanto nenhum foi fechado |
| `chat_end_reason` | `string` | Motivo fechamento |
| `chat_end_reason_obs` | `string` | Observações fechamento |
| `chat_company_id` | `number` | ID da empresa do atendimento (0 = sem empresa). Padrão = empresa principal do contato; pode ter sido escolhida pelo atendente ou pela abertura do atendimento |
| `chat_ivr_id` | `number` | ID da URA em que o atendimento está agora (0 se não estiver em URA) |
| `chat_on_ivr` | `number` | Está numa URA agora (0/1). Inclui o atendimento com assistente de IA; automação rodando sobre o atendimento não conta |
| `chat_on_assistant` | `number` | Está sendo atendido por um assistente de IA agora (0/1); o ID está em chat_assistant_id. Com 1, chat_on_ivr também é 1 (o assistente roda dentro de uma URA) |
| `chat_pricetable_id` | `number` | ID da tabela de preço do atendimento (0 = preços gerais). Somente leitura; muda com o elemento setPriceTable, pelo atendente ou pela integração |
| `chat_pricetable_code` | `string` | Código da tabela de preço do atendimento (vazio = preços gerais) |
| `chat_pricetable_name` | `string` | Nome da tabela de preço do atendimento (vazio = preços gerais) |
| `chat_pricetable_internalid` | `string` | ID interno (ERP) da tabela de preço do atendimento (vazio quando não houver) |
| `chat_pricetable_currency` | `string` | Moeda própria da tabela de preço do atendimento (ISO 4217; vazio = moeda do produto) |

### Mensagem 25

| Variável | Tipo | Descrição |
|---|---|---|
| `message_id` | `number` | ID da mensagem |
| `message_client_id` | `string` | ID do cliente |
| `message_file` | `object` | Dados do arquivo anexo |
| `message_service_id` | `string` | ID no serviço |
| `message_system_id` | `string` | ID no sistema |
| `message_text` | `string` | Texto |
| `message_subject` | `string` | Assunto (e-mail) |
| `message_footer_info` | `string` | Informações de rodapé |
| `message_direction` | `string` | Direção (in/out/comments/etc) |
| `message_ad_url` | `string` | URL do anúncio |
| `message_ad_title` | `string` | Título do anúncio |
| `message_ad_body` | `string` | Corpo do anúncio |
| `message_button_id` | `string` | ID botão clicado |
| `message_is_comment` | `number` | É comentário (0/1) |
| `message_location_latitude` | `number` | Latitude |
| `message_location_longitude` | `number` | Longitude |
| `message_audio_transcription` | `string` | Transcrição áudio |
| `message_cart` | `list` | Carrinho de produtos |
| `message_cart_count` | `number` | Itens no carrinho |
| `message_cart_internalcodes` | `string` | Códigos internos |
| `message_cart_qtys` | `string` | Quantidades |
| `message_catalog_cart_add` | `number` | 1 quando o atendimento foi ABERTO porque o cliente adicionou um item ao carrinho pelo catálogo aberto por link (catálogo sincronizado local). Use para ramificar e tratar a intenção de compra logo na entrada, em vez de tratar a mensagem como texto comum |
| `message_catalog_product_id` | `number` | ID do produto que o cliente acrescentou ao carrinho pelo catálogo |
| `message_catalog_product_name` | `string` | Nome desse produto |
| `message_catalog_product_qty` | `number` | Quantidade acrescentada |

### Chamada 29

| Variável | Tipo | Descrição |
|---|---|---|
| `call_id` | `string` | ID da chamada no PABX |
| `call_protocol` | `string` | Protocolo |
| `call_src` | `string` | Número de origem |
| `call_src_user_id` | `number` | ID usuário origem |
| `call_src_contact_id` | `number` | ID contato origem |
| `call_src_contact` | `object` | Dados contato origem |
| `call_dst` | `string` | Número destino |
| `call_dst_user_id` | `number` | ID usuário destino |
| `call_answered` | `number` | Atendida (0/1) |
| `call_dst_contact_id` | `number` | ID contato destino |
| `call_dst_contact` | `object` | Dados contato destino |
| `call_assistant_id` | `number` | ID assistente IA |
| `call_queue_id` | `number` | ID da fila |
| `call_queue_name` | `string` | Nome da fila |
| `call_linkedid` | `string` | LinkedId PABX |
| `call_opportunities_count` | `number` | Quantidade oportunidades |
| `call_opportunities_list` | `list` | Lista oportunidades |
| `call_cart_active` | `number` | A fila DONA do carrinho (a primeira por onde a chamada passou com a função ativa, e que continua valendo depois de a ligação sair dela) tem o Carrinho sincronizado ativo e configurado (0/1). É o que distingue "esta fila não trabalha com carrinho" de "o carrinho ainda não nasceu". Vale 0 numa automação executada sem atendimento real, ainda que a fila esteja configurada; o atendimento de teste da aba "Testar" conta como real |
| `call_cart_id` | `number` | ID da oportunidade que É o carrinho sincronizado nesta chamada, 0 se não houver. ATALHO DIRETO — dispensa procurar o carrinho dentro de call_opportunities_list, o que com mais de uma oportunidade associada acertava por sorte. Segue exatamente o que o painel do agente e a tela do cliente reconhecem como carrinho: volta a 0 se a oportunidade sair da etapa de carrinho (arrastada no kanban, ou já convertida em pedido) ou se o atendimento passar para uma fila cujo carrinho aponta para outro funil. NÃO serve para ler o carrinho ABANDONADO na automação de fim de atendimento: quando ela roda, o carrinho já foi fechado ou excluído e as chaves valem 0 — para esse caso existe o aviso próprio de carrinho abandonado |
| `call_cart_items_count` | `number` | Total de itens no carrinho (soma das quantidades de todas as linhas), 0 sem carrinho |
| `call_cart_lines_count` | `number` | Produtos distintos (linhas) no carrinho, 0 sem carrinho |
| `call_cart_subtotal` | `number` | Preço x quantidade dos itens, SEM desconto e SEM frete, 0 sem carrinho |
| `call_cart_discount` | `number` | Total de descontos dos itens, 0 sem carrinho |
| `call_cart_freight` | `number` | Frete do carrinho, 0 sem carrinho ou sem frete informado |
| `call_cart_total` | `number` | Subtotal - descontos + frete. É o número que o atendente vê no carrinho do telefone, 0 sem carrinho |
| `call_cart_recurrent_total` | `number` | Total recorrente (mensalidades) já com descontos recorrentes, sem frete, 0 sem carrinho |
| `call_cart_locked` | `number` | Carrinho bloqueado para edição pelos usuários (0/1). Ver opportunity_cart_locked |
| `call_cart_converted_count` | `number` | Pedidos já fechados nesta chamada a partir do carrinho, 0 enquanto nenhum foi fechado |
| `call_digits` | `string` | Dígitos recebidos |

### Fim de chamada 16

| Variável | Tipo | Descrição |
|---|---|---|
| `call_end_answered` | `number` | O número discado atendeu (0/1) |
| `call_end_status` | `string` | ANSWERED (atendeu), NO_ANSWER (não atendeu), BUSY (ocupado), FAILED (falha) ou UNKNOWN (desfecho não determinado). BUSY e FAILED só são confiáveis quando a chamada sai por um tronco escolhido (trunkName); sem ele, costumam aparecer como NO_ANSWER |
| `call_end_reason` | `string` | Código bruto do PABX para o desfecho (ex.: "5" ocupado, "8" falha, "3" tempo de toque esgotado) ou "TIMEOUT" |
| `call_end_duration` | `number` | Segundos do envio da chamada até o fim |
| `call_end_connected_time` | `number` | Segundos do atendimento até o fim, incluindo o tempo na fila/URA do destino; 0 se não atendeu |
| `call_end_ring_time` | `number` | Segundos do envio até o atendimento (ou até a falha) |
| `call_end_begin_time` | `date` | Momento do envio da chamada |
| `call_end_answer_time` | `date` | Momento em que o número atendeu; vazio se não atendeu |
| `call_end_end_time` | `date` | Momento do fim. Se a conexão com o PABX caiu e voltou durante a ligação, é o momento da reconexão |
| `call_end_number` | `string` | Número discado |
| `call_end_destination_type` | `string` | Tipo do destino (ramal, fila, ivr ou grupo_toque) |
| `call_end_destination_id` | `string` | Número discável do destino |
| `call_end_linkedid` | `string` | Identificador (linkedid) real da chamada no PABX |
| `call_end_origin_chat_id` | `string` | ID do atendimento do fluxo que originou a chamada, como texto (ex.: "123"). Vazio quando o fluxo de origem não tinha atendimento (automação sem atendimento) ou era uma URA telefônica |
| `call_end_origin_automation_id` | `number` | ID do fluxo que originou a chamada |
| `call_end_chain_depth` | `number` | Nível na cadeia de chamadas originadas por automações de fim de ligação (1 na primeira). A partir de 5 o fim de uma nova chamada não é mais acompanhado |

### PABX (telefonia) 18

| Variável | Tipo | Descrição |
|---|---|---|
| `pbx_id` | `number` | ID do PABX |
| `pbx_name` | `string` | Nome |
| `pbx_online` | `number` | Online (0/1) |
| `pbx_status_code` | `number` | Status |
| `pbx_ociid` | `string` | Identificador do PABX na nuvem |
| `pbx_public_ip` | `string` | IP público |
| `pbx_private_ip` | `string` | IP privado |
| `pbx_instance_id` | `number` | ID da instância vinculada (0 quando não houver) |
| `pbx_instance_name` | `string` | Nome da instância vinculada (vazio quando não houver) |
| `pbx_plan_id` | `number` | ID do plano (0 quando não houver) |
| `pbx_plan_name` | `string` | Nome do plano (vazio quando não houver) |
| `pbx_activation_date` | `date` | Data de ativação |
| `pbx_deactivation_date` | `date` | Data de desativação |
| `pbx_end_of_trial_date` | `date` | Data de término do trial |
| `pbx_extensions` | `number` | Ramais |
| `pbx_db_used` | `number` | Espaço de banco de dados utilizado, em GB |
| `pbx_extra_monthly_charge` | `number` | Cobrança mensal extra |
| `pbx_monthly_cost` | `number` | Custo mensal |

### Oportunidade (CRM) 69

| Variável | Tipo | Descrição |
|---|---|---|
| `opportunity_id` | `number` | ID da oportunidade |
| `opportunity_title` | `string` | Título |
| `opportunity_stage_id` | `number` | ID da etapa atual |
| `opportunity_stage_name` | `string` | Nome da etapa atual |
| `opportunity_new_stage_id` | `number` | ID da nova etapa |
| `opportunity_new_stage_name` | `string` | Nome da nova etapa |
| `opportunity_old_stage_id` | `number` | ID da etapa anterior |
| `opportunity_old_stage_name` | `string` | Nome da etapa anterior |
| `opportunity_responsable_id` | `number` | ID do responsável |
| `opportunity_responsible_id` | `number` | ID do responsável (mesmo valor de opportunity_responsable_id — as duas grafias existem desde sempre e as duas são entregues) |
| `opportunity_responsable_name` | `string` | Nome do responsável |
| `opportunity_responsible_name` | `string` | Nome do responsável (mesmo valor de opportunity_responsable_name) |
| `opportunity_responsible` | `object` | Objeto do usuário responsável (os mesmos campos de chat_agent); objeto vazio quando não há responsável |
| `opportunity_clientid` | `string` | ID do cliente |
| `opportunity_main_phone` | `string` | Telefone principal |
| `opportunity_main_mail` | `string` | E-mail principal |
| `opportunity_value` | `number` | Valor |
| `opportunity_recurrent_value` | `number` | Valor recorrente |
| `opportunity_probability` | `number` | Probabilidade de fechamento |
| `opportunity_pipeline_id` | `number` | ID do funil |
| `opportunity_pipeline_name` | `string` | Nome do funil |
| `opportunity_stage_begin_timestamp` | `number` | Timestamp entrada na etapa |
| `opportunity_expected_close_date` | `date` | Data de fechamento esperada |
| `opportunity_expected_close_date_timestamp` | `number` | Timestamp fechamento esperado |
| `opportunity_expected_close_date_YYYYMMDD` | `string` | Data de fechamento esperada no formato YYYYMMDD |
| `opportunity_expected_close_date_MMDD` | `string` | Data de fechamento esperada no formato MMDD |
| `opportunity_expected_close_date_moment` | `object` | Objeto Momentjs da data de fechamento esperada |
| `opportunity_expected_close_date_iso` | `string` | Data fechamento ISO |
| `opportunity_status` | `number` | Estado (0=aberta, 1=ganha, 2=perdida) |
| `opportunity_tags` | `string` | Tags separadas por vírgula |
| `opportunity_tags_count` | `number` | Quantidade de tags |
| `opportunity_tags_ids` | `string` | IDs das tags separados por vírgula |
| `opportunity_tags_ids_list` | `list` | Lista de IDs das tags |
| `opportunity_tags_list` | `list` | Lista de nomes das tags |
| `opportunity_products_list` | `list` | Lista de produtos |
| `opportunity_products_count` | `number` | Quantidade de LINHAS de produto da oportunidade |
| `opportunity_close_reason` | `string` | Motivo da perda |
| `opportunity_close_value` | `number` | Valor de fechamento |
| `opportunity_close_recurrent_value` | `number` | Valor recorrente fechamento |
| `opportunity_close_obs` | `string` | Observações fechamento |
| `opportunity_closed_by_id` | `number` | ID de quem fechou |
| `opportunity_closed_by_name` | `string` | Nome de quem fechou |
| `opportunity_closed_at_date` | `date` | Data de fechamento |
| `opportunity_closed_at_date_timestamp` | `number` | Timestamp fechamento |
| `opportunity_closed_at_date_YYYYMMDD` | `string` | Data de fechamento no formato YYYYMMDD |
| `opportunity_closed_at_date_MMDD` | `string` | Data de fechamento no formato MMDD |
| `opportunity_closed_at_date_moment` | `object` | Objeto Momentjs da data de fechamento |
| `opportunity_contacts_count` | `number` | Quantidade de contatos |
| `opportunity_contacts_list` | `list` | Lista de contatos |
| `opportunity_files_count` | `number` | Quantidade de arquivos |
| `opportunity_files_list` | `list` | Lista de arquivos |
| `opportunity_extradata` | `object` | Dados de formulários personalizados |
| `opportunity_products_internalcodes` | `string` | Códigos internos dos produtos |
| `opportunity_products_qtys` | `string` | Quantidades dos produtos |
| `opportunity_products_names` | `string` | Nomes dos produtos |
| `opportunity_products_prices` | `string` | Preços dos produtos |
| `opportunity_products_subtotal` | `number` | Subtotal dos produtos |
| `opportunity_products_discount_total` | `number` | Desconto total |
| `opportunity_products_total_value` | `number` | Valor total dos produtos, já com quantidades e descontos |
| `opportunity_products_total_recurrent_value` | `number` | Valor recorrente total dos produtos, já com quantidades e descontos |
| `opportunity_campaign_id` | `number` | ID da campanha de disparo que originou a oportunidade (0 quando não houver) |
| `opportunity_campaign_name` | `string` | Nome da campanha de disparo que originou a oportunidade (vazio quando não houver) |
| `opportunity_freight` | `number` | Valor do frete do carrinho |
| `opportunity_cart_locked` | `number` | Carrinho bloqueado para edição pelos usuários (0/1). Definida pelos elementos lockOpportunityCart / unlockOpportunityCart. Quando 1, a lista de produtos e o frete ficam somente leitura na interface, mas os elementos de produto da URA/automação seguem alterando o carrinho normalmente. Bloquear também CONGELA os preços dos itens (desbloquear descongela) e, em fila de WebChat V2 com Carrinho sincronizado, IMPEDE o fechamento do pedido pelo cliente |
| `opportunity_pricetable_id` | `number` | ID da tabela de preço da oportunidade (0 = preços gerais). Somente leitura; muda com o elemento setPriceTable ou pela tela |
| `opportunity_pricetable_code` | `string` | Código da tabela de preço da oportunidade (vazio = preços gerais) |
| `opportunity_pricetable_name` | `string` | Nome da tabela de preço da oportunidade (vazio = preços gerais) |
| `opportunity_pricetable_internalid` | `string` | ID interno (ERP) da tabela de preço da oportunidade (vazio quando não houver) |
| `opportunity_pricetable_currency` | `string` | Moeda própria da tabela de preço da oportunidade (ISO 4217; vazio = moeda do produto) |

### Produto 24

| Variável | Tipo | Descrição |
|---|---|---|
| `product_id` | `number` | ID do produto |
| `product_name` | `string` | Nome |
| `product_url` | `string` | URL |
| `product_description` | `string` | Descrição |
| `product_internal_code` | `string` | Código interno |
| `product_gtin` | `string` | GTIN |
| `product_measurement_unit` | `string` | Unidade de medida |
| `product_value` | `number` | Preço que vale para o item — o promocional em vigor quando houver, senão o de tabela |
| `product_recurrent_value` | `number` | Valor recorrente |
| `product_quantity` | `number` | Quantidade |
| `product_discount` | `number` | Desconto EFETIVO da linha, em percentual — a soma do desconto concedido pelo atendente com o desconto do sistema, com teto de 100%. É este que define o total da linha |
| `product_recurrent_discount` | `number` | Desconto efetivo recorrente, mesma composição |
| `product_user_discount` | `number` | Parcela do desconto concedida pelo ATENDENTE (limitada pelo desconto máximo do cadastro do produto) |
| `product_system_discount` | `number` | Parcela do desconto concedida pelo SISTEMA — automação, extensão, API ou assistente de IA. NÃO é limitada pelo desconto máximo do produto e o atendente não a altera pela tela. Some com a parcela do atendente |
| `product_user_recurrent_discount` | `number` | Idem, sobre o valor recorrente |
| `product_system_recurrent_discount` | `number` | Idem, sobre o valor recorrente |
| `product_disable_users_discount` | `number` | 1 quando o desconto manual do atendente está bloqueado nesta linha (o desconto dele é zerado e o botão some do painel) |
| `product_cart_notes` | `string` | Observação interna da linha, escrita por automação ou extensão. Aparece só no carrinho do atendente, nunca no catálogo do cliente |
| `product_offer_text` | `string` | Texto de oferta/campanha do cadastro do produto (ex.: "Leve 3 pague 2"), exibido nos cards para o atendente e para o cliente |
| `product_alternative_products` | `string` | Códigos internos dos produtos alternativos cadastrados para este item (os que o substituem de forma direta), separados por vírgula |
| `product_observations` | `string` | Observações do cadastro do produto (texto livre interno, até 500 caracteres). Não confundir com product_cart_notes, que é a observação da LINHA do carrinho |
| `product_extradata` | `object` | Campos adicionais do cadastro do produto pela chave (ex.: `{{product_details.product_extradata.cor}}` ). Traz todos os campos cadastrados, independentemente da visibilidade para a IA; campo sem valor não aparece (multisseleção vem como lista e data como `AAAA-MM-DD` ) |
| `product_total_value` | `number` | Valor total |
| `product_total_recurrent_value` | `number` | Valor recorrente total |

### Tarefa 18

| Variável | Tipo | Descrição |
|---|---|---|
| `task_id` | `number` | ID da tarefa |
| `task_title` | `string` | Título |
| `task_description` | `string` | Descrição |
| `task_owner_id` | `number` | ID responsável |
| `task_owner_name` | `string` | Nome responsável |
| `task_priority` | `number` | Prioridade |
| `task_duedate` | `date` | Data vencimento |
| `task_status` | `number` | Status (0=parada, 1=execução, 2=concluída) |
| `task_finishdate` | `date` | Data conclusão |
| `task_progress` | `number` | Progresso |
| `task_opportunity_id` | `number` | ID oportunidade |
| `task_opportunity_object` | `object` | Dados da oportunidade |
| `task_schedule_begin` | `date` | Início agendamento |
| `task_schedule_end` | `date` | Fim agendamento |
| `task_action_id` | `number` | ID ação personalizada |
| `task_action_data` | `string` | Dados da ação personalizada (o conteúdo que a ação gravou na tarefa) |
| `task_contacts_list` | `list` | Lista de contatos |
| `task_contacts_count` | `number` | Quantidade contatos |

### Ticket 36

| Variável | Tipo | Descrição |
|---|---|---|
| `ticket_id` | `number` | ID do ticket |
| `ticket_number` | `string` | Número do ticket |
| `ticket_subject` | `string` | Assunto |
| `ticket_description` | `string` | Descrição |
| `ticket_status` | `number` | Status |
| `ticket_priority` | `number` | Prioridade |
| `ticket_channel` | `number` | Canal de origem |
| `ticket_classification` | `string` | Nome da classificação (vazio quando não houver) |
| `ticket_classification_id` | `number` | ID da classificação (vazio quando não houver) |
| `ticket_reason` | `string` | Nome do motivo (vazio quando não houver) |
| `ticket_sub_reason` | `string` | Nome do submotivo (vazio quando não houver) |
| `ticket_queue_code` | `string` | Código da fila de tickets |
| `ticket_agent_id` | `number` | ID do atendente responsável (vazio quando não houver) |
| `ticket_agent_name` | `string` | Nome do atendente responsável (vazio quando não houver) |
| `ticket_created_at` | `date` | Data de criação |
| `ticket_sla_deadline` | `date` | Prazo de SLA do ticket |
| `ticket_queue_sla_deadline` | `date` | Prazo de SLA da fila |
| `ticket_is_sla_met` | `number` | SLA cumprido (0/1; vazio enquanto indefinido — 0 é valor válido) |
| `ticket_first_response_at` | `date` | Data da primeira resposta |
| `ticket_resolved_at` | `date` | Data de resolução |
| `ticket_tracking_url` | `string` | URL pública de acompanhamento |
| `ticket_contacts` | `list` | Contatos vinculados (objetos com id, nome, telefone, e-mail...) |
| `ticket_contacts_count` | `number` | Quantidade de contatos vinculados |
| `ticket_supervisors` | `list` | Supervisores da fila de tickets |
| `ticket_supervisors_count` | `number` | Quantidade de supervisores |
| `ticket_stage_id` | `number` | ID da etapa (vazio quando não houver) |
| `ticket_stage_name` | `string` | Nome da etapa (vazio quando não houver) |
| `ticket_stage_color` | `string` | Cor da etapa (vazio quando não houver) |
| `ticket_stage_flow_id` | `number` | ID do fluxo de etapas (vazio quando não houver) |
| `ticket_stage_is_initial` | `number` | A etapa é a inicial (0/1; vazio quando não houver etapa) |
| `ticket_stage_is_final` | `number` | A etapa é final (0/1; vazio quando não houver etapa) |
| `ticket_created_by_id` | `number` | [evento] ID de quem CRIOU o ticket — só na automação de criação, e gravável |
| `ticket_created_by_name` | `string` | [evento] Nome de quem CRIOU o ticket — só na automação de criação, e gravável |
| `sla_alert_id` | `number` | [evento] ID do alerta de SLA — só na automação de alerta de SLA, e gravável |
| `sla_alert_threshold_percent` | `number` | [evento] Percentual do limiar atingido — só na automação de alerta de SLA, e gravável |
| `sla_alert_fired_level` | `number` | [evento] Nível do limiar disparado — só na automação de alerta de SLA, e gravável |

### Pesquisa de satisfação 14

| Variável | Tipo | Descrição |
|---|---|---|
| `survey_form_id` | `number` | ID da pesquisa respondida |
| `survey_form_link_id` | `number` | ID do link que originou a resposta |
| `survey_form_response_id` | `number` | ID da resposta criada — use em responseIdVar do elemento editSurveyFormResponse |
| `survey_chat_id` | `number\|string` | ID do chat vinculado ao link; vazio se não houver o vínculo ou a pesquisa não tiver a associação "chat" habilitada |
| `survey_call_id` | `number\|string` | ID da ligação vinculada ao link; vazio sem o vínculo |
| `survey_chat_queue_id` | `number\|string` | ID da fila de chat vinculada ao link; vazio sem o vínculo |
| `survey_tickets_queue_id` | `number\|string` | ID da fila de tickets vinculada ao link; vazio sem o vínculo |
| `survey_ticket_id` | `number\|string` | ID do ticket vinculado ao link; vazio sem o vínculo |
| `survey_opportunity_id` | `number\|string` | ID da oportunidade vinculada ao link; vazio sem o vínculo |
| `survey_pipeline_id` | `number\|string` | ID do funil vinculado ao link; vazio sem o vínculo |
| `survey_company_id` | `number\|string` | ID da empresa vinculada ao link; vazio sem o vínculo |
| `survey_contact_id` | `number\|string` | ID do contato vinculado ao link; vazio sem o vínculo |
| `survey_agent_id` | `number\|string` | ID do atendente que gerou o link; vazio sem o vínculo |
| `survey_assistant_id` | `number\|string` | ID do assistente de IA vinculado ao link; vazio sem o vínculo |

### Resultado de IA 10

| Variável | Tipo | Descrição |
|---|---|---|
| `ai_result_chat_id` | `number` | ID do atendimento |
| `ai_result_chat_client_id` | `string` | ID do cliente |
| `ai_result_chat_client_name` | `string` | Nome do cliente |
| `ai_result_chat_client_number` | `string` | Número do cliente |
| `ai_result_chat_contact_id` | `number` | ID do contato |
| `ai_result_chat_protocol` | `string` | Protocolo |
| `ai_result_chat_end_reason` | `string` | Motivo fechamento |
| `ai_result_score` | `number` | Pontuação |
| `ai_result_resume` | `string` | Resumo |
| `ai_result_suggestions` | `string` | Sugestões |

### Agente/usuário 19

| Variável | Tipo | Descrição |
|---|---|---|
| `agent_id` | `number` | ID do agente |
| `agent_full_name` | `string` | Nome completo |
| `agent_user_name` | `string` | Nome de usuário |
| `agent_sip_number` | `string` | Número do ramal |
| `agent_available` | `number` | Disponível (0/1) |
| `agent_logged` | `number` | Logado (0/1) |
| `agent_paused` | `number` | Em pausa (0/1) |
| `agent_pause_reason_id` | `number` | ID motivo pausa |
| `agent_pause_begin_timestamp` | `number` | Timestamp início pausa |
| `agent_chats_count` | `number` | Quantidade atendimentos |
| `agent_filters` | `string` | Filtros |
| `agent_filters_count` | `number` | Quantidade filtros |
| `agent_filters_list` | `list` | Lista filtros |
| `agent_chats_today` | `number` | Atendimentos hoje |
| `agent_calls_today` | `number` | Ligações hoje |
| `agent_in_call` | `number` | Em ligação (0/1) |
| `agent_idle` | `number` | Ocioso (0/1) |
| `agent_ext_id` | `string` | ID externo |
| `agent_ext_data` | `string` | Dados extras |

### Arquivo 6

| Variável | Tipo | Descrição |
|---|---|---|
| `file_id` | `number` | ID do arquivo |
| `file_name` | `string` | Nome |
| `file_mimetype` | `string` | Mimetype |
| `file_hash` | `string` | Hash |
| `file_length` | `number` | Tamanho |
| `file_url` | `string` | URL |

### Agendamento 8

| Variável | Tipo | Descrição |
|---|---|---|
| `schedule_id` | `string` | ID do agendamento que disparou a execução |
| `schedule_name` | `string` | Nome do agendamento |
| `schedule_origin` | `string` | Como a execução começou: "scheduled" (na hora planejada), "manual" (botão "Executar agora" ou MCP) ou "recovery" (recuperação de uma ocorrência atrasada, executada UMA vez dentro da carência de atraso) |
| `schedule_planned_at` | `string` | Instante PLANEJADO da ocorrência, ISO 8601 em UTC (ex.: 2026-10-05T12:00:00.000Z). Numa execução manual é o instante do disparo |
| `schedule_planned_at_local` | `string` | O mesmo instante no fuso do agendamento, formato DD/MM/AAAA HH:mm (ex.: 05/10/2026 09:00) |
| `schedule_run_number` | `string` | Número da execução agendada (1 na primeira). Numa execução manual é a quantidade de execuções agendadas já feitas |
| `schedule_timezone` | `string` | Fuso horário do agendamento (IANA, ex.: America/Sao_Paulo) |
| `schedule_vars` | `object` | Todas as variáveis estáticas do agendamento, como objeto {nome: texto} |

### WebApp/WebChat 6

| Variável | Tipo | Descrição |
|---|---|---|
| `webapp_payload` | `object` | Objeto JSON enviado pela página, higienizado e tratado como DADO, nunca avaliado. Limite de 64 KB. Trate como message_text: valide antes de levar a variável de sistema, a URL ou a outro atendimento |
| `webapp_id` | `string` | Identificador global do webapp (ex.: "acme.pedidos"). Não vazio ⇔ a execução veio de um webapp |
| `webapp_install_id` | `number` | Id da instalação do webapp nesta instância |
| `webapp_alias` | `string` | Alias da ação que a página pediu (o administrador liga alias -> automação na instalação) |
| `webapp_run_id` | `string` | Id único desta execução |
| `webapp_response` | `any` | ESCRITA do fluxo. O que a automação deixar aqui volta ao navegador do cliente como "result" (JSON, até 32 KB); não coloque dado interno |

### Extensão 5

| Variável | Tipo | Descrição |
|---|---|---|
| `extension_payload` | `object` | Objeto JSON arbitrário entregue pela extensão. É a forma ESTRUTURADA — use nos elementos que leem objeto, como "Substituir carrinho da oportunidade". Limite de 256 KB |
| `extension_payload_json` | `string` | O mesmo objeto serializado. Use em condição de variável, texto de mensagem e requisição HTTP, que trabalham com string |
| `extension_id` | `string` | Identificador da extensão que disparou (ex.: "acme.financeiro") |
| `extension_install_id` | `number` | Id da instalação da extensão nesta instância |
| `extension_label` | `string` | Rótulo dado à instalação pelo administrador — distingue duas instalações da MESMA extensão |

### Instância 53

| Variável | Tipo | Descrição |
|---|---|---|
| `instance_id` | `number` | ID da instância |
| `instance_name` | `string` | Nome |
| `instance_online` | `number` | Online (0/1) |
| `instance_status_code` | `number` | Status (0=aviso, 1=trial, 2=ativa, 3=cancelada) |
| `instance_server_name` | `string` | Nome do servidor que hospeda a instância |
| `instance_document` | `string` | Documento |
| `instance_client_name` | `string` | Nome do cliente |
| `instance_contact1_name` | `string` | Nome do primeiro contato da instância |
| `instance_contact1_phone` | `string` | Telefone do primeiro contato |
| `instance_contact1_mail` | `string` | E-mail do primeiro contato |
| `instance_contact2_name` | `string` | Nome do segundo contato da instância |
| `instance_contact2_phone` | `string` | Telefone do segundo contato |
| `instance_contact2_mail` | `string` | E-mail do segundo contato |
| `instance_plan_id` | `number` | ID do plano |
| `instance_plan_name` | `string` | Nome do plano |
| `instance_plan_included_agents` | `number` | Agentes incluídos no plano |
| `instance_plan_included_quota` | `number` | Cota de armazenamento incluída no plano, em GB |
| `instance_activation_date` | `date` | Data ativação |
| `instance_deactivation_date` | `date` | Data de desativação |
| `instance_end_of_trial_date` | `date` | Data de término do trial |
| `instance_locked` | `number` | Bloqueada (0/1) |
| `instance_total_chat_agents` | `number` | Total agentes (plano + extras) |
| `instance_extra_chat_agents` | `number` | Agentes de chat extras contratados |
| `instance_extra_supervisors` | `number` | Supervisores extras contratados |
| `instance_extra_wa_queues` | `number` | Filas de WhatsApp extras contratadas |
| `instance_extra_remote_support` | `number` | Sessões de suporte remoto extras contratadas |
| `instance_basic_ai` | `boolean` | IA básica habilitada (pelo plano ou por contratação) |
| `instance_advanced_ai` | `boolean` | IA avançada habilitada (pelo plano ou por contratação) |
| `instance_custom_reports` | `boolean` | Relatórios personalizados habilitados |
| `instance_disable_crm` | `number` | CRM desabilitado |
| `instance_disable_tickets` | `number` | Tickets desabilitados |
| `instance_disable_survey_forms` | `number` | Pesquisas desabilitadas |
| `instance_extra_quotas` | `number` | Cota de armazenamento extra, em GB |
| `instance_used_agents` | `number` | Agentes utilizados |
| `instance_wa_queues` | `number` | Filas de WhatsApp em uso |
| `instance_fb_queues` | `number` | Filas de Facebook em uso |
| `instance_ig_queues` | `number` | Filas de Instagram em uso |
| `instance_gb_queues` | `number` | Filas de Google Business em uso |
| `instance_tg_queues` | `number` | Filas de Telegram em uso |
| `instance_em_queues` | `number` | Filas de e-mail em uso |
| `instance_we_queues` | `number` | Filas de WebChat em uso |
| `instance_db_size` | `number` | Tamanho do banco de dados, em GB |
| `instance_db_used` | `number` | Espaço de banco de dados utilizado, em GB |
| `instance_medium_monthly_cost` | `number` | Custo mensal médio |
| `instance_daily_cost` | `number` | Custo diário |
| `instance_has_pbx` | `number` | A instância tem PABX vinculado (0/1) |
| `instance_pbx_id` | `number` | ID do PABX vinculado (0 quando não houver) |
| `instance_pbx_name` | `string` | Nome do PABX vinculado (vazio quando não houver) |
| `instance_pbx_online` | `number` | PABX vinculado online (0/1) |
| `instance_old_plan_id` | `number` | [evento] ID do plano ANTERIOR — só na automação de troca de plano, e gravável |
| `instance_old_plan_name` | `string` | [evento] Nome do plano ANTERIOR — só na automação de troca de plano, e gravável |
| `instance_old_plan_included_agents` | `number` | [evento] Agentes incluídos no plano ANTERIOR — só na automação de troca de plano, e gravável |
| `instance_old_plan_included_quota` | `number` | [evento] Cota incluída no plano ANTERIOR, em GB — só na automação de troca de plano, e gravável |

---

# Automações: Exemplos Prontos

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-exemplos.html*

**Resumo.** 57 fluxos completos, passo a passo, compilados pelo validador do sistema e com arquivo.ivr para importar.

> **57 exemplos prontos, todos compilados pelo validador do próprio sistema.** Cada exemplo traz o objetivo, a sequência de elementos passo a passo, o texto do fluxo e o resultado esperado — e vem com um arquivo `.ivr` para importar direto na tela **Fluxo de Automação e URA**.

> **Duas formas de usar um exemplo.**
>
> 1. **Importar pela tela (mais rápido):** baixe o arquivo `.ivr` ao lado do título e, em **Fluxo de Automação e URA**, clique em **Importar** e escolha esse arquivo. O fluxo entra pronto, com os elementos ligados.
> 2. **Montar no editor (para aprender):** siga os *passos* do exemplo e escolha cada elemento na paleta pelo nome em português indicado na ficha do elemento (a ficha traz "No editor, escolha:").

> **Sobre o formato dos arquivos.** Cada exemplo tem os dois arquivos: o `.ivr` é o registro do fluxo codificado — o mesmo formato que o botão **Exportar** gera, e o único que o **Importar** aceita; o `.txt` traz o *mesmo* fluxo em *linguagem de fluxo*, que serve para ler, comparar e criar ou atualizar o fluxo por API. Para importar na tela, use o `.ivr`.

> **Antes de publicar:** troque os identificadores didáticos pelos da sua instância — `pipelineId`, `stageId`, `queueId`, `userId`, `assistantId`, `templateId`, `tagId`, `fileId`. Os exemplos usam valores genéricos justamente para poderem ser importados em qualquer ambiente.

## Índice dos exemplos

| Grupo | Exemplo | Elementos usados | Arquivo |
|---|---|---|---|
| Mensagens e conteúdo | Boas-vindas, menu principal e consulta com validação de CPF | message, info, question, options, url, terminate | .ivr ·.txt |
| Mensagens e conteúdo | Pesquisa de satisfação com a nota protegida | message, question, changeMessageVisualGroup, info, terminate | .ivr ·.txt |
| Mensagens e conteúdo | Coleta de endereço com Whatsapp Flow e limpeza do dado sensível | sendTemplate, waitMessage, requestLocation, sendFlow, clearFlowDataFromMessage, message, sendMail, terminate | .ivr ·.txt |
| Mensagens e conteúdo | Comentário no Instagram respondido e convertido em atendimento no direct | replyComment, message, options, shareContact, info, terminate | .ivr ·.txt |
| Mensagens e conteúdo | Cancelar a mensagem programada fora do horário comercial | cancelMessage, businesshoursCheck, info, marker, terminate | .ivr ·.txt |
| Fluxo, lógica e gatilhos | Triagem por horário de funcionamento com protocolo e rodízio de plantão | businesshoursCheck, protocol, marker, message, info, timetable, transfer, terminate | .ivr ·.txt |
| Fluxo, lógica e gatilhos | Resumo do carrinho item a item com laço de repetição | newVar, varCondition, jscode, loop, message, sleep, terminate | .ivr ·.txt |
| Fluxo, lógica e gatilhos | Orçamento com acompanhamento agendado e cancelamento | options, message, scheduleAutomation, waitMessage, cancelSchedule, info, sleep, varCondition, transfer, terminate | .ivr ·.txt |
| Fluxo, lógica e gatilhos | Classificar o cliente com código, variáveis e gatilhos | jscode, newVar, marker, protocol, message, varCondition, removeTrigger, setTriggers, execAutomation, removeAllTriggers, transfer, terminate | .ivr ·.txt |
| Fluxo, lógica e gatilhos | Retorno por ligação: oferta, confirmação e desfecho da chamada | startCall, question, varCondition, message, info, sleep, waitMessage, terminate | .ivr ·.txt |
| Atendimento, fila e bloqueios | Retomar o atendimento em aberto pelo protocolo | searchChat, message, transfer | .ivr ·.txt |
| Atendimento, fila e bloqueios | Abrir um atendimento ativo pelo telefone | message, openChat, terminate | .ivr ·.txt |
| Atendimento, fila e bloqueios | Fila de espera com agente preferencial travado | message, addToWaitingList, userAvailable, varCondition, removeFromWaitingList, lock, transfer, terminate | .ivr ·.txt |
| Atendimento, fila e bloqueios | Blindar o atendimento durante a coleta de dados | message, blockChatManualEnd, blockChatManualTransfer, showSnackNotification, question, unblockChatManualEnd, unblockChatManualTransfer, terminate | .ivr ·.txt |
| Atendimento, fila e bloqueios | Abrir atendimento em fila oficial com template | message, openChatCloud, terminate | .ivr ·.txt |
| Atendimento, fila e bloqueios | Alerta de fila acima do limite para a supervisao | queueChats, varCondition, sendAlert, sendNotification, terminate | .ivr ·.txt |
| Contatos e dados persistentes | Identificar o cliente pelo CPF: atualizar ou cadastrar | question, searchContact, varCondition, editContact, addContact, message, terminate | .ivr ·.txt |
| Contatos e dados persistentes | Reconhecer quem esta falando pelo telefone | searchContact, varCondition, addContact, message, terminate | .ivr ·.txt |
| Contatos e dados persistentes | Enriquecer o cadastro com endereco e etiquetas | searchContact, question, editContact, message, terminate | .ivr ·.txt |
| Contatos e dados persistentes | Preferencia que sobrevive de um atendimento para o outro | searchPersistent, varCondition, addPersistent, question, message, transfer, terminate | .ivr ·.txt |
| Contatos e dados persistentes | Descadastro de campanhas com limpeza da memoria | searchPersistent, varCondition, removePersistent, addPersistent, message, terminate | .ivr ·.txt |
| CRM, oportunidade e carrinho | Detectar interesse, criar oportunidade e mover no funil | options, question, addOpportunity, moveOpportunity, message, terminate | .ivr ·.txt |
| CRM, oportunidade e carrinho | Montar o carrinho e enviar o botao para conferencia | addOrEditProductToOpportunity, message, sendCartButton, terminate | .ivr ·.txt |
| CRM, oportunidade e carrinho | Bloquear o carrinho na conferencia e liberar depois | message, lockOpportunityCart, varCondition, question, unlockOpportunityCart, terminate | .ivr ·.txt |
| CRM, oportunidade e carrinho | Fechar a venda como ganha e reabrir em caso de arrependimento | searchOpportunity, options, winOpportunity, loseOpportunity, reopenOpportunity, message, terminate | .ivr ·.txt |
| CRM, oportunidade e carrinho | Sincronizar o carrinho inteiro a partir de um JSON de ERP | request, varCondition, replaceOpportunityCart, editOpportunity, message, terminate | .ivr ·.txt |
| CRM, oportunidade e carrinho | Baixa e devolucao de estoque ligadas ao pedido | request, varCondition, message, options, removeProductFromOpportunity, addOrEditProductToOpportunity, clearProductListOfOpportunity, terminate | .ivr ·.txt |
| CRM, oportunidade e carrinho | Congelar, anexar contrato, limpar tarefas e transferir a oportunidade | freezeOpportunity, message, cloneOpportunity, clearOpportunityTasks, insertFileOpportunity, transferOpportunity, unfreezeOpportunity, terminate | .ivr ·.txt |
| CRM, oportunidade e carrinho | Guardas do funil: cancelar movimentacao e ganho indevidos | varCondition, cancelOpportunityMove, cancelOpportunityWin, message, terminate | .ivr ·.txt |
| Catálogo, pedidos e estoque | Vitrine em carrossel e consulta de produto por codigo interno | options, sendProductMessage, getProductDetails, question, varCondition, message, terminate | .ivr ·.txt |
| Catálogo, pedidos e estoque | Enviar pedido com Pix e atualizar o status | question, sendOrder, updateOrderStatus, message, terminate | .ivr ·.txt |
| Catálogo, pedidos e estoque | Baixa de estoque ao fechar o pedido da oportunidade | message, decrementProductStock, varCondition, updateOrderStatus, terminate | .ivr ·.txt |
| Catálogo, pedidos e estoque | Devolucao ao estoque em cancelamento de item avulso | question, getProductDetails, incrementProductStock, updateOrderStatus, message, terminate | .ivr ·.txt |
| Tickets (mesa de ajuda) | Abertura automatica de ticket pelo chat com vinculo do contato | message, question, addTicket, linkContactTicket, addTagTicket, assignTicket, terminate | .ivr ·.txt |
| Tickets (mesa de ajuda) | Escalonamento por SLA com prioridade, status e comentario interno | searchTicket, varCondition, editTicket, changeStatusTicket, addCommentTicket, escalateTicket, assignTicket, addTicket, message, terminate | .ivr ·.txt |
| Tickets (mesa de ajuda) | Resolucao com comentario externo disparando evento | searchTicket, varCondition, addCommentTicket, resolveTicket, message, terminate | .ivr ·.txt |
| Tickets (mesa de ajuda) | Aguardar cliente, reabrir e corrigir vinculo do ticket | contactClientTicket, reopenTicket, changeStageTicket, changeStatusTicket, unlinkContactTicket, message, terminate | .ivr ·.txt |
| IA e assistentes | Entregar o atendimento ao assistente de IA | message, aiAssistant, terminate | .ivr ·.txt |
| IA e assistentes | Assistente de IA devolve o atendimento ao humano | aiAssistant, aiStopAssistant, aiStopMessage, message, transfer | .ivr ·.txt |
| IA e assistentes | Solicitacao unica a um assistente especialista | aiAssistantSingleRequest, message, terminate | .ivr ·.txt |
| IA e assistentes | Adicionar contexto e provocar o assistente | aiAddContextToAssistant, aiProvokeAssistant | .ivr ·.txt |
| IA e assistentes | Ler o documento ou a imagem do cliente com IA | aiProcessFile, varCondition, message, terminate | .ivr ·.txt |
| IA e assistentes | Fechamento: audio com IA, documento e auditoria | aiTts, message, generateDocumentFromTemplate, aiDefineAssistantResult, pmScreenshot, pmVideoCapture, terminate | .ivr ·.txt |
| Telefonia (URA telefônica) | Menu de voz com audio e leitura do teclado (URA telefonica) | callPlayAudio, callWaitClientReply, varCondition, callTransfer, callTerminate | .ivr ·.txt |
| Telefonia (URA telefônica) | Desviar conforme a tecla e enviar DTMF ao PABX de destino (URA telefonica) | callPlayAudio, callWaitClientReply, sentDTMF, callTransfer, callTerminate | .ivr ·.txt |
| Telefonia (URA telefônica) | Encerrar a chamada com hangup (URA telefonica) | callPlayAudio, callTerminate | .ivr ·.txt |
| Pesquisas, formulários e WebChat | Pesquisa de satisfacao na despedida do atendimento | sendSurveyFormMessage, message, terminate | .ivr ·.txt |
| Pesquisas, formulários e WebChat | Link publico de pesquisa, submissao e perguntas ocultas | generateSurveyFormLink, submitSurveyFormResponse, editSurveyFormResponse, message, terminate | .ivr ·.txt |
| Pesquisas, formulários e WebChat | Formulario personalizado e fluxo de formularios multi-etapas | sendForm, sendFormFlow, showForm, showFormSync, message, terminate | .ivr ·.txt |
| Pesquisas, formulários e WebChat | Cartao de informacao exibido e depois removido | addInformationCard, sendInformationCard, addInformationCardToMessage, removeInformationCardFromMessage, removeInformationCard, showInformationDialog, | .ivr ·.txt |
| Pesquisas, formulários e WebChat | WebChat V2: notificacoes push, migracao e confirmacao do atendente | requestPushPermission, generateWebchatMigrationLink, showConfirmationDialogSync, message, terminate | .ivr ·.txt |
| Integrações, webhooks e extensões | Consultar uma API externa, decidir pelo status e avisar a extensao | request, varCondition, publishToExtension, message, terminate | .ivr ·.txt |
| Integrações, webhooks e extensões | Responder a um webhook com JSON e gerar QR Code de um link | webhookReply, generateQrCode, message, terminate | .ivr ·.txt |
| Tarefas, instâncias e administração | Tarefa de acompanhamento ao final do atendimento e alerta a supervisao | createTask, message, terminate | .ivr ·.txt |
| Tarefas, instâncias e administração | Concluir a tarefa de acompanhamento | markTaskAsDone, message, terminate | .ivr ·.txt |
| Tarefas, instâncias e administração | Provisionar instancia de um cliente (somente instancia de revenda) | createInstance, updateInstance, editInstanceContactDetails, message, terminate | .ivr ·.txt |
| Tarefas, instâncias e administração | Manutencao de instancias (somente instancia de revenda) | searchInstance, blockInstance, restartInstance, restartInstanceContainer, unblockInstance, markInstanceForExclusion, reactivateInstance, terminate | .ivr ·.txt |

## Mensagens e conteúdo

5 exemplo(s) · ver as fichas dos elementos deste grupo

### 1. Boas-vindas, menu principal e consulta com validação de CPF compilado

Receber o cliente no primeiro contato, oferecer as opções da central em um menu tocável e só pedir o CPF quando ele escolhe consultar um pedido.

**Elementos usados:** `message` · `info` · `question` · `options` · `url` · `terminate`

1. **`message`** — cumprimenta o cliente pelo nome e avisa que ele falou com a central de atendimento.
2. **`info`** — grava uma nota interna (só o atendente vê) dizendo que o cliente está sendo triado pelo menu.
3. **`options`** — apresenta o menu com três caminhos (consultar pedido, segunda via e falar com atendente) e um else para a escolha que não existe.
4. **`question`** — no caminho do pedido, pede o CPF do titular e valida o formato antes de seguir; se vier inválido, usa o texto de validateError.
5. **`message`** — confirma o CPF recebido e mostra o protocolo do atendimento.
6. **`url`** — no caminho da segunda via, envia um botão de ação com o link do boleto montado com o telefone do cliente.
7. **`terminate`** — fecha cada caminho com o motivo correspondente.

```
boas_vindas: message text="Olá, {{chat_client_name}}! Você está falando com a Central de Atendimento."
nota_triagem: info text="Triagem automática pelo menu principal. O cliente ainda não escolheu uma opção."
menu_principal: options text="Escolha uma opção para eu te ajudar mais rápido:" type=0 {
  case pedido text="Consultar um pedido" {
    pede_cpf: question varName="cpf_cliente" text="Informe o CPF do titular do pedido, apenas os números." validate=1 validateError="CPF inválido. Envie os 11 números, sem pontos nem traços."
    cpf_recebido: message text="Obrigado! Com o CPF {{cpf_cliente}} eu localizo o pedido e sigo com a consulta."
    aviso_protocolo: message text="Guardei este atendimento no protocolo {{chat_protocol}}."
    fim_pedido: terminate reason="Consulta de pedido iniciada"
  }
  case boleto text="Segunda via de boleto" {
    link_boleto: url text="Toque no botão abaixo para abrir a segunda via:" btnText="Abrir segunda via" data="https://financeiro.exemplo.com.br/boleto/{{chat_client_number}}"
    aviso_boleto: message text="Se o botão não abrir, responda esta conversa que um atendente gera o boleto para você."
    fim_boleto: terminate reason="Segunda via enviada ao cliente"
  }
  case humano text="Falar com um atendente" {
    aviso_fila: message text="Combinado! Estou te colocando na fila de atendimento humano agora."
    fim_humano: terminate reason="Cliente pediu atendimento humano"
  }
  else {
    nao_entendi: message text="Não entendi a opção. Sem problema: vou te encaminhar para um atendente para não te deixar esperando."
    fim_invalido: terminate reason="Opção inválida no menu principal"
  }
}
```

> **Resultado:** O cliente vê a saudação, toca em uma opção e recebe a confirmação (com o link do boleto ou o pedido de CPF validado); cada caminho encerra o atendimento com um motivo registrado.

Arquivo para importar (`.ivr`): `automacoes-mensagens-01-boas-vindas-menu-principal-e-consulta-com-validacao-de-cpf.ivr` · texto do fluxo (`.txt`): `automacoes-mensagens-01-boas-vindas-menu-principal-e-consulta-com-validacao-de-cpf.txt`

### 2. Pesquisa de satisfação com a nota protegida compilado

Colher a nota do cliente no fim do atendimento e esconder a resposta dele dos atendentes comuns, deixando-a visível só para supervisores.

**Elementos usados:** `message` · `question` · `changeMessageVisualGroup` · `info` · `terminate`

1. **`message`** — avisa que o atendimento está terminando e que vem uma pergunta rápida.
2. **`question`** — pergunta a nota de 0 a 10 e guarda a resposta na variável nota_atendimento, esperando a resposta do cliente.
3. **`changeMessageVisualGroup`** — move a mensagem mais recente ({{message_id}}) para o grupo de visualização 1, restringindo quem pode vê-la.
4. **`info`** — deixa a nota registrada como informação interna para quem pode ver a mensagem.
5. **`terminate`** — encerra o atendimento com o motivo pesquisa respondida.

```
abre_pesquisa: message text="Antes de encerrar, quero saber como foi este atendimento."
pede_nota: question varName="nota_atendimento" text="De 0 a 10, que nota você dá para o atendimento de hoje? Responda apenas com o número."
protege_nota: changeMessageVisualGroup messageId="{{message_id}}" visualGroupId="1"
nota_interna: info text="Nota informada pelo cliente: {{nota_atendimento}}. A mensagem com a resposta foi movida para o grupo de visualização 1: supervisores e administradores continuam vendo, atendentes comuns não."
agradece_nota: message text="Obrigado pela avaliação, {{chat_client_name}}! Sua nota {{nota_atendimento}} foi registrada e vai nos ajudar a melhorar."
fim_pesquisa: terminate reason="Pesquisa de satisfação respondida"
```

> **Resultado:** O cliente responde uma única pergunta e recebe o agradecimento; o atendente comum não vê a nota na conversa, mas o supervisor e o administrador continuam vendo.

Arquivo para importar (`.ivr`): `automacoes-mensagens-02-pesquisa-de-satisfacao-com-a-nota-protegida.ivr` · texto do fluxo (`.txt`): `automacoes-mensagens-02-pesquisa-de-satisfacao-com-a-nota-protegida.txt`

### 3. Coleta de endereço com Whatsapp Flow e limpeza do dado sensível compilado

Pedir o endereço de entrega em um formulário nativo do WhatsApp, usar a localização compartilhada como conferência e apagar o conteúdo do Flow logo depois.

**Elementos usados:** `sendTemplate` · `waitMessage` · `requestLocation` · `sendFlow` · `clearFlowDataFromMessage` · `message` · `sendMail` · `terminate`

1. **`sendTemplate`** — abre a conversa com um template pré-aprovado (exemplo para fila WA Cloud API).
2. **`waitMessage`** — espera o cliente mandar a primeira mensagem antes de pedir dados.
3. **`requestLocation`** — envia o pedido de localização para conferir a região da entrega.
4. **`sendFlow`** — manda o Whatsapp Flow de endereço, com cabeçalho, corpo, rodapé e o texto do botão.
5. **`clearFlowDataFromMessage`** — limpa a resposta do Flow da última mensagem recebida, inclusive no banco de dados.
6. **`message`** — confirma o recebimento dos dados e avisa que o frete será calculado.
7. **`sendMail`** — envia o e-mail de confirmação de endereço usando o modelo cadastrado.
8. **`terminate`** — encerra o atendimento com o motivo endereço coletado.

```
abre_confirmacao: sendTemplate templateId=0
aguarda_cliente: waitMessage
pede_localizacao: requestLocation text="Para calcular o frete, toque em Anexar e compartilhe sua localização."
form_endereco: sendFlow flowId="flow-endereco-entrega" initialScreenId="ENDERECO_ENTREGA" headerText="Dados de entrega" bodyText="Confirme o endereço de entrega do pedido {{chat_protocol}}." footerText="Leva menos de um minuto." btnText="Preencher endereço"
limpa_dados_flow: clearFlowDataFromMessage
confirma_recebimento: message text="Prontinho, {{chat_client_name}}! Recebemos seus dados com segurança e o frete já vai ser calculado."
confirma_por_email: sendMail mailQueueId="fila-email-transacional" modelId="modelo-endereco-confirmado" mails="{{chat_client_email}}"
fim_endereco: terminate reason="Endereço coletado pelo Whatsapp Flow"
```

> **Resultado:** O cliente preenche o endereço dentro do WhatsApp, recebe a confirmação no chat e o e-mail; os dados do formulário deixam de ficar guardados na conversa.

Arquivo para importar (`.ivr`): `automacoes-mensagens-03-coleta-de-endereco-com-whatsapp-flow-e-limpeza-do-dado-sensi.ivr` · texto do fluxo (`.txt`): `automacoes-mensagens-03-coleta-de-endereco-com-whatsapp-flow-e-limpeza-do-dado-sensi.txt`

### 4. Comentário no Instagram respondido e convertido em atendimento no direct compilado

Responder o comentário na publicação, chamar o cliente no direct e oferecer um menu com o contato do consultor para quem quer falar de planos.

**Elementos usados:** `replyComment` · `message` · `options` · `shareContact` · `info` · `terminate`

1. **`replyComment`** — responde publicamente o comentário recebido na publicação (exemplo para fila IG).
2. **`message`** — continua a conversa no direct, já com o nome do contato.
3. **`options`** — mostra o menu com preços, suporte técnico e um else para quem escreve outro assunto; erra duas vezes e reapresenta com errorRetryMessage.
4. **`shareContact`** — no caminho de preços, compartilha o cartão de contato do consultor da região.
5. **`info`** — registra, no caminho sem escolha, que o comentário virou atendimento no direct.
6. **`terminate`** — fecha cada caminho com o motivo do encerramento.

```
responde_comentario: replyComment text="Oi, {{contact_name}}! Trouxe a conversa para o direct para te ajudar por lá."
boas_vindas_direct: message text="Vi seu comentário na publicação e vim falar com você por aqui. Como posso ajudar?"
menu_direct: options text="Me diga sobre o que você quer falar:" type=0 errorRetryCount=2 errorRetryMessage="Não entendi. Por favor, toque em uma das opções acima." {
  case precos text="Preços e planos" {
    resumo_precos: message text="Nossos planos incluem implantação assistida e suporte em horário comercial. Vou te passar o contato do consultor."
    contato_consultor: shareContact contactId="consultor-regiao-sul"
    orienta_contato: message text="Salve o contato acima: ele é o consultor responsável pela sua região e fala com você pelo WhatsApp."
    fim_precos: terminate reason="Comentário do Instagram atendido - planos"
  }
  case suporte text="Suporte técnico" {
    encaminha_suporte: message text="Certo! Vou te encaminhar para o time de suporte técnico, que responde em horário comercial."
    fim_suporte: terminate reason="Comentário do Instagram atendido - suporte"
  }
  else {
    outro_assunto: message text="Sem problema! Escreva aqui o que você precisa que eu sigo com você."
    nota_comentario: info text="Comentário do Instagram respondido e convertido em atendimento no direct; o cliente não escolheu uma opção do menu."
    fim_outros: terminate reason="Comentário do Instagram atendido - outros assuntos"
  }
}
```

> **Resultado:** Quem comentou recebe uma resposta pública e é atendido no direct; quem quer falar de planos sai da conversa com o contato do consultor salvo no aparelho.

Arquivo para importar (`.ivr`): `automacoes-mensagens-04-comentario-no-instagram-respondido-e-convertido-em-atendimen.ivr` · texto do fluxo (`.txt`): `automacoes-mensagens-04-comentario-no-instagram-respondido-e-convertido-em-atendimen.txt`

### 5. Cancelar a mensagem programada fora do horário comercial compilado

Impedir que uma mensagem programada chegue ao cliente fora do horário de funcionamento, cancelando o envio e deixando o registro para o próximo dia útil.

**Elementos usados:** `cancelMessage` · `businesshoursCheck` · `info` · `marker` · `terminate`

1. **`businesshoursCheck`** — consulta a configuração de horário de funcionamento: dentro do horário o fluxo segue no caminho aberto, fora dele cai no bloco closed.
2. **`cancelMessage`** — no caminho fechado, interrompe o envio da mensagem programada.
3. **`info`** — explica no atendimento por que o envio foi interrompido e quando ele será retomado.
4. **`marker`** — no caminho aberto, etiqueta o atendimento para o controle de envios.
5. **`terminate`** — encerra os dois caminhos, cada um com o seu motivo.

```
checa_envio: businesshoursCheck configId="horario_comercial" {
  closed {
    cancela_envio: cancelMessage
    registra_cancelamento: info text="Envio cancelado: o cliente está fora do horário comercial e a mensagem programada só será retomada no próximo período de atendimento."
    fim_cancelado: terminate reason="Mensagem programada cancelada fora do horário"
  }
}
libera_envio: info text="Dentro do horário de funcionamento: a mensagem programada seguiu normalmente para o cliente."
etiqueta_envio: marker markerId="etiqueta-envio-controlado"
fim_liberado: terminate reason="Mensagem programada liberada"
```

> **Resultado:** O cliente só recebe a mensagem em horário comercial; fora dele o envio é cancelado e fica registrado no atendimento com etiqueta e motivo do encerramento.

Arquivo para importar (`.ivr`): `automacoes-mensagens-05-cancelar-a-mensagem-programada-fora-do-horario-comercial.ivr` · texto do fluxo (`.txt`): `automacoes-mensagens-05-cancelar-a-mensagem-programada-fora-do-horario-comercial.txt`

## Fluxo, lógica e gatilhos

5 exemplo(s) · ver as fichas dos elementos deste grupo

### 1. Triagem por horário de funcionamento com protocolo e rodízio de plantão compilado

Separar quem chega dentro e fora do horário de funcionamento, registrar o protocolo e a etiqueta do atendimento e encaminhar por dia e hora (domingo, plantão noturno ou fila normal).

**Elementos usados:** `businesshoursCheck` · `protocol` · `marker` · `message` · `info` · `timetable` · `transfer` · `terminate`

1. **`businesshoursCheck`** — testa o momento atual contra a configuração horario_comercial: dentro do horário segue na queda para a saudação, fora dele cai no bloco closed, que avisa o cliente, registra a informação interna e encerra.
2. **`message`** — cumprimenta o cliente pelo nome quando o atendimento está dentro do horário.
3. **`protocol`** — gera o protocolo automático do atendimento.
4. **`marker`** — aplica a etiqueta de triagem no atendimento.
5. **`info`** — registra na conversa que o cliente chegou fora do horário comercial.
6. **`timetable`** — decide pelo dia e pela hora: domingo inteiro, dias úteis das 18h às 23h59 no plantão e o restante no else.
7. **`transfer`** — encaminha o atendimento para a URA de plantão (destinationType=2) ou para a distribuição normal da fila (destinationType=0).
8. **`terminate`** — encerra o caminho de domingo e o caminho fora do horário, cada um com o seu motivo.

```
checa_expediente: businesshoursCheck configId="horario_comercial" {
  closed {
    fora_aviso: message text="No momento estamos fora do horário de atendimento. Funcionamos de segunda a sexta, das 8h às 18h."
    fora_registro: info text="Cliente chegou fora do horário comercial. Aviso automático enviado e atendimento encerrado sem agente."
    fora_fim: terminate reason="Fora do horário de atendimento"
  }
}
saudacao: message text="Olá, {{chat_client_name}}! Estamos em horário de atendimento e você já vai ser atendido."
cria_protocolo: protocol type=0
etiqueta_triagem: marker markerId="etiqueta-triagem"
avisa_protocolo: message text="Seu atendimento está registrado no protocolo {{chat_protocol}}."
rodizio_plantao: timetable {
  case domingo type=0 weekDayBegin=0 weekDayEnd=0 hourBegin=0 minuteBegin=0 hourEnd=23 minuteEnd=59 {
    aviso_domingo: message text="Aos domingos atendemos apenas por mensagem, sem atendente de plantão."
    protocolo_domingo: protocol type=0
    fim_domingo: terminate reason="Atendimento de domingo"
  }
  case plantao_noturno type=0 weekDayBegin=1 weekDayEnd=5 hourBegin=18 minuteBegin=0 hourEnd=23 minuteEnd=59 {
    vai_plantao: transfer destinationType=2 destinationId="ura-plantao"
  }
  else {
    distribui_fila: transfer destinationType=0
  }
}
```

> **Resultado:** Quem escreve dentro do horário ganha protocolo e etiqueta e vai para a fila ou para o plantão conforme o dia e a hora; quem escreve fora do horário recebe o aviso e o atendimento é encerrado com o motivo registrado.

Arquivo para importar (`.ivr`): `automacoes-fluxo-logica-01-triagem-por-horario-de-funcionamento-com-protocolo-e-rodizio.ivr` · texto do fluxo (`.txt`): `automacoes-fluxo-logica-01-triagem-por-horario-de-funcionamento-com-protocolo-e-rodizio.txt`

### 2. Resumo do carrinho item a item com laço de repetição compilado

Percorrer as linhas do carrinho sincronizado com um laço, enviando uma mensagem por item com uma pequena pausa entre elas, e fechar com o total.

**Elementos usados:** `newVar` · `varCondition` · `jscode` · `loop` · `message` · `sleep` · `terminate`

1. **`newVar`** — cria a variável resumo_carrinho já vazia, para ser preenchida mais adiante no fluxo.
2. **`varCondition`** — compara a quantidade de itens do carrinho com 1: o ramo carrinho_vazio avisa e encerra, o else segue com o resumo.
3. **`jscode`** — monta o texto de abertura do resumo com a contagem de itens do carrinho.
4. **`loop`** — percorre a lista do carrinho: a cada volta, o item cai em item e a posição em posicao; o corpo devolve o fluxo ao laço e a volta seguinte começa.
5. **`message`** — mostra a linha do item atual (posição, produto, quantidade e valor) e depois o total do carrinho.
6. **`sleep`** — espera um segundo entre uma linha e outra do carrinho, para as mensagens não chegarem todas de uma vez.
7. **`terminate`** — encerra o atendimento depois do resumo (ou avisa o carrinho vazio).

```
comeca_resumo: newVar variableName="resumo_carrinho" value=""
confere_carrinho: varCondition value="{{chat_cart_items_count}}" {
  case carrinho_vazio conditionOperator="<" conditionValue="1" {
    sem_itens: message text="Seu carrinho está vazio no momento, {{chat_client_name}}. Quer ver as novidades da loja?"
    fim_sem_itens: terminate reason="Carrinho vazio"
  }
  else {
    cabecalho: message text="Confira o que já está no seu carrinho:"
    prepara_titulo: jscode code="vars[\"resumo_carrinho\"] = \"Carrinho com \" + vars[\"chat_cart_items_count\"] + \" itens\""
    laco_itens: loop mode="forEach" list="{{chat_cart_lines}}" itemVar="item" indexVar="posicao" {
      body {
        mostra_item: message text="{{posicao}}. {{item.product_name}} - quantidade {{item.product_quantity}} - valor unitário {{item.product_value}}"
        pausa_envio: sleep time=1 -> laco_itens
      }
    }
    mostra_total: message text="{{resumo_carrinho}}. Total: {{chat_cart_total}}."
    fim_com_itens: terminate reason="Resumo do carrinho enviado"
  }
}
```

> **Resultado:** O cliente recebe uma lista organizada, com um item por mensagem e o total no fim; com o carrinho vazio, recebe o aviso e o atendimento encerra.

Arquivo para importar (`.ivr`): `automacoes-fluxo-logica-02-resumo-do-carrinho-item-a-item-com-laco-de-repeticao.ivr` · texto do fluxo (`.txt`): `automacoes-fluxo-logica-02-resumo-do-carrinho-item-a-item-com-laco-de-repeticao.txt`

### 3. Orçamento com acompanhamento agendado e cancelamento compilado

Perguntar quando o cliente quer receber o orçamento, agendar a execução de uma automação de retorno e cancelar esse agendamento se o cliente responder antes.

**Elementos usados:** `options` · `message` · `scheduleAutomation` · `waitMessage` · `cancelSchedule` · `info` · `sleep` · `varCondition` · `transfer` · `terminate`

1. **`options`** — pergunta se o cliente quer o orçamento agora ou amanhã e tenta de novo (duas vezes) quando não entende a resposta.
2. **`message`** — confirma a escolha do cliente e explica o que vai acontecer em cada caminho.
3. **`scheduleAutomation`** — agenda a automação de orçamento para 10 minutos depois (ou a de acompanhamento para 24 horas) e guarda o id do agendamento em uma variável.
4. **`waitMessage`** — para o fluxo até o cliente enviar uma nova mensagem.
5. **`cancelSchedule`** — cancela o agendamento pendente pelo id guardado, porque o cliente respondeu antes.
6. **`info`** — registra no atendimento o id do agendamento criado.
7. **`sleep`** — dá uma pequena pausa antes de encerrar o caminho do amanhã, para o cliente ler a confirmação.
8. **`varCondition`** — no caminho sem escolha, verifica se a fila do atendimento comercial cuida do assunto (operador in) para encaminhar via transfer; senão encerra.
9. **`transfer`** — encaminha para a distribuição normal da fila no caminho de fallback.
10. **`terminate`** — encerra os caminhos do agora, do amanhã e da falta de escolha.

```
pergunta_quando: options text="Posso te mandar o orçamento agora ou prefere que eu retome amanhã?" type=0 errorRetryCount=2 errorRetryMessage="Não entendi. Toque em uma das opções acima, por favor." {
  case agora text="Quero agora" {
    manda_agora: message text="Perfeito! Estou montando o orçamento e te envio por aqui em instantes."
    agenda_retorno: scheduleAutomation automationId="automacao-orcamento" delaySeconds="600" resultVariableName="agendamento_orcamento"
    aguarda_cliente: waitMessage
    cancela_retorno: cancelSchedule scheduleId="{{agendamento_orcamento}}"
    cliente_respondeu: message text="Recebi sua mensagem, {{chat_client_name}}! O acompanhamento automático foi cancelado e eu sigo com você por aqui."
    fim_agora: terminate reason="Cliente respondeu antes do retorno programado"
  }
  case amanha text="Prefiro amanhã" {
    combinado: message text="Combinado! Vou retomar este assunto amanhã pela manhã por aqui mesmo."
    agenda_manha: scheduleAutomation automationId="automacao-followup" delaySeconds="86400" resultVariableName="agendamento_followup"
    registro_agenda: info text="Retorno agendado para daqui a 24 horas. Id do agendamento: {{agendamento_followup}}."
    respira: sleep time=2
    fim_amanha: terminate reason="Retorno agendado pelo cliente"
  }
  else {
    sem_escolha: varCondition value="{{chat_fila}}" {
      case fila_comercial conditionOperator="in" conditionValue="Comercial" {
        encaminha_fila: transfer destinationType=0
      }
      else {
        sem_encaminhamento: message text="Vou encerrar por aqui, mas você pode escrever de novo a qualquer momento."
        fim_sem_escolha: terminate reason="Cliente não escolheu uma opção"
      }
    }
  }
}
```

> **Resultado:** O cliente escolhe quando quer o orçamento; ou o retorno automático fica agendado, ou é cancelado porque ele respondeu antes, e o atendimento encerra com o motivo certo.

Arquivo para importar (`.ivr`): `automacoes-fluxo-logica-03-orcamento-com-acompanhamento-agendado-e-cancelamento.ivr` · texto do fluxo (`.txt`): `automacoes-fluxo-logica-03-orcamento-com-acompanhamento-agendado-e-cancelamento.txt`

### 4. Classificar o cliente com código, variáveis e gatilhos compilado

Descobrir no início do atendimento se o cliente já é cadastrado, gravar a fila de destino em uma variável e usar gatilhos para que a automação pare de se repetir em quem já foi classificado.

**Elementos usados:** `jscode` · `newVar` · `marker` · `protocol` · `message` · `varCondition` · `removeTrigger` · `setTriggers` · `execAutomation` · `removeAllTriggers` · `transfer` · `terminate`

1. **`jscode`** — roda um trecho de JavaScript que olha o documento do contato e grava cadastrado ou novo na variável tipo_cliente.
2. **`newVar`** — grava o nome da fila de destino na variável fila_destino, escolhendo entre Clientes e Novos atendimentos.
3. **`marker`** — etiqueta o atendimento para a triagem visual na fila.
4. **`protocol`** — gera o protocolo automático do atendimento antes de qualquer desvio.
5. **`message`** — informa o protocolo ao cliente.
6. **`varCondition`** — usa um ramo de operador (=) para o cliente cadastrado e um ramo de expressão (!contact_document) para o cliente novo, deixando o else para os casos que não casarem.
7. **`removeTrigger`** — no caminho do cadastrado, remove o gatilho que provocou a execução, para a automação não se repetir na mesma mensagem.
8. **`setTriggers`** — aplica o conjunto de gatilhos do atendimento já classificado.
9. **`removeAllTriggers`** — no caminho do cliente novo, limpa todos os gatilhos do atendimento antes de encaminhar.
10. **`execAutomation`** — dispara a automação que sincroniza os dados do cliente no CRM antes do encaminhamento.
11. **`transfer`** — encaminha para a fila de clientes (distribuição normal) ou para a URA de cadastro (destinationType=2).
12. **`terminate`** — encerra o caminho de quem não entrou em nenhuma classificação.

```
identifica_tipo: jscode code="vars[\"tipo_cliente\"] = vars[\"contact_document\"] ? \"cadastrado\" : \"novo\""
define_fila: newVar variableName="fila_destino" value="{{tipo_cliente == \"cadastrado\" ? \"Clientes\" : \"Novos atendimentos\"}}"
etiqueta_cadastro: marker markerId="etiqueta-triagem"
cria_protocolo: protocol type=0
avisa_protocolo: message text="Atendimento registrado no protocolo {{chat_protocol}}."
decide_caminho: varCondition value="{{tipo_cliente}}" {
  case cadastrado conditionOperator="=" conditionValue="cadastrado" {
    tira_gatilho: removeTrigger
    aplica_gatilhos: setTriggers triggerSetId=0
    sincroniza_crm: execAutomation automationId="automacao-crm"
    avisa_fila: message text="Cadastro localizado. Vou te encaminhar para a fila {{fila_destino}}."
    encaminha_cadastrado: transfer destinationType=0
  }
  case novo_contato conditionOperator="expression" conditionValue="!contact_document" {
    limpa_gatilhos: removeAllTriggers
    acolhe_novo: message text="Não encontrei seu cadastro por aqui. Vou te encaminhar para o time de novos clientes para agilizarmos."
    encaminha_novo: transfer destinationType=2 destinationId="ura-cadastro"
  }
  else {
    sem_classificacao: message text="Vou encaminhar seu atendimento para a equipe responsável."
    fim_sem_classificacao: terminate reason="Sem classificação automática"
  }
}
```

> **Resultado:** O cliente cadastrado cai na fila certa com a etiqueta e o protocolo e sem a automação repetindo o trabalho; o cliente novo vai para a URA de cadastro; o resto é encerrado com o motivo registrado.

Arquivo para importar (`.ivr`): `automacoes-fluxo-logica-04-classificar-o-cliente-com-codigo-variaveis-e-gatilhos.ivr` · texto do fluxo (`.txt`): `automacoes-fluxo-logica-04-classificar-o-cliente-com-codigo-variaveis-e-gatilhos.txt`

### 5. Retorno por ligação: oferta, confirmação e desfecho da chamada compilado

Oferecer um retorno por telefone num fluxo por mensagem e tratar o que acontece depois da chamada (que é disparada pelo elemento de discagem e devolve o desfecho numa automação de fim de ligação).

**Elementos usados:** `startCall` · `question` · `varCondition` · `message` · `info` · `sleep` · `waitMessage` · `terminate`

1. **`startCall`** — é o elemento de voz que disca para o telefone do atendimento; o exemplo usa o pedido por mensagem e, na automação de voz, o startCall aponta no campo endAutomationId a automação de fim de ligação que trata o desfecho (atendeu, não atendeu, ocupado) — aqui ele é citado como o passo que faz a ponte entre a conversa e a chamada.
2. **`message`** — oferece o retorno por telefone antes de pedir qualquer dado.
3. **`question`** — pergunta se o cliente quer receber a ligação e guarda o SIM ou NAO na variável quer_ligacao.
4. **`varCondition`** — compara a resposta em maiúsculas (filtro toUpperCase) procurando o texto SIM no ramo decide_retorno.
5. **`info`** — registra internamente que o cliente aceitou o retorno por telefone.
6. **`sleep`** — espera dois segundos antes de seguir, para o cliente ler a confirmação.
7. **`waitMessage`** — para o fluxo até o cliente escrever de novo, o que acontece quando a ligação termina.
8. **`terminate`** — encerra o atendimento nos dois caminhos, com o motivo da escolha do cliente.

```
oferece_ligacao: message text="Se preferir, eu peço para te ligarmos e resolvemos por telefone."
confirma_ligacao: question varName="quer_ligacao" text="Responda SIM para receber a ligação ou NAO para continuar por mensagem."
decide_retorno: varCondition value="{{quer_ligacao | toUpperCase}}" {
  case aceita conditionOperator="in" conditionValue="SIM" {
    confirma_retorno: message text="Combinado! Registrei o pedido de ligação para o número {{chat_client_number}}."
    registra_pedido: info text="Cliente aceitou o retorno por telefone. O pedido fica registrado para a discagem pela automação de voz."
    pausa: sleep time=2
    aguarda_cliente: waitMessage
    apos_ligacao: message text="Se a ligação não completou, escreva aqui que eu sigo com você por mensagem."
    fim_retorno: terminate reason="Retorno por telefone solicitado"
  }
  else {
    continua_chat: message text="Sem problema! Seguimos por aqui. Escreva o que você precisa que eu te ajudo."
    fim_chat: terminate reason="Cliente preferiu continuar por mensagem"
  }
}
```

> **Resultado:** O cliente que aceita recebe a confirmação e tem o pedido de ligação registrado; quem prefere continuar escrevendo segue no chat. Nos dois casos o atendimento encerra com o motivo registrado.

Arquivo para importar (`.ivr`): `automacoes-fluxo-logica-05-retorno-por-ligacao-oferta-confirmacao-e-desfecho-da-chamada.ivr` · texto do fluxo (`.txt`): `automacoes-fluxo-logica-05-retorno-por-ligacao-oferta-confirmacao-e-desfecho-da-chamada.txt`

## Atendimento, fila e bloqueios

6 exemplo(s) · ver as fichas dos elementos deste grupo

### 1. Retomar o atendimento em aberto pelo protocolo compilado

Quando o cliente volta a falar, localizar o atendimento que ja esta aberto pelo protocolo e devolve-lo a fila do proprio atendimento.

**Elementos usados:** `searchChat` · `message` · `transfer`

1. **`searchChat`** — procura um atendimento em aberto pelo campo protocol e o associa ao fluxo corrente; se o fluxo ja tem atendimento associado, o elemento e ignorado.
2. **`message`** — avisa o cliente que o atendimento {{chat_protocol}} foi localizado e que a conversa vai continuar de onde parou.
3. **`transfer`** — com destinationType=0 devolve o atendimento para a fila, na distribuicao automatica (o filtro da fila vale se existir); o fluxo termina aqui.

```
localiza: searchChat searchField="protocol" searchValue="{{chat_protocol}}"
aviso: message text="Encontrei seu atendimento de protocolo {{chat_protocol}}. Vou continuar do ponto onde paramos."
volta_fila: transfer destinationType=0 -> end
```

> **Resultado:** O cliente ve a mensagem de retomada e o atendimento volta para a fila para ser distribuido a um agente.

Arquivo para importar (`.ivr`): `automacoes-atendimento-01-retomar-o-atendimento-em-aberto-pelo-protocolo.ivr` · texto do fluxo (`.txt`): `automacoes-atendimento-01-retomar-o-atendimento-em-aberto-pelo-protocolo.txt`

### 2. Abrir um atendimento ativo pelo telefone compilado

Criar um atendimento novo a partir do numero informado e deixar o cliente aguardando um agente dentro da propria fila do fluxo.

**Elementos usados:** `message` · `openChat` · `terminate`

1. **`message`** — sauda o cliente e avisa que o atendimento sera aberto.
2. **`openChat`** — abre um atendimento com countryCode=BR e o telefone {{chat_client_number}}; sem queueId nem resultVariableName, o atendimento aberto fica associado ao fluxo. Em fila Telegram o numero precisa ter conta no Telegram (senao nada e aberto, com o codigo NOT_ON_WHATSAPP, o mesmo de numero sem WhatsApp em fila WAMD).
3. **`terminate`** — encerra a execucao do fluxo registrando o motivo e a observacao; o atendimento segue aberto e aguardando distribuicao.

```
saudacao: message text="Ola {{chat_client_name}}! Vou abrir seu atendimento agora."
abre: openChat countryCode="BR" phoneNumber="{{chat_client_number}}"
confirma: message text="Atendimento aberto. Protocolo {{chat_protocol}}, chat {{chat_id}}."
fim: terminate reason="Atendimento aberto pelo fluxo" obs="Numero com canal ativo: atendimento criado e aguardando distribuicao."
```

> **Resultado:** O cliente recebe a confirmacao com protocolo e chat, e entra na fila do fluxo esperando um agente.

Arquivo para importar (`.ivr`): `automacoes-atendimento-02-abrir-um-atendimento-ativo-pelo-telefone.ivr` · texto do fluxo (`.txt`): `automacoes-atendimento-02-abrir-um-atendimento-ativo-pelo-telefone.txt`

### 3. Fila de espera com agente preferencial travado compilado

Colocar o cliente na fila de espera, checar se o agente preferencial esta livre e, se estiver, travar o atendimento para ele.

**Elementos usados:** `message` · `addToWaitingList` · `userAvailable` · `varCondition` · `removeFromWaitingList` · `lock` · `transfer` · `terminate`

1. **`message`** — avisa o cliente que a disponibilidade de um agente sera verificada.
2. **`addToWaitingList`** — manda o atendimento associado para a fila de espera, onde ele nao e distribuido automaticamente.
3. **`userAvailable`** — verifica o agente de id 4 e grava o resultado na variavel agente (quando encontrado, a variavel traz as variaveis do agente, como agent_full_name).
4. **`varCondition`** — com value="{{agente}}" e o operador not null, decide entre entregar ao agente (ramo livre) ou manter o cliente esperando (else).
5. **`removeFromWaitingList`** — tira o atendimento da fila de espera antes de entrega-lo.
6. **`lock`** — trava o atendimento para o usuario 4 por 300 segundos, de forma que nenhum outro agente possa recebe-lo ate a trava cair.
7. **`transfer`** — com destinationType=1 e destinationId=4 entrega o atendimento direto ao agente travado e encerra o fluxo.
8. **`terminate`** — no ramo else, encerra o fluxo mantendo o cliente na fila de espera.

```
aviso: message text="Vou verificar se ha um agente livre para te atender agora."
espera: addToWaitingList
checa: userAvailable variableName="agente" userId="4"
decide: varCondition value="{{agente}}" {
  case livre conditionOperator="not null" {
    sai_espera: removeFromWaitingList
    trava: lock userId="4" lockTime=300
    avisa_cliente: message text="Pronto! {{agente.agent_full_name}} vai assumir seu atendimento. Aguarde um instante."
    entrega: transfer destinationType=1 destinationId="4" -> end
  }
  else {
    mantem: message text="Todos os agentes estao ocupados. Voce ficou na fila de espera e sera chamado assim que alguem liberar."
    fim: terminate reason="Cliente na fila de espera" obs="Nenhum agente disponivel agora: atendimento mantido na fila de espera."
  }
}
```

> **Resultado:** Se o agente estiver livre, o cliente ve o nome de quem vai atender e o atendimento chega travado na mao dele; se nao, o cliente permanece na fila de espera.

Arquivo para importar (`.ivr`): `automacoes-atendimento-03-fila-de-espera-com-agente-preferencial-travado.ivr` · texto do fluxo (`.txt`): `automacoes-atendimento-03-fila-de-espera-com-agente-preferencial-travado.txt`

### 4. Blindar o atendimento durante a coleta de dados compilado

Impedir que um agente encerre ou transfira o atendimento no meio de uma coleta de dado sensivel, avisando o agente na tela, e liberar tudo depois.

**Elementos usados:** `message` · `blockChatManualEnd` · `blockChatManualTransfer` · `showSnackNotification` · `question` · `unblockChatManualEnd` · `unblockChatManualTransfer` · `terminate`

1. **`message`** — avisa o cliente que o atendimento sera protegido durante a coleta.
2. **`blockChatManualEnd`** — impede o encerramento manual do atendimento por um agente humano (supervisor e administrador continuam podendo, e a automacao tambem).
3. **`blockChatManualTransfer`** — impede a transferencia manual do atendimento pelo agente (o fluxo, um assistente de IA ou um supervisor ainda podem transferir).
4. **`showSnackNotification`** — mostra um aviso em snack na tela do agente responsavel, com botao Entendi e estilo de alerta, explicando os bloqueios.
5. **`question`** — pede o CPF com validate=1 (validacao de CPF/CNPJ) e repete a pergunta enquanto a resposta for invalida.
6. **`unblockChatManualEnd`** — devolve ao agente o direito de encerrar o atendimento manualmente.
7. **`unblockChatManualTransfer`** — devolve ao agente o direito de transferir o atendimento manualmente.
8. **`terminate`** — encerra o fluxo depois de tudo liberado.

```
aviso: message text="Vou proteger este atendimento enquanto coletamos seus dados. Pode ficar tranquilo."
trava_fim: blockChatManualEnd
trava_transf: blockChatManualTransfer
avisa_agente: showSnackNotification message="Coleta de dados em andamento: encerramento e transferencia manual bloqueados." buttonText="Entendi" style="warning" duration=8000
pede_documento: question varName="documento_cliente" text="Informe seu CPF, somente numeros, para consultarmos seu cadastro." validate=1 validateError="CPF invalido. Digite apenas os numeros do CPF."
libera_fim: unblockChatManualEnd
libera_transf: unblockChatManualTransfer
fim: terminate reason="Coleta concluida" obs="Bloqueios de encerramento e transferencia removidos apos a coleta."
```

> **Resultado:** Durante a coleta o agente nao consegue encerrar nem transferir o atendimento e ve o aviso na tela; ao final tudo volta ao normal e o fluxo encerra.

Arquivo para importar (`.ivr`): `automacoes-atendimento-04-blindar-o-atendimento-durante-a-coleta-de-dados.ivr` · texto do fluxo (`.txt`): `automacoes-atendimento-04-blindar-o-atendimento-durante-a-coleta-de-dados.txt`

### 5. Abrir atendimento em fila oficial com template compilado

Iniciar um atendimento em fila WA Cloud API enviando um template aprovado e seguir a conversa no atendimento aberto.

**Elementos usados:** `message` · `openChatCloud` · `terminate`

1. **`message`** — avisa o cliente que o atendimento sera aberto no canal oficial com a mensagem de autorizacao.
2. **`openChatCloud`** — abre o atendimento com countryCode=BR, o telefone {{chat_client_number}} e templateId=7, preenchendo o template com templateData=["{{chat_client_name}}"]. Sem queueId nem resultVariableName, o atendimento aberto fica associado ao fluxo. O template precisa pertencer a fila (senao TEMPLATE_QUEUE_MISMATCH).
3. **`terminate`** — encerra o fluxo registrando o motivo, deixando o atendimento aberto e aguardando atendimento.

```
aviso: message text="Vou abrir seu atendimento pelo WhatsApp oficial com a mensagem de autorizacao."
abre_cloud: openChatCloud countryCode="BR" phoneNumber="{{chat_client_number}}" templateId=7 templateData=["{{chat_client_name}}"]
confirma: message text="Atendimento {{chat_id}} iniciado na fila oficial. Ja vamos continuar por aqui."
fim: terminate reason="Atendimento Cloud aberto" obs="Template enviado e atendimento aberto na fila oficial."
```

> **Resultado:** O cliente recebe o template no WhatsApp oficial e a conversa continua no atendimento {{chat_id}}, na fila oficial.

Arquivo para importar (`.ivr`): `automacoes-atendimento-05-abrir-atendimento-em-fila-oficial-com-template.ivr` · texto do fluxo (`.txt`): `automacoes-atendimento-05-abrir-atendimento-em-fila-oficial-com-template.txt`

### 6. Alerta de fila acima do limite para a supervisao compilado

Ler quantos atendimentos estao aguardando agente numa fila e avisar a supervisao somente quando a fila passa do limite.

**Elementos usados:** `queueChats` · `varCondition` · `sendAlert` · `sendNotification` · `terminate`

1. **`queueChats`** — le os atendimentos da fila 3 no estado 1 (aguardando atendente), guarda a lista em aguardando (ate 100 itens) e cria os contadores derivados, entre eles aguardando_count.
2. **`varCondition`** — sem value (todos os ramos sao de expressao), usa o ramo expression aguardando_count * 1 > 5: a conversao com * 1 e necessaria porque os contadores chegam como texto.
3. **`sendAlert`** — no ramo acima do limite, manda um alerta para os usuarios da lista usersIds (o campo nao aceita variaveis) com o total de aguardando.
4. **`sendNotification`** — tambem envia uma notificacao para o supervisor: tipo 2 (alerta) quando a fila esta cheia, tipo 0 (informacao) quando esta sob controle.
5. **`terminate`** — encerra o fluxo em cada ramo, registrando o motivo.

```
le_fila: queueChats status=1 resultVariableName="aguardando" queueId="3" limit=100
checa: varCondition {
  case acima conditionOperator="expression" conditionValue="aguardando_count * 1 > 5" {
    alerta: sendAlert usersIds=["supervisor_plantao"] text="Fila de suporte acima do limite: {{aguardando_count}} atendimento(s) aguardando agente."
    notifica: sendNotification selectionMode=0 userId="supervisor_plantao" text="Verifique a fila de suporte: {{aguardando_count}} aguardando atendente." type=2
    fim_alerta: terminate reason="Fila acima do limite" obs="Alerta enviado a supervisao."
  }
  else {
    tranquilo: sendNotification selectionMode=0 userId="supervisor_plantao" text="Fila de suporte sob controle: {{aguardando_count}} aguardando atendente." type=0
    fim_ok: terminate reason="Fila sob controle" obs="Nenhum alerta necessario."
  }
}
```

> **Resultado:** A supervisao recebe um alerta e uma notificacao apenas quando a fila passa de 5 aguardando; abaixo disso chega so um aviso informativo.

Arquivo para importar (`.ivr`): `automacoes-atendimento-06-alerta-de-fila-acima-do-limite-para-a-supervisao.ivr` · texto do fluxo (`.txt`): `automacoes-atendimento-06-alerta-de-fila-acima-do-limite-para-a-supervisao.txt`

## Contatos e dados persistentes

5 exemplo(s) · ver as fichas dos elementos deste grupo

### 1. Identificar o cliente pelo CPF: atualizar ou cadastrar compilado

Perguntar o CPF, procurar o contato na base e atualizar quem ja existe ou cadastrar quem ainda nao esta na base.

**Elementos usados:** `question` · `searchContact` · `varCondition` · `editContact` · `addContact` · `message` · `terminate`

1. **`question`** — pede o CPF com validate=1 (validacao de CPF/CNPJ) e so segue quando a resposta for valida, guardando em cpf_cliente.
2. **`searchContact`** — busca o contato pelo campo document usando {{cpf_cliente}}, grava o resultado em contato e associa o contato ao atendimento atual (associateToCurrent=true).
3. **`varCondition`** — com value="{{contato}}" e o operador not null, separa quem foi encontrado (ramo achou) de quem nao existe na base (else).
4. **`editContact`** — no ramo dos encontrados, edita o contato pelo id e grava o ultimo protocolo no campo livre free1.
5. **`addContact`** — no ramo dos novos, cria o contato com nome, numero e documento e ja o associa ao atendimento atual.
6. **`message`** — confirma para o cliente se o cadastro ja existia ou se acabou de ser criado.
7. **`terminate`** — encerra o fluxo em cada ramo.

```
pede_cpf: question varName="cpf_cliente" text="Para localizar seu cadastro, informe o CPF com somente numeros." validate=1 validateError="CPF invalido. Digite apenas os numeros do CPF."
busca: searchContact searchField="document" searchValue="{{cpf_cliente}}" resultVariableName="contato" associateToCurrent=true
decide: varCondition value="{{contato}}" {
  case achou conditionOperator="not null" {
    atualiza: editContact id="{{contato}}" contact.free1.enabled=1 contact.free1.content="ultimo atendimento: {{chat_protocol}}"
    ola: message text="Bem-vindo de volta, {{contact_name}}! Ja localizei seu cadastro pelo CPF."
    fim: terminate reason="Cliente identificado pelo CPF" obs="Contato encontrado e atualizado."
  }
  else {
    cadastra: addContact associateToCurrent=true contact.name.enabled=1 contact.name.content="{{chat_client_name}}" contact.number.enabled=1 contact.number.content="{{chat_client_number}}" contact.document.enabled=1 contact.document.content="{{cpf_cliente}}"
    boas_vindas: message text="Cadastro criado com sucesso, {{chat_client_name}}. Agora ja consigo te reconhecer."
    fim_novo: terminate reason="Novo contato cadastrado" obs="Contato criado e associado ao atendimento."
  }
}
```

> **Resultado:** O cliente e reconhecido pelo CPF (ou passa a existir na base) e o atendimento segue com o contato associado.

Arquivo para importar (`.ivr`): `automacoes-contatos-dados-01-identificar-o-cliente-pelo-cpf-atualizar-ou-cadastrar.ivr` · texto do fluxo (`.txt`): `automacoes-contatos-dados-01-identificar-o-cliente-pelo-cpf-atualizar-ou-cadastrar.txt`

### 2. Reconhecer quem esta falando pelo telefone compilado

Descobrir se o numero que esta na conversa ja e um contato conhecido e, se nao for, registrar na hora.

**Elementos usados:** `searchContact` · `varCondition` · `addContact` · `message` · `terminate`

1. **`searchContact`** — busca o contato pelo campo number com o telefone {{chat_client_number}}, grava em cliente e associa o contato ao atendimento.
2. **`varCondition`** — decide pelo resultado da busca: ramo conhecido quando {{cliente}} nao e nulo, else quando o numero nao esta na base.
3. **`addContact`** — no else, cria o contato com o numero da conversa e com a origem gravada no campo livre free2; tambem associa ao atendimento atual.
4. **`message`** — cumprimenta o cliente pelo nome no ramo conhecido e confirma a criacao no ramo novo, mostrando o numero com o filtro de formatacao.
5. **`terminate`** — encerra o fluxo nos dois ramos.

```
reconhece: searchContact searchField="number" searchValue="{{chat_client_number}}" resultVariableName="cliente" associateToCurrent=true
decide: varCondition value="{{cliente}}" {
  case conhecido conditionOperator="not null" {
    ola: message text="Ola {{contact_name}}! Reconheci seu numero e ja associei seu cadastro a este atendimento."
    fim: terminate reason="Contato reconhecido" obs="Contato associado ao atendimento pelo numero."
  }
  else {
    registra: addContact associateToCurrent=true contact.number.enabled=1 contact.number.content="{{chat_client_number}}" contact.free2.enabled=1 contact.free2.content="origem: atendimento {{chat_protocol}}"
    pronto: message text="Registrei seu numero {{contact_number | phone:\"BR\"}}. Seu cadastro sera usado nos proximos atendimentos."
    fim_novo: terminate reason="Contato criado na conversa" obs="Numero novo cadastrado e associado."
  }
}
```

> **Resultado:** O atendimento fica associado a um contato conhecido ou a um contato recem-criado, e o cliente ve esse resultado na conversa.

Arquivo para importar (`.ivr`): `automacoes-contatos-dados-02-reconhecer-quem-esta-falando-pelo-telefone.ivr` · texto do fluxo (`.txt`): `automacoes-contatos-dados-02-reconhecer-quem-esta-falando-pelo-telefone.txt`

### 3. Enriquecer o cadastro com endereco e etiquetas compilado

Aproveitar a conversa para completar o endereco de entrega do contato e marcar etiquetas de classificacao.

**Elementos usados:** `searchContact` · `question` · `editContact` · `message` · `terminate`

1. **`searchContact`** — localiza o contato pelo telefone e associa ao atendimento, guardando o contato em cliente (a variavel e usada como id na edicao).
2. **`question`** — coleta CEP, endereco e cidade em tres perguntas, validando o CEP com validate=4 (validacao de numero).
3. **`editContact`** — edita o contato gravando postalcode, address e city pelo caminho pontilhado dos campos do objeto contact e envia a lista inteira de tags (endereco_atualizado e cliente_ativo).
4. **`message`** — devolve ao cliente o endereco como ficou gravado.
5. **`terminate`** — encerra o fluxo com o cadastro enriquecido.

```
localiza: searchContact searchField="number" searchValue="{{chat_client_number}}" resultVariableName="cliente" associateToCurrent=true
pede_cep: question varName="cep_entrega" text="Vou atualizar seu endereco de entrega. Informe o CEP, somente numeros." validate=4 validateError="CEP invalido. Digite somente numeros."
pede_endereco: question varName="endereco_entrega" text="Qual a rua, o numero e o complemento?"
pede_cidade: question varName="cidade_entrega" text="Qual a cidade e o estado? Exemplo: Sao Paulo/SP."
grava: editContact id="{{cliente}}" contact.postalcode.enabled=1 contact.postalcode.content="{{cep_entrega}}" contact.address.enabled=1 contact.address.content="{{endereco_entrega}}" contact.city.enabled=1 contact.city.content="{{cidade_entrega}}" contact.tags.enabled=1 contact.tags.content=["endereco_atualizado","cliente_ativo"]
confirma: message text="Endereco atualizado: {{endereco_entrega}}, CEP {{cep_entrega}}, {{cidade_entrega}}."
fim: terminate reason="Endereco atualizado" obs="Cadastro enriquecido com endereco e etiquetas."
```

> **Resultado:** O contato passa a ter endereco completo e as etiquetas de classificacao gravadas, e o cliente ouve a confirmacao do que foi salvo.

Arquivo para importar (`.ivr`): `automacoes-contatos-dados-03-enriquecer-o-cadastro-com-endereco-e-etiquetas.ivr` · texto do fluxo (`.txt`): `automacoes-contatos-dados-03-enriquecer-o-cadastro-com-endereco-e-etiquetas.txt`

### 4. Preferencia que sobrevive de um atendimento para o outro compilado

Lembrar o periodo de atendimento preferido do cliente gravando um valor persistente que qualquer atendimento, em qualquer fila, pode ler.

**Elementos usados:** `searchPersistent` · `varCondition` · `addPersistent` · `question` · `message` · `transfer` · `terminate`

1. **`searchPersistent`** — procura a chave persistente preferencia_horario:{{chat_client_number}} e disponibiliza o valor na variavel preferencia.
2. **`varCondition`** — se a preferencia ja existe (not null), lembra o cliente do que ele escolheu antes; no else, coleta a preferencia e grava.
3. **`question`** — pergunta o periodo preferido e guarda a resposta na variavel preferencia.
4. **`addPersistent`** — grava a chave preferencia_horario:{{chat_client_number}} com o valor informado; sem ttl (padrao 0), o valor fica guardado indefinidamente e vale para outros atendimentos e outras filas.
5. **`transfer`** — no ramo de quem ja tinha preferencia, devolve o atendimento para a fila (destinationType=0), encerrando o fluxo.
6. **`terminate`** — encerra o fluxo depois de gravar e confirmar a preferencia.

```
busca_preferencia: searchPersistent key="preferencia_horario:{{chat_client_number}}" resultVariableName="preferencia"
decide: varCondition value="{{preferencia}}" {
  case tem conditionOperator="not null" {
    lembra: message text="Que bom te ver de novo! Da ultima vez voce escolheu o periodo da {{preferencia}} para ser atendido."
    encaminha: transfer destinationType=0 -> end
  }
  else {
    pergunta: question varName="preferencia" text="Qual periodo voce prefere para ser atendido: manha, tarde ou noite?"
    guarda: addPersistent key="preferencia_horario:{{chat_client_number}}" value="{{preferencia}}"
    confirma: message text="Anotei sua preferencia: {{preferencia}}. Nos proximos contatos ja vou considerar isso."
    fim: terminate reason="Preferencia registrada" obs="Valor persistente gravado sem prazo de expiracao (ttl 0)."
  }
}
```

> **Resultado:** Na primeira vez a preferencia e perguntada e gravada; nas vezes seguintes o fluxo se lembra e ja encaminha o cliente sem perguntar de novo.

Arquivo para importar (`.ivr`): `automacoes-contatos-dados-04-preferencia-que-sobrevive-de-um-atendimento-para-o-outro.ivr` · texto do fluxo (`.txt`): `automacoes-contatos-dados-04-preferencia-que-sobrevive-de-um-atendimento-para-o-outro.txt`

### 5. Descadastro de campanhas com limpeza da memoria compilado

Atender o pedido de sair das campanhas: remover a marca de opt-in, registrar o opt-out e confirmar para o cliente.

**Elementos usados:** `searchPersistent` · `varCondition` · `removePersistent` · `addPersistent` · `message` · `terminate`

1. **`searchPersistent`** — le a chave persistente opt_in_campanhas:{{chat_client_number}} e deixa o valor em opt_in.
2. **`varCondition`** — ramo inscrito quando {{opt_in}} nao e nulo; else quando o cliente nao estava inscrito.
3. **`removePersistent`** — apaga a chave de opt-in, tirando o cliente das campanhas.
4. **`addPersistent`** — grava a chave opt_out_campanhas:{{chat_client_number}} com valor sim e ttl=0, para que outros fluxos respeitem a decisao.
5. **`message`** — confirma o descadastro, ou avisa que nao havia inscricao ativa no ramo else.
6. **`terminate`** — encerra o fluxo em cada ramo.

```
busca_optin: searchPersistent key="opt_in_campanhas:{{chat_client_number}}" resultVariableName="opt_in"
decide: varCondition value="{{opt_in}}" {
  case inscrito conditionOperator="not null" {
    remove_marca: removePersistent key="opt_in_campanhas:{{chat_client_number}}"
    registra_saida: addPersistent key="opt_out_campanhas:{{chat_client_number}}" value="sim" ttl=0
    confirma: message text="Pronto: removi seu cadastro das campanhas de marketing. Se mudar de ideia, e so avisar."
    fim_saida: terminate reason="Descadastro de campanhas" obs="Chave persistente de opt-in removida e opt-out registrado."
  }
  else {
    nada: message text="Voce nao estava inscrito nas campanhas de marketing. Nao ha o que remover."
    fim_nada: terminate reason="Sem inscricao ativa" obs="Nada foi alterado no cadastro."
  }
}
```

> **Resultado:** O cliente inscrito sai das campanhas, a decisao fica registrada em uma chave persistente de opt-out e ele recebe a confirmacao.

Arquivo para importar (`.ivr`): `automacoes-contatos-dados-05-descadastro-de-campanhas-com-limpeza-da-memoria.ivr` · texto do fluxo (`.txt`): `automacoes-contatos-dados-05-descadastro-de-campanhas-com-limpeza-da-memoria.txt`

## CRM, oportunidade e carrinho

8 exemplo(s) · ver as fichas dos elementos deste grupo

### 1. Detectar interesse, criar oportunidade e mover no funil compilado

Quando o cliente diz que quer comprar, cria a oportunidade no funil de vendas e ja a posiciona na etapa de negociacao.

**Elementos usados:** `options` · `question` · `addOpportunity` · `moveOpportunity` · `message` · `terminate`

1. **`options`** — abre o menu de intencao e separa quem quer comprar de quem so tem duvida.
2. **`question`** — pergunta qual produto despertou o interesse e guarda o texto em produto_interesse.
3. **`addOpportunity`** — cria a oportunidade no funil 1, etapa 1, com titulo, telefone, e-mail e valor; associa ao atendimento e ao contato atuais e devolve os dados em opp_interesse.
4. **`moveOpportunity`** — move a oportunidade recem-criada para a etapa 2 (Negociacao) do mesmo funil.
5. **`message`** — confirma ao cliente que o interesse foi registrado e que a negociacao segue no funil.
6. **`terminate`** — encerra a cadeia do menu.

```
inicio: options text="Como posso ajudar hoje?" type=0 {
  case quero text="Quero comprar" {
    pede: question varName="produto_interesse" text="Qual produto voce procura?"
    cria: addOpportunity pipelineId=1 stageId=1 resultVariableName="opp_interesse" opportunity.title.enabled=1 opportunity.title.content="Interesse - {{produto_interesse}}" opportunity.mainphone.enabled=1 opportunity.mainphone.content="{{contact_number}}" opportunity.mainmail.enabled=1 opportunity.mainmail.content="{{contact_email}}" opportunity.value.enabled=1 opportunity.value.content="{{chat_cart_total}}" opportunity.probability.enabled=1 opportunity.probability.content="30" opportunity.products.enabled=1 opportunity.products.content=[{"id":101,"qty":2}] opportunity.associateToCurrentChat.enabled=1 opportunity.associateToCurrentChat.content=true opportunity.associateToCurrentContact.enabled=1 opportunity.associateToCurrentContact.content=true
    move: moveOpportunity opportunityId="{{opportunity_id}}" stageId=2 pipelineId=1
    avisa: message text="Anotei seu interesse em {{produto_interesse}} e ja coloquei a oportunidade no funil de vendas."
    fim: terminate
  }
  case duvida text="Tenho uma duvida" {
    ajuda: message text="Vou passar voce para um atendente resolver a duvida."
    fimd: terminate
  }
  else {
    nao: message text="Nao entendi. Escolha uma das opcoes do menu."
    fimn: terminate
  }
}
```

> **Resultado:** O cliente ve a confirmacao do interesse e o time encontra a oportunidade ja criada na etapa de negociacao do funil.

Arquivo para importar (`.ivr`): `automacoes-crm-carrinho-01-detectar-interesse-criar-oportunidade-e-mover-no-funil.ivr` · texto do fluxo (`.txt`): `automacoes-crm-carrinho-01-detectar-interesse-criar-oportunidade-e-mover-no-funil.txt`

### 2. Montar o carrinho e enviar o botao para conferencia compilado

Lanca os produtos que o cliente pediu no carrinho do atendimento e entrega a ele o botao que abre o carrinho para conferir.

**Elementos usados:** `addOrEditProductToOpportunity` · `message` · `sendCartButton` · `terminate`

1. **`addOrEditProductToOpportunity`** — lanca o produto 101 (2 unidades) somando a quantidade caso ele ja exista no carrinho.
2. **`addOrEditProductToOpportunity`** — lanca o produto de codigo SKU-204, 1 unidade e 10% de desconto, substituindo a configuracao anterior desse item.
3. **`message`** — mostra o resumo com o total do carrinho e a quantidade de itens.
4. **`sendCartButton`** — envia a mensagem com o botao que abre o carrinho do cliente para ele conferir itens e frete.
5. **`terminate`** — encerra a cadeia.

```
monta: addOrEditProductToOpportunity opportunityId="{{opportunity_id}}" searchType="id" productId="101" quantity="2" conflictStrategy="sum"
junta: addOrEditProductToOpportunity opportunityId="{{opportunity_id}}" searchType="code" productId="SKU-204" quantity="1" discount="10" conflictStrategy="replace"
resumo: message text="Seu carrinho esta em {{chat_cart_total}} com {{chat_cart_items_count}} itens."
botao: sendCartButton bodyText="Confira os itens e o frete antes de finalizar." buttonText="Abrir meu carrinho"
fim: terminate
```

> **Resultado:** O cliente recebe o resumo do total e o botao Abrir meu carrinho para revisar o pedido antes de finalizar.

Arquivo para importar (`.ivr`): `automacoes-crm-carrinho-02-montar-o-carrinho-e-enviar-o-botao-para-conferencia.ivr` · texto do fluxo (`.txt`): `automacoes-crm-carrinho-02-montar-o-carrinho-e-enviar-o-botao-para-conferencia.txt`

### 3. Bloquear o carrinho na conferencia e liberar depois compilado

Trava o carrinho de um pedido em conferencia para ninguem alterar itens ou frete e o libera quando a conferencia termina.

**Elementos usados:** `message` · `lockOpportunityCart` · `varCondition` · `question` · `unlockOpportunityCart` · `terminate`

1. **`message`** — informa o valor registrado do pedido antes de travar.
2. **`lockOpportunityCart`** — bloqueia o carrinho da oportunidade: itens e frete ficam somente leitura e os precos ficam congelados no valor do momento do bloqueio.
3. **`varCondition`** — consulta opportunity_cart_locked para confirmar que o bloqueio valeu.
4. **`question`** — espera o atendente digitar 1 quando a conferencia e o pagamento terminarem.
5. **`unlockOpportunityCart`** — desfaz o bloqueio e descongela os precos, devolvendo a edicao ao cliente e ao agente.
6. **`terminate`** — encerra a cadeia nos dois ramos.

```
registrado: message text="Pedido registrado no valor de {{chat_cart_total}}."
trava: lockOpportunityCart opportunityId="{{opportunity_id}}"
checa: varCondition value="{{opportunity_cart_locked}}" {
  case travado conditionOperator="=" conditionValue="1" {
    avisa: message text="Precos travados enquanto a conferencia e o pagamento acontecem."
    espera: question varName="pagamento_confirmado" text="Digite 1 quando o pagamento for confirmado"
    libera: unlockOpportunityCart opportunityId="{{opportunity_id}}"
    fim: message text="Conferencia concluida. Carrinho liberado para ajuste."
    fimf: terminate
  }
  else {
    sem_trava: message text="Nao consegui travar o carrinho agora; siga a conferencia manualmente."
    sem_travaf: terminate
  }
}
```

> **Resultado:** Enquanto a conferencia dura, ninguem edita o carrinho; ao terminar, o carrinho volta editavel e o pedido pode ser ajustado. Em fila WebChat V2 com carrinho sincronizado, bloqueie sempre depois do fechamento do pedido.

Arquivo para importar (`.ivr`): `automacoes-crm-carrinho-03-bloquear-o-carrinho-na-conferencia-e-liberar-depois.ivr` · texto do fluxo (`.txt`): `automacoes-crm-carrinho-03-bloquear-o-carrinho-na-conferencia-e-liberar-depois.txt`

### 4. Fechar a venda como ganha e reabrir em caso de arrependimento compilado

Recupera a oportunidade do cliente no CRM e, conforme o desfecho, marca ganha, marca perdida ou reabre o negocio.

**Elementos usados:** `searchOpportunity` · `options` · `winOpportunity` · `loseOpportunity` · `reopenOpportunity` · `message` · `terminate`

1. **`searchOpportunity`** — localiza a oportunidade pelo e-mail do contato e guarda os dados em opp_negocio.
2. **`options`** — oferece tres desfechos: ganho, perdido e arrependimento com reabertura.
3. **`winOpportunity`** — encerra a oportunidade como ganha, gravando o valor informado no fechamento.
4. **`loseOpportunity`** — encerra a oportunidade como perdida, registrando o motivo da perda.
5. **`reopenOpportunity`** — reabre a oportunidade que tinha sido fechada, devolvendo-a ao funil.
6. **`terminate`** — encerra a cadeia de cada opcao.

```
busca: searchOpportunity resultVariableName="opp_negocio" searchField="mainmail" searchValue="{{contact_email}}"
menu: options text="Como esta o negocio {{opportunity_title}}?" type=0 {
  case ganho text="Ganho - cliente fechou" {
    marca: winOpportunity opportunityId="{{opportunity_id}}" value="{{opportunity_value}}"
    avisa: message text="Oportunidade marcada como ganha. Bom trabalho!"
    fim: terminate
  }
  case perdido text="Perdido - cliente desistiu" {
    perde: loseOpportunity opportunityId="{{opportunity_id}}" reason="Cliente desistiu no fechamento"
    avisa2: message text="Oportunidade marcada como perdida."
    fim2: terminate
  }
  case arrependeu text="Cliente se arrependeu - reabrir" {
    reabre: reopenOpportunity opportunityId="{{opportunity_id}}"
    avisa3: message text="Oportunidade reaberta e de volta ao funil."
    fim3: terminate
  }
  else {
    nao: message text="Opcao invalida."
    fim4: terminate
  }
}
```

> **Resultado:** O desfecho do negocio fica refletido no CRM: ganho, perdido ou de volta ao funil quando o cliente se arrepende. Nao aponte winOpportunity nem loseOpportunity para a oportunidade que serve de carrinho do atendimento em fila com carrinho sincronizado.

Arquivo para importar (`.ivr`): `automacoes-crm-carrinho-04-fechar-a-venda-como-ganha-e-reabrir-em-caso-de-arrependiment.ivr` · texto do fluxo (`.txt`): `automacoes-crm-carrinho-04-fechar-a-venda-como-ganha-e-reabrir-em-caso-de-arrependiment.txt`

### 5. Sincronizar o carrinho inteiro a partir de um JSON de ERP compilado

Le a resposta de um ERP e reescreve de uma vez toda a lista de itens do carrinho, ajustando total e frete.

**Elementos usados:** `request` · `varCondition` · `replaceOpportunityCart` · `editOpportunity` · `message` · `terminate`

1. **`request`** — chama o ERP em JSON e guarda a resposta com o prefixo erp (erp_status, erp_data, erp_total, erp_frete).
2. **`varCondition`** — segue o caminho bom somente quando erp_status == 200.
3. **`replaceOpportunityCart`** — substitui o carrinho INTEIRO pelo objeto JSON do ERP, inclusive removendo o que nao veio na resposta.
4. **`editOpportunity`** — acerta o valor e o frete da oportunidade com os numeros do ERP.
5. **`message`** — confirma que o carrinho foi sincronizado e mostra o total atual.
6. **`terminate`** — encerra a cadeia nos dois ramos.

```
consulta: request dataType="json" method="get" url="https://erp.exemplo.com/carrinho?pedido={{chat_id}}" varPrefix="erp"
checa: varCondition {
  case ok conditionOperator="expression" conditionValue="erp_status == 200" {
    troca: replaceOpportunityCart opportunityId="{{opportunity_id}}" cartData="{{erp_data}}"
    ajusta: editOpportunity pipelineId=1 opportunityId="{{opportunity_id}}" opportunity.title.enabled=1 opportunity.title.content="{{opportunity_title}}" opportunity.value.enabled=1 opportunity.value.content="{{erp_total}}" opportunity.freight.enabled=1 opportunity.freight.content="{{erp_frete}}"
    avisa: message text="Carrinho sincronizado com o ERP. Total atual: {{chat_cart_total}}."
    fim: terminate
  }
  else {
    erro: message text="Nao consegui ler o ERP agora. Sigo com o carrinho atual."
    errof: terminate
  }
}
```

> **Resultado:** O carrinho passa a refletir exatamente o pedido do ERP; se a consulta falha, o cliente segue com o carrinho que ja tinha.

Arquivo para importar (`.ivr`): `automacoes-crm-carrinho-05-sincronizar-o-carrinho-inteiro-a-partir-de-um-json-de-erp.ivr` · texto do fluxo (`.txt`): `automacoes-crm-carrinho-05-sincronizar-o-carrinho-inteiro-a-partir-de-um-json-de-erp.txt`

### 6. Baixa e devolucao de estoque ligadas ao pedido compilado

Da baixa de estoque no ERP quando o pedido e confirmado e trata devolucao parcial ou total ajustando o carrinho.

**Elementos usados:** `request` · `varCondition` · `message` · `options` · `removeProductFromOpportunity` · `addOrEditProductToOpportunity` · `clearProductListOfOpportunity` · `terminate`

1. **`request`** — envia a baixa de estoque do pedido ao ERP e guarda a resposta com o prefixo baixa.
2. **`varCondition`** — confirma a baixa somente quando baixa_status == 200.
3. **`options`** — pergunta se houve devolucao, separando parcial de total.
4. **`removeProductFromOpportunity`** — remove do pedido o produto devolvido (SKU-204).
5. **`addOrEditProductToOpportunity`** — lanca o item de troca no lugar do devolvido.
6. **`clearProductListOfOpportunity`** — zera a lista de produtos quando a devolucao e total.
7. **`message`** — informa o que foi feito com o pedido.
8. **`terminate`** — encerra a cadeia de cada opcao.

```
baixa: request dataType="json" method="post" url="https://erp.exemplo.com/estoque/baixa?pedido={{chat_id}}" varPrefix="baixa"
checa: varCondition {
  case ok conditionOperator="expression" conditionValue="baixa_status == 200" {
    confirma: message text="Baixa de estoque enviada para o pedido {{chat_id}}."
    menu: options text="O cliente devolveu algum item?" type=0 {
      case parcial text="Devolucao parcial" {
        tira: removeProductFromOpportunity opportunityId="{{opportunity_id}}" searchType="code" productId="SKU-204"
        troca: addOrEditProductToOpportunity opportunityId="{{opportunity_id}}" searchType="id" productId="102" quantity="1" conflictStrategy="sum"
        avisa: message text="O item devolvido saiu do pedido e o item de troca foi lancado."
        fim: terminate
      }
      case total text="Devolucao total" {
        zera: clearProductListOfOpportunity opportunityId="{{opportunity_id}}"
        avisa2: message text="Pedido zerado e itens recolocados em estoque."
        fim2: terminate
      }
      else {
        nada: message text="Sem devolucao. O pedido segue normal."
        fim3: terminate
      }
    }
  }
  else {
    falha: message text="Falha ao dar baixa no estoque; chamando o time de logistica."
    transfere: terminate
  }
}
```

> **Resultado:** O estoque e baixado no ERP junto do pedido e cada devolucao ajusta o carrinho: parcial troca o item, total esvazia o pedido.

Arquivo para importar (`.ivr`): `automacoes-crm-carrinho-06-baixa-e-devolucao-de-estoque-ligadas-ao-pedido.ivr` · texto do fluxo (`.txt`): `automacoes-crm-carrinho-06-baixa-e-devolucao-de-estoque-ligadas-ao-pedido.txt`

### 7. Congelar, anexar contrato, limpar tarefas e transferir a oportunidade compilado

Faz a manutencao de uma oportunidade parada: esconde do time, clona para renovacao, limpa tarefas, anexa o contrato e troca o responsavel.

**Elementos usados:** `freezeOpportunity` · `message` · `cloneOpportunity` · `clearOpportunityTasks` · `insertFileOpportunity` · `transferOpportunity` · `unfreezeOpportunity` · `terminate`

1. **`freezeOpportunity`** — congela a oportunidade ate a data informada, ocultando-a da lista dos agentes.
2. **`cloneOpportunity`** — clona a oportunidade para abrir uma copia de renovacao no mesmo funil e etapa.
3. **`clearOpportunityTasks`** — apaga as tarefas antigas ligadas a oportunidade.
4. **`insertFileOpportunity`** — associa o arquivo do contrato (fileId informado) a oportunidade.
5. **`transferOpportunity`** — transfere a oportunidade para outro responsavel, escolhendo um agente online.
6. **`unfreezeOpportunity`** — descongela a oportunidade, devolvendo-a a visao do time.
7. **`terminate`** — encerra a cadeia.

```
pausa: freezeOpportunity opportunityId="{{opportunity_id}}" freezeUntil="2026-11-30"
avisa: message text="Oportunidade congelada: ela some da lista do time ate a data informada."
copia: cloneOpportunity pipelineId=1 stageId=1 opportunityId="{{opportunity_id}}" resultVariableName="opp_renovacao"
limpa: clearOpportunityTasks opportunityId="{{opportunity_id}}"
anexa: insertFileOpportunity opportunityId="{{opportunity_id}}" fileId="99001"
passa: transferOpportunity opportunityId="{{opportunity_id}}" transferType=1 autoTransferStrategy=1 preferOnlineAgents=true
volta: unfreezeOpportunity opportunityId="{{opportunity_id}}"
fim: message text="Oportunidade de volta ao funil, com novo responsavel e sem as tarefas antigas."
fimf: terminate
```

> **Resultado:** A oportunidade volta ao funil com novo responsavel, contrato anexado e sem as tarefas antigas; a copia de renovacao fica criada.

Arquivo para importar (`.ivr`): `automacoes-crm-carrinho-07-congelar-anexar-contrato-limpar-tarefas-e-transferir-a-oport.ivr` · texto do fluxo (`.txt`): `automacoes-crm-carrinho-07-congelar-anexar-contrato-limpar-tarefas-e-transferir-a-oport.txt`

### 8. Guardas do funil: cancelar movimentacao e ganho indevidos compilado

Em automacoes disparadas por mudanca de etapa ou por ganho, cancela o movimento ou o ganho quando a regra de negocio nao e atendida.

**Elementos usados:** `varCondition` · `cancelOpportunityMove` · `cancelOpportunityWin` · `message` · `terminate`

1. **`varCondition`** — avalia o nome da etapa atual da oportunidade para decidir se o movimento pode seguir.
2. **`cancelOpportunityMove`** — cancela a movimentacao de etapa em andamento quando a etapa nao esta liberada (so vale em automacao disparada por movimento).
3. **`cancelOpportunityWin`** — cancela o processo de ganho em andamento (so vale em automacao disparada por ganho).
4. **`message`** — avisa o time sobre o cancelamento.
5. **`terminate`** — encerra a cadeia nos dois ramos.

```
guarda: varCondition value="{{opportunity_stage_name}}" {
  case sem_pagamento conditionOperator="=" conditionValue="Revisao de credito" {
    cancela_move: cancelOpportunityMove
    avisa: message text="Etapa nao liberada sem pagamento confirmado. Movimentacao cancelada."
    fim: terminate
  }
  else {
    cancela_ganho: cancelOpportunityWin
    ok: message text="Ganho automatico cancelado: a negociacao continua no funil."
    okf: terminate
  }
}
```

> **Resultado:** O time recebe o aviso de que a movimentacao ou o ganho foram cancelados e a oportunidade continua onde estava. Na pratica, cada cancelador fica na automacao do seu proprio gatilho.

Arquivo para importar (`.ivr`): `automacoes-crm-carrinho-08-guardas-do-funil-cancelar-movimentacao-e-ganho-indevidos.ivr` · texto do fluxo (`.txt`): `automacoes-crm-carrinho-08-guardas-do-funil-cancelar-movimentacao-e-ganho-indevidos.txt`

## Catálogo, pedidos e estoque

4 exemplo(s) · ver as fichas dos elementos deste grupo

### 1. Vitrine em carrossel e consulta de produto por codigo interno compilado

Apresentar a vitrine de produtos e responder preco e estoque de um item quando o cliente informa o codigo interno.

**Elementos usados:** `options` · `sendProductMessage` · `getProductDetails` · `question` · `varCondition` · `message` · `terminate`

1. **`options`** — oferece ao cliente as opcoes ver vitrine ou consultar produto
2. **`sendProductMessage`** — envia a vitrine com tres produtos em carrossel, com cabecalho, titulo de secao e rodape
3. **`question`** — pede o codigo interno do produto e guarda em codigo_produto
4. **`getProductDetails`** — busca o produto pelo codigo interno (searchType=code) e grava os detalhes em produto
5. **`varCondition`** — usa produto_found para saber se o produto existe antes de responder
6. **`message`** — responde com nome, preco que vale para o item e quantidade disponivel
7. **`terminate`** — encerra cada ramo do fluxo

```
menu: options text="O que voce deseja fazer?" type=0 {
  case ver_vitrine text="Ver os produtos em destaque" {
    vitrine: sendProductMessage headerText="Ofertas da semana" bodyText="Ola {{chat_client_name}}, confira nossos produtos em destaque!" footerText="Toque em um produto para ver mais detalhes" sectionTitle="Destaques" searchType="id" productIds="101,102,103" presentationFormat="carousel"
    depois: message text="Quando escolher, me diga o codigo interno do produto para eu consultar preco e estoque."
    fim1: terminate
  }
  case consultar_produto text="Consultar preco e estoque" {
    pede_codigo: question varName="codigo_produto" text="Informe o codigo interno do produto"
    consulta: getProductDetails searchType="code" searchValue="{{codigo_produto}}" resultVariableName="produto"
    checa: varCondition value="{{produto_found}}" {
      case achou conditionOperator="=" conditionValue="1" {
        responde: message text="{{produto.product_name}}: R$ {{produto.product_value}}. Estoque disponivel: {{produto.product_qty}} unidades."
        fim_ok: terminate
      }
      else {
        nao_achou: message text="Nao encontrei esse codigo no catalogo. Confira o codigo e tente novamente."
        fim_nok: terminate
      }
    }
  }
  else {
    nao_entendi: message text="Nao entendi a opcao. Vou transferir para um atendente."
    fim3: terminate
  }
}
```

> **Resultado:** O cliente ve a vitrine no chat e, informando o codigo, recebe na hora nome, preco e estoque do produto.

Arquivo para importar (`.ivr`): `automacoes-catalogo-pedidos-01-vitrine-em-carrossel-e-consulta-de-produto-por-codigo-intern.ivr` · texto do fluxo (`.txt`): `automacoes-catalogo-pedidos-01-vitrine-em-carrossel-e-consulta-de-produto-por-codigo-intern.txt`

### 2. Enviar pedido com Pix e atualizar o status compilado

Montar o pedido a partir do codigo e da quantidade, enviar com pagamento Pix e comunicar o processamento.

**Elementos usados:** `question` · `sendOrder` · `updateOrderStatus` · `message` · `terminate`

1. **`question`** — pergunta o codigo interno do produto desejado
2. **`question`** — pergunta quantas unidades o cliente quer
3. **`sendOrder`** — envia o cartao de pedido com ordem derivada do protocolo, produto por codigo e pagamento Pix (codigo, recebedor e chave)
4. **`updateOrderStatus`** — atualiza a mensagem de pedido para Em processamento (status=processing)
5. **`message`** — avisa que um novo aviso virara quando o pagamento for confirmado
6. **`terminate`** — encerra o fluxo

```
pede_codigo: question varName="codigo_produto" text="Qual o codigo interno do produto que voce quer pedir?"
pede_quantidade: question varName="quantidade" text="Quantas unidades voce deseja?"
envia_pedido: sendOrder orderId="PEDIDO-{{chat_protocol}}" searchType="code" productId="{{codigo_produto}}" quantity="{{quantidade}}" paymentType="pix" pixCode="{{pix_code}}" pixMerchantName="AtenderBem" pixKey="{{pix_key}}" pixKeyType="CNPJ" bodyText="Confira seu pedido e pague com o Pix copia e cola."
em_processamento: updateOrderStatus orderId="PEDIDO-{{chat_protocol}}" status="processing" bodyText="Recebemos seu pedido e ele ja esta em processamento."
avisa: message text="Assim que o pagamento for confirmado, enviaremos a confirmacao de envio."
fim: terminate
```

> **Resultado:** O cliente recebe o cartao de pedido com o Pix, e a mesma mensagem passa a mostrar o pedido em processamento.

Arquivo para importar (`.ivr`): `automacoes-catalogo-pedidos-02-enviar-pedido-com-pix-e-atualizar-o-status.ivr` · texto do fluxo (`.txt`): `automacoes-catalogo-pedidos-02-enviar-pedido-com-pix-e-atualizar-o-status.txt`

### 3. Baixa de estoque ao fechar o pedido da oportunidade compilado

Ao converter, baixar do cadastro os itens vendidos no carrinho da oportunidade e tratar a falta de estoque.

**Elementos usados:** `message` · `decrementProductStock` · `varCondition` · `updateOrderStatus` · `terminate`

1. **`message`** — avisa que o pedido sera fechado e o estoque atualizado
2. **`decrementProductStock`** — baixa do cadastro os itens do carrinho da oportunidade e grava a lista em baixa_estoque
3. **`varCondition`** — verifica baixa_estoque_shortfall para saber se faltou estoque
4. **`updateOrderStatus`** — no caminho normal, marca a mensagem de pedido como Concluido (status=completed)
5. **`message`** — avisa o cliente do resultado, com ou sem falta de estoque
6. **`terminate`** — encerra cada ramo do fluxo

```
fecha_pedido: message text="Vou fechar o pedido da oportunidade e dar baixa no estoque dos itens vendidos."
baixa_oportunidade: decrementProductStock stockTarget="opportunity" opportunityId="{{opportunity_id}}" setUnavailableAtZero=true resultVariableName="baixa_estoque"
checa_falta: varCondition value="{{baixa_estoque_shortfall}}" {
  case faltou conditionOperator=">" conditionValue="0" {
    avisa_falta: message text="Parte do pedido ficou sem estoque suficiente e sera combinada com o atendente."
    fim1: terminate
  }
  else {
    conclui_pedido: updateOrderStatus orderId="{{order_id}}" status="completed" bodyText="Pedido concluido e estoque dos itens atualizado."
    avisa_ok: message text="Tudo certo! Seu pedido foi concluido e o estoque foi baixado."
    fim2: terminate
  }
}
```

> **Resultado:** O estoque do cadastro cai conforme o que foi vendido, o pedido vira Concluido e a falta de estoque (se houver) e sinalizada.

Arquivo para importar (`.ivr`): `automacoes-catalogo-pedidos-03-baixa-de-estoque-ao-fechar-o-pedido-da-oportunidade.ivr` · texto do fluxo (`.txt`): `automacoes-catalogo-pedidos-03-baixa-de-estoque-ao-fechar-o-pedido-da-oportunidade.txt`

### 4. Devolucao ao estoque em cancelamento de item avulso compilado

Devolver ao cadastro as unidades canceladas de um produto avulso e atualizar o pedido para Cancelado.

**Elementos usados:** `question` · `getProductDetails` · `incrementProductStock` · `updateOrderStatus` · `message` · `terminate`

1. **`question`** — pede o codigo interno do produto cancelado
2. **`question`** — pede quantas unidades foram canceladas
3. **`getProductDetails`** — busca o produto pelo codigo interno e grava os detalhes em produto_cancelado
4. **`incrementProductStock`** — devolve ao cadastro as unidades do produto avulso (searchType=code) e reabilita a disponibilidade quando era por estoque zerado
5. **`updateOrderStatus`** — atualiza a mensagem de pedido para Cancelado (status=canceled)
6. **`message`** — confirma ao cliente o cancelamento e o retorno do produto ao catalogo
7. **`terminate`** — encerra o fluxo

```
pede_codigo: question varName="codigo_produto" text="Informe o codigo interno do produto cancelado"
pede_quantidade: question varName="quantidade" text="Quantas unidades foram canceladas?"
consulta_item: getProductDetails searchType="code" searchValue="{{codigo_produto}}" resultVariableName="produto_cancelado"
devolve_estoque: incrementProductStock stockTarget="product" productId="{{codigo_produto}}" searchType="code" quantity="{{quantidade}}" setAvailableWhenRestocked=true resultVariableName="devolucao_estoque"
atualiza_pedido: updateOrderStatus orderId="{{order_id}}" status="canceled" bodyText="Seu pedido foi cancelado e os itens voltaram ao estoque."
avisa_cliente: message text="Cancelamento registrado. {{produto_cancelado.product_name}} voltou a ficar disponivel no catalogo."
fim: terminate
```

> **Resultado:** As unidades canceladas voltam ao estoque do cadastro, o produto pode ficar disponivel de novo e o pedido aparece como Cancelado.

Arquivo para importar (`.ivr`): `automacoes-catalogo-pedidos-04-devolucao-ao-estoque-em-cancelamento-de-item-avulso.ivr` · texto do fluxo (`.txt`): `automacoes-catalogo-pedidos-04-devolucao-ao-estoque-em-cancelamento-de-item-avulso.txt`

## Tickets (mesa de ajuda)

4 exemplo(s) · ver as fichas dos elementos deste grupo

### 1. Abertura automatica de ticket pelo chat com vinculo do contato compilado

Registrar um ticket a partir da conversa, vincular o contato do atendimento e distribuir automaticamente.

**Elementos usados:** `message` · `question` · `addTicket` · `linkContactTicket` · `addTagTicket` · `assignTicket` · `terminate`

1. **`message`** — da boas-vindas ao cliente pelo nome do atendimento
2. **`question`** — pergunta o que esta acontecendo e guarda o relato em descricao_problema
3. **`addTicket`** — cria o ticket com assunto e descricao, vincula ao contato e ao atendimento atuais e devolve o objeto em ticket_novo
4. **`linkContactTicket`** — confirma o vinculo do contato do atendimento ao ticket criado
5. **`addTagTicket`** — marca o ticket com a etiqueta de origem (atendimento no chat)
6. **`assignTicket`** — distribui o ticket pela regra automatica da fila (assignType=0)
7. **`message`** — informa ao cliente o numero do ticket aberto
8. **`terminate`** — encerra a cadeia do fluxo

```
boas_vindas: message text="Ola {{chat_client_name}}! Vou registrar seu atendimento."
pergunta: question varName="descricao_problema" text="Descreva rapidamente o que esta acontecendo"
abre_ticket: addTicket ticket.subject.content="Solicitacao de {{chat_client_name}}" ticket.description.content="{{descricao_problema}}" ticket.associateToCurrentContact.content=true ticket.associateToCurrentChat.content=true reasonId="{{reason_id}}" resultVariableName="ticket_novo"
vincula: linkContactTicket ticketId="{{ticket_novo.ticket_id}}" associateToCurrentContact=true
etiqueta: addTagTicket ticketId="{{ticket_novo.ticket_id}}" tagId="12"
distribui: assignTicket ticketId="{{ticket_novo.ticket_id}}" assignType=0
confirma: message text="Pronto! Seu ticket {{ticket_novo.ticket_number}} foi aberto e ja esta na fila de atendimento."
fim: terminate
```

> **Resultado:** O cliente sai do chat com um numero de ticket e a equipe recebe o ticket na fila correta, ligado ao contato.

Arquivo para importar (`.ivr`): `automacoes-tickets-01-abertura-automatica-de-ticket-pelo-chat-com-vinculo-do-conta.ivr` · texto do fluxo (`.txt`): `automacoes-tickets-01-abertura-automatica-de-ticket-pelo-chat-com-vinculo-do-conta.txt`

### 2. Escalonamento por SLA com prioridade, status e comentario interno compilado

Buscar o ticket do atendimento; se existir e houver risco de estouro de SLA, prioriza, comenta internamente e escala; se nao existir, abre um.

**Elementos usados:** `searchTicket` · `varCondition` · `editTicket` · `changeStatusTicket` · `addCommentTicket` · `escalateTicket` · `assignTicket` · `addTicket` · `message` · `terminate`

1. **`searchTicket`** — busca o ticket pelo numero do protocolo do atendimento e grava a lista e a contagem em ticket_buscado
2. **`varCondition`** — decide pelos ramos conforme a quantidade de tickets encontrados (ticket_buscado_count)
3. **`editTicket`** — sobe a prioridade para 4 (Urgente) e adiciona as etiquetas do caso
4. **`changeStatusTicket`** — move o ticket para Em andamento (newStatus=2)
5. **`addCommentTicket`** — registra um comentario interno (type=1) explicando o escalonamento
6. **`escalateTicket`** — escala o ticket ao proximo nivel com o mesmo motivo, recalculando o SLA da nova fila
7. **`assignTicket`** — no ramo alternativo, distribui o ticket novo pela regra da fila
8. **`message`** — avisa o cliente do encaminhamento e o numero do ticket
9. **`terminate`** — encerra cada ramo do fluxo

```
busca_ticket: searchTicket searchField="number" searchValue="{{chat_protocol}}" associateToCurrentChat=true resultVariableName="ticket_buscado"
checa: varCondition value="{{ticket_buscado_count}}" {
  case existe conditionOperator=">" conditionValue="0" {
    prioriza: editTicket ticketId="{{ticket_buscado_list[0].ticket_id}}" ticket.priority.content="4" ticket.tags.content="12,15"
    em_andamento: changeStatusTicket ticketId="{{ticket_buscado_list[0].ticket_id}}" newStatus="2"
    nota_interna: addCommentTicket ticketId="{{ticket_buscado_list[0].ticket_id}}" content="Ticket escalado automaticamente pelo fluxo de acompanhamento de SLA." type=1
    escalona: escalateTicket ticketId="{{ticket_buscado_list[0].ticket_id}}" comment="Encaminhado ao proximo nivel por risco de estouro de SLA."
    avisa: message text="Seu ticket {{ticket_buscado_list[0].ticket_number}} foi encaminhado ao proximo nivel de atendimento."
    fim1: terminate
  }
  else {
    cria: addTicket ticket.subject.content="Atendimento sem ticket associado" ticket.description.content="Abertura automatica pelo fluxo de SLA do protocolo {{chat_protocol}}." ticket.associateToCurrentContact.content=true reasonId="{{reason_id}}" resultVariableName="ticket_novo"
    distribui: assignTicket ticketId="{{ticket_novo.ticket_id}}" assignType=0
    sem_ticket: message text="Nao localizei um ticket para este protocolo, entao abri um novo: {{ticket_novo.ticket_number}}."
    fim2: terminate
  }
}
```

> **Resultado:** Tickets em risco de SLA sobem de nivel automaticamente; quando nao ha ticket para o protocolo, um novo e aberto e distribuido.

Arquivo para importar (`.ivr`): `automacoes-tickets-02-escalonamento-por-sla-com-prioridade-status-e-comentario-int.ivr` · texto do fluxo (`.txt`): `automacoes-tickets-02-escalonamento-por-sla-com-prioridade-status-e-comentario-int.txt`

### 3. Resolucao com comentario externo disparando evento compilado

Resolve o ticket do contato com um comentario publico que dispara o evento commented para outras automacoes.

**Elementos usados:** `searchTicket` · `varCondition` · `addCommentTicket` · `resolveTicket` · `message` · `terminate`

1. **`searchTicket`** — busca tickets pelo telefone do contato e grava a lista e a contagem em tickets_contato
2. **`varCondition`** — ramifica conforme existirem tickets vinculados ao contato (tickets_contato_count)
3. **`addCommentTicket`** — adiciona um comentario externo (type=0), que dispara o evento commented
4. **`resolveTicket`** — marca o ticket como Resolvido com comentario externo (commentType=0), registrando data e SLA
5. **`message`** — confirma ao cliente que o ticket foi resolvido
6. **`terminate`** — encerra o fluxo

```
busca_contato: searchTicket searchField="phone" searchValue="{{contact_number}}" associateToCurrentChat=true resultVariableName="tickets_contato"
trata: varCondition value="{{tickets_contato_count}}" {
  case tem_ticket conditionOperator=">" conditionValue="0" {
    comenta: addCommentTicket ticketId="{{tickets_contato_list[0].ticket_id}}" content="Atualizacao registrada pelo atendimento no chat." type=0
    resolve: resolveTicket ticketId="{{tickets_contato_list[0].ticket_id}}" comment="Problema resolvido durante o atendimento. Obrigado pelo contato!" commentType=0
    avisa: message text="Seu ticket {{tickets_contato_list[0].ticket_number}} foi marcado como resolvido."
    fim1: terminate
  }
  else {
    nada: message text="Nao encontrei tickets vinculados ao seu contato."
    fim2: terminate
  }
}
```

> **Resultado:** O ticket fica Resolvido com o comentario publico registrado, e o evento commented pode acionar a automacao configurada.

Arquivo para importar (`.ivr`): `automacoes-tickets-03-resolucao-com-comentario-externo-disparando-evento.ivr` · texto do fluxo (`.txt`): `automacoes-tickets-03-resolucao-com-comentario-externo-disparando-evento.txt`

### 4. Aguardar cliente, reabrir e corrigir vinculo do ticket compilado

Pergunta algo ao cliente (SLA pausado), reabre o ticket quando ele responde, corrige estagio/status e ajusta o vinculo do contato.

**Elementos usados:** `contactClientTicket` · `reopenTicket` · `changeStageTicket` · `changeStatusTicket` · `unlinkContactTicket` · `message` · `terminate`

1. **`contactClientTicket`** — move o ticket para Aguardando cliente (status 3) com comentario publico, pausando o SLA
2. **`reopenTicket`** — reabre o ticket resolvido, recalculando o prazo com o tempo que restava
3. **`changeStageTicket`** — move o ticket para o estagio informado em stage_id (dispara stageChanged)
4. **`changeStatusTicket`** — coloca o ticket de volta em Em andamento (newStatus=2)
5. **`unlinkContactTicket`** — remove o vinculo do contato atual quando ele estava incorreto
6. **`message`** — avisa o cliente que o ticket voltou a andar
7. **`terminate`** — encerra o fluxo

```
abre_espera: contactClientTicket ticketId="{{ticket_id}}" comment="Precisamos de uma foto do comprovante para dar sequencia."
avisa_cliente: message text="Seu ticket ficou aguardando retorno do cliente. Envie o comprovante por aqui."
reabre: reopenTicket ticketId="{{ticket_id}}" comment="Cliente retornou com a informacao solicitada."
volta_estagio: changeStageTicket ticketId="{{ticket_id}}" newStageId="{{stage_id}}"
volta_status: changeStatusTicket ticketId="{{ticket_id}}" newStatus="2"
corrige_vinculo: unlinkContactTicket ticketId="{{ticket_id}}" associateToCurrentContact=true
resumo: message text="Seu ticket voltou para atendimento e esta em andamento de novo."
fim: terminate
```

> **Resultado:** O ticket sai de aguardando cliente, volta a Em andamento no estagio correto e sem vinculo indevido de contato.

Arquivo para importar (`.ivr`): `automacoes-tickets-04-aguardar-cliente-reabrir-e-corrigir-vinculo-do-ticket.ivr` · texto do fluxo (`.txt`): `automacoes-tickets-04-aguardar-cliente-reabrir-e-corrigir-vinculo-do-ticket.txt`

## IA e assistentes

6 exemplo(s) · ver as fichas dos elementos deste grupo

### 1. Entregar o atendimento ao assistente de IA compilado

Passar a conversa para o assistente de IA assim que a triagem inicial termina.

**Elementos usados:** `message` · `aiAssistant` · `terminate`

1. **`message`** — avisa o cliente que a IA vai assumir o atendimento a partir dali.
2. **`aiAssistant`** — entrega o controle do atendimento ao assistente indicado em assistantId.
3. **`terminate`** — caminho padrao caso o assistente conclua sem pedir transferencia.

```
boas_vindas: message text="Ola {{chat_client_name}}! Voce esta na fila {{chat_fila}} e agora vou te ajudar por aqui."
entrega_ia: aiAssistant assistantId="12"
encerra: terminate reason="Atendimento conduzido pela IA"
```

> **Resultado:** Quem responde ao cliente passa a ser o assistente de IA; se ele concluir sozinho, o atendimento e encerrado com o motivo registrado.

Arquivo para importar (`.ivr`): `automacoes-ia-assistentes-01-entregar-o-atendimento-ao-assistente-de-ia.ivr` · texto do fluxo (`.txt`): `automacoes-ia-assistentes-01-entregar-o-atendimento-ao-assistente-de-ia.txt`

### 2. Assistente de IA devolve o atendimento ao humano compilado

Deixar a IA atender e, quando ela pedir ajuda, interromper e mandar a conversa para um atendente humano.

**Elementos usados:** `aiAssistant` · `aiStopAssistant` · `aiStopMessage` · `message` · `transfer`

1. **`aiAssistant`** — entrega o atendimento ao assistente e usa a porta transfer para devolver ao humano.
2. **`aiStopAssistant`** — interrompe a execucao do assistente quando ele mesmo conclui o atendimento.
3. **`aiStopMessage`** — cancela a mensagem que a IA estava prestes a enviar antes de passar para o humano.
4. **`message`** — avisa o cliente que um atendente humano vai continuar a conversa.
5. **`transfer`** — encaminha o atendimento para a fila humana.

```
entrega_ia: aiAssistant assistantId="12" { transfer -> volta_humano }
ia_concluiu: aiStopAssistant
fim_ia: terminate reason="Assistente concluiu"
volta_humano: aiStopMessage
avisa_cliente: message text="Um instante, {{chat_client_name}}. Vou te encaminhar para um atendente humano continuar."
vai_para_humano: transfer destinationType=2 destinationId="5"
```

> **Resultado:** Se a IA resolver, o atendimento termina registrado; se ela pedir transferencia, a mensagem pendente e cancelada e o cliente cai na fila humana com aviso.

Arquivo para importar (`.ivr`): `automacoes-ia-assistentes-02-assistente-de-ia-devolve-o-atendimento-ao-humano.ivr` · texto do fluxo (`.txt`): `automacoes-ia-assistentes-02-assistente-de-ia-devolve-o-atendimento-ao-humano.txt`

### 3. Solicitacao unica a um assistente especialista compilado

Pedir uma unica resposta a um assistente de IA, sem manter conversa, e usar o texto devolvido no fluxo.

**Elementos usados:** `aiAssistantSingleRequest` · `message` · `terminate`

1. **`aiAssistantSingleRequest`** — envia uma solicitacao pontual a um assistente e guarda a resposta em categoria_atendimento.
2. **`message`** — devolve ao cliente a classificacao recebida, mostrando que a resposta da IA foi usada.
3. **`terminate`** — encerra a automacao com o motivo registrado.

```
classifica: aiAssistantSingleRequest assistantId="7" message="Classifique a ultima mensagem do cliente em apenas uma palavra: duvida, reclamacao ou elogio." resultVariableName="categoria_atendimento"
confirma: message text="Registrei sua solicitacao na categoria {{categoria_atendimento}}. Obrigado!"
encerra: terminate reason="Classificacao concluida pela IA"
```

> **Resultado:** O cliente ve a classificacao gerada na hora e a variavel categoria_atendimento fica disponivel para o resto do fluxo.

Arquivo para importar (`.ivr`): `automacoes-ia-assistentes-03-solicitacao-unica-a-um-assistente-especialista.ivr` · texto do fluxo (`.txt`): `automacoes-ia-assistentes-03-solicitacao-unica-a-um-assistente-especialista.txt`

### 4. Adicionar contexto e provocar o assistente compilado

Enriquecer o contexto do assistente e faze-lo reagir como se o cliente tivesse mandado uma nova mensagem.

**Elementos usados:** `aiAddContextToAssistant` · `aiProvokeAssistant`

1. **`aiAddContextToAssistant`** — coloca dados do atendimento e do carrinho dentro do contexto do assistente.
2. **`aiProvokeAssistant`** — acrescenta uma instrucao ao contexto e dispara o processamento do assistente, como se fosse uma mensagem nova.

```
contexto: aiAddContextToAssistant context="Cliente {{chat_client_name}}, protocolo {{chat_protocol}}, carrinho de {{chat_cart_total}} em {{chat_cart_items_count}} itens."
provoca: aiProvokeAssistant context="Responda ao cliente confirmando os dados do carrinho e pergunte se pode fechar o pedido." -> end
```

> **Resultado:** A automacao termina aqui e o assistente, ja com o contexto enriquecido, responde ao cliente sozinho.

Arquivo para importar (`.ivr`): `automacoes-ia-assistentes-04-adicionar-contexto-e-provocar-o-assistente.ivr` · texto do fluxo (`.txt`): `automacoes-ia-assistentes-04-adicionar-contexto-e-provocar-o-assistente.txt`

### 5. Ler o documento ou a imagem do cliente com IA compilado

Interpretar um arquivo enviado pelo cliente com IA e usar o resultado para decidir o que responder.

**Elementos usados:** `aiProcessFile` · `varCondition` · `message` · `terminate`

1. **`aiProcessFile`** — manda o arquivo (ou o texto) para a IA com uma instrucao e guarda o retorno em dados_documento.
2. **`varCondition`** — testa se a IA devolveu algum dado, comparando a variavel com vazio.
3. **`message`** — confirma ao cliente o dado extraido ou pede um novo envio.
4. **`terminate`** — encerra o atendimento em cada um dos ramos.

```
le_documento: aiProcessFile model=0 instruction="Leia o documento enviado pelo cliente e responda em uma unica linha com o valor total e a data de vencimento." resultVariableName="dados_documento"
avalia: varCondition value="{{dados_documento}}" {
  case leu conditionOperator="!=" conditionValue="" {
    confirma: message text="Recebi seu documento. Identifiquei: {{dados_documento}}"
    encerra_ok: terminate reason="Documento processado pela IA"
  }
  else {
    pede_novo: message text="Nao consegui ler o documento. Pode enviar de novo em uma foto mais nitida?"
    encerra_falha: terminate reason="Documento nao legivel"
  }
}
```

> **Resultado:** Com documento legivel o cliente recebe os dados extraidos pela IA; caso contrario e convidado a reenviar. A variavel dados_documento pode ser reutilizada depois.

Arquivo para importar (`.ivr`): `automacoes-ia-assistentes-05-ler-o-documento-ou-a-imagem-do-cliente-com-ia.ivr` · texto do fluxo (`.txt`): `automacoes-ia-assistentes-05-ler-o-documento-ou-a-imagem-do-cliente-com-ia.txt`

### 6. Fechamento: audio com IA, documento e auditoria compilado

No fim do atendimento, gerar a despedida em audio, montar o resumo em documento, gravar o resultado para relatorios e pedir captura de tela e video do agente.

**Elementos usados:** `aiTts` · `message` · `generateDocumentFromTemplate` · `aiDefineAssistantResult` · `pmScreenshot` · `pmVideoCapture` · `terminate`

1. **`aiTts`** — converte o texto de despedida em audio e guarda o ID do arquivo em audio_despedida.
2. **`message`** — envia a mensagem com o audio gerado anexado, usando a variavel do arquivo.
3. **`generateDocumentFromTemplate`** — gera o documento do atendimento a partir de um modelo e guarda o ID em comprovante_id.
4. **`aiDefineAssistantResult`** — grava o resultado do atendimento da IA para estatistica (1 = sucesso).
5. **`pmScreenshot`** — pede ao app do agente uma captura da tela.
6. **`pmVideoCapture`** — pede ao app do agente uma gravacao de 30 segundos da tela.
7. **`terminate`** — encerra o atendimento com o motivo registrado.

```
despedida_audio: aiTts text="Obrigado por falar com a gente, {{chat_client_name}}. Seu protocolo e {{chat_protocol}}. Ate a proxima!" model="tts-1" voice="alloy" codec="opus" resultVariableName="audio_despedida"
envia_audio: message text="Segue em audio o resumo do seu atendimento:" fileChooseType=1 fileId="{{audio_despedida}}"
gera_doc: generateDocumentFromTemplate resultVariableName="comprovante_id" templateId=3
marca_resultado: aiDefineAssistantResult result=1
captura_tela: pmScreenshot fk_target_user="10"
grava_video: pmVideoCapture fk_target_user="10" duration=30
encerra: terminate reason="Atendimento concluido pela IA"
```

> **Resultado:** O cliente recebe a despedida em audio, o comprovante fica salvo, o atendimento ganha resultado "sucesso" nos relatorios e o app do agente registra captura e video de 30 segundos.

Arquivo para importar (`.ivr`): `automacoes-ia-assistentes-06-fechamento-audio-com-ia-documento-e-auditoria.ivr` · texto do fluxo (`.txt`): `automacoes-ia-assistentes-06-fechamento-audio-com-ia-documento-e-auditoria.txt`

## Telefonia (URA telefônica)

3 exemplo(s) · ver as fichas dos elementos deste grupo

### 1. Menu de voz com audio e leitura do teclado (URA telefonica) compilado

Na URA telefonica, tocar um menu em audio, esperar a tecla do cliente e desviar a chamada conforme a escolha.

**Elementos usados:** `callPlayAudio` · `callWaitClientReply` · `varCondition` · `callTransfer` · `callTerminate`

1. **`callPlayAudio`** — toca o audio do menu de opcoes e pode ser interrompido pela digitacao do cliente.
2. **`callWaitClientReply`** — para a automacao e aguarda a tecla digitada no telefone.
3. **`varCondition`** — avalia os digitos recebidos em call_digits e cria um ramo por opcao.
4. **`callTransfer`** — desvia a chamada para o numero correspondente a tecla pressionada.
5. **`callTerminate`** — derruba a chamada com hangup quando a opcao nao existe.

```
toca_menu: callPlayAudio fileChooseType=1 fileId="{{audio_menu_principal}}" stopOnUserInput=true
espera_tecla: callWaitClientReply
le_tecla: varCondition value="{{call_digits}}" {
  case vendas conditionOperator="=" conditionValue="1" {
    desvia_vendas: callTransfer destinationNumber="2001"
  }
  case suporte conditionOperator="=" conditionValue="2" {
    desvia_suporte: callTransfer destinationNumber="2002"
  }
  else {
    opcao_invalida: callPlayAudio fileChooseType=1 fileId="{{audio_opcao_invalida}}"
    derruba: callTerminate reason="Opcao invalida"
  }
}
```

> **Resultado:** Digitando 1 ou 2 o cliente e desviado para o ramal certo; qualquer outra tecla toca um aviso e a chamada e encerrada com hangup.

Arquivo para importar (`.ivr`): `automacoes-telefonia-01-menu-de-voz-com-audio-e-leitura-do-teclado-ura-telefonica.ivr` · texto do fluxo (`.txt`): `automacoes-telefonia-01-menu-de-voz-com-audio-e-leitura-do-teclado-ura-telefonica.txt`

### 2. Desviar conforme a tecla e enviar DTMF ao PABX de destino (URA telefonica) compilado

Na URA telefonica, ler a tecla, repassar um DTMF para o PABX de destino e so depois completar a chamada.

**Elementos usados:** `callPlayAudio` · `callWaitClientReply` · `sentDTMF` · `callTransfer` · `callTerminate`

1. **`callPlayAudio`** — toca o audio do menu e (por nao ser interrompivel) deixa a mensagem terminar.
2. **`callWaitClientReply`** — aguarda a tecla digitada pelo cliente.
3. **`sentDTMF`** — envia o DTMF configurado no elemento, guiando o menu do PABX de destino antes de completar a chamada.
4. **`callTransfer`** — desvia a chamada para o destino conforme a tecla.
5. **`callTerminate`** — encerra a chamada com hangup no ramo de opcao invalida.

```
toca_menu: callPlayAudio fileChooseType=1 fileId="{{audio_menu_principal}}" stopOnUserInput=false
espera: callWaitClientReply
decide: varCondition value="{{call_digits}}" {
  case comercial conditionOperator="=" conditionValue="1" {
    desvia_comercial: callTransfer destinationNumber="2100"
  }
  case financeiro conditionOperator="=" conditionValue="2" {
    envia_dtmf: sentDTMF
    desvia_financeiro: callTransfer destinationNumber="2200"
  }
  else {
    despedida: callPlayAudio fileChooseType=1 fileId="{{audio_despedida}}"
    derruba: callTerminate reason="Opcao invalida"
  }
}
```

> **Resultado:** A tecla 1 desvia direto para o comercial; a tecla 2 envia o DTMF e desvia para o financeiro; sem escolha valida a chamada e derrubada.

Arquivo para importar (`.ivr`): `automacoes-telefonia-02-desviar-conforme-a-tecla-e-enviar-dtmf-ao-pabx-de-destino-ur.ivr` · texto do fluxo (`.txt`): `automacoes-telefonia-02-desviar-conforme-a-tecla-e-enviar-dtmf-ao-pabx-de-destino-ur.txt`

### 3. Encerrar a chamada com hangup (URA telefonica) compilado

Na URA telefonica, tocar um aviso e encerrar a ligacao com hangup.

**Elementos usados:** `callPlayAudio` · `callTerminate`

1. **`callPlayAudio`** — toca o audio de fora do horario na chamada.
2. **`callTerminate`** — encerra a chamada com hangup e registra o motivo.

```
avisa_fechado: callPlayAudio fileChooseType=1 fileId="{{audio_fora_horario}}" stopOnUserInput=true
encerra_chamada: callTerminate reason="Fora do horario de atendimento"
```

> **Resultado:** O cliente ouve o aviso e a ligacao e encerrada imediatamente com hangup.

Arquivo para importar (`.ivr`): `automacoes-telefonia-03-encerrar-a-chamada-com-hangup-ura-telefonica.ivr` · texto do fluxo (`.txt`): `automacoes-telefonia-03-encerrar-a-chamada-com-hangup-ura-telefonica.txt`

## Pesquisas, formulários e WebChat

5 exemplo(s) · ver as fichas dos elementos deste grupo

### 1. Pesquisa de satisfacao na despedida do atendimento compilado

Encerrar o atendimento e enviar ao cliente a pesquisa de satisfacao com um botao de resposta.

**Elementos usados:** `sendSurveyFormMessage` · `message` · `terminate`

1. **`message`** — agradece o contato e informa que o atendimento foi finalizado.
2. **`sendSurveyFormMessage`** — envia a mensagem de pesquisa vinculada ao atendimento atual, com o botao Responder pesquisa e validade de 7 dias.
3. **`terminate`** — encerra o atendimento.

```
despedida: message text="Obrigado pelo contato, {{chat_client_name}}! Seu atendimento {{chat_protocol}} foi finalizado."
convite: sendSurveyFormMessage surveyId=1 text="Sua opiniao e muito importante para melhorarmos. Pode avaliar o atendimento?" buttonText="Responder pesquisa" expirationDays=7
fim: terminate reason="Atendimento finalizado com convite de pesquisa"
```

> **Resultado:** O cliente ve a mensagem de despedida e, logo abaixo, o cartao da pesquisa com o botao Responder pesquisa.

Arquivo para importar (`.ivr`): `automacoes-pesquisas-webchat-01-pesquisa-de-satisfacao-na-despedida-do-atendimento.ivr` · texto do fluxo (`.txt`): `automacoes-pesquisas-webchat-01-pesquisa-de-satisfacao-na-despedida-do-atendimento.txt`

### 2. Link publico de pesquisa, submissao e perguntas ocultas compilado

Gerar o link publico da pesquisa, envia-lo ao cliente e registrar/complementar a resposta com dados internos.

**Elementos usados:** `generateSurveyFormLink` · `submitSurveyFormResponse` · `editSurveyFormResponse` · `message` · `terminate`

1. **`message`** — avisa que vai gerar o link da pesquisa.
2. **`generateSurveyFormLink`** — gera a URL publica da pesquisa publicada e grava em survey_form_link, vinculando o atendimento ({{chat_id}}) e a fila ({{chat_fila}}).
3. **`message`** — envia o link ao cliente.
4. **`submitSurveyFormResponse`** — registra a resposta direto pelo fluxo, mapeando as perguntas 12 e 13, sem o cliente abrir o link.
5. **`editSurveyFormResponse`** — preenche as perguntas ocultas (nota interna 21 e classificacao 22) da resposta recem-criada.
6. **`terminate`** — encerra o atendimento.

```
inicio: message text="Vou gerar o link da sua pesquisa de satisfacao."
gera: generateSurveyFormLink surveyId=1 varName="survey_form_link" expirationDays=7 chatIdVar="{{chat_id}}" queueIdVar="{{chat_fila}}"
envia: message text="Responda a pesquisa por este link: {{survey_form_link}}"
registra: submitSurveyFormResponse surveyId=1 bindings=[{"fk_question":12,"varExpr":"5"},{"fk_question":13,"varExpr":"Atendimento rapido e resolutivo"}] resultVarName="pesquisa_ok" chatIdVar="{{chat_id}}" queueIdVar="{{chat_fila}}"
ocultas: editSurveyFormResponse responseIdVar="{{pesquisa_ok_response_id}}" bindings=[{"fk_question":21,"valueExpr":"10"},{"fk_question":22,"valueExpr":"Resolvido no primeiro contato"}]
fim: terminate reason="Pesquisa enviada e registrada"
```

> **Resultado:** O cliente recebe o link publico; a resposta e registrada e as perguntas ocultas (nota interna e classificacao) ficam preenchidas para o time.

Arquivo para importar (`.ivr`): `automacoes-pesquisas-webchat-02-link-publico-de-pesquisa-submissao-e-perguntas-ocultas.ivr` · texto do fluxo (`.txt`): `automacoes-pesquisas-webchat-02-link-publico-de-pesquisa-submissao-e-perguntas-ocultas.txt`

### 3. Formulario personalizado e fluxo de formularios multi-etapas compilado

Enviar ao visitante do WebChat um formulario personalizado e um fluxo multi-etapas, e apoiar o atendente com formularios.

**Elementos usados:** `sendForm` · `sendFormFlow` · `showForm` · `showFormSync` · `message` · `terminate`

1. **`message`** — abre a conversa pedindo a atualizacao do cadastro.
2. **`sendForm`** — envia um formulario personalizado ao visitante, com o telefone ja pre-preenchido.
3. **`sendFormFlow`** — envia um fluxo de formularios multi-etapas para completar os dados.
4. **`showFormSync`** — exibe ao atendente o formulario de conferencia e aguarda o preenchimento (ate 300s), gravando o resultado em dados_conferidos.
5. **`showForm`** — mostra ao atendente o fluxo de formularios pre-cadastrado para o ajuste final.
6. **`message`** — agradece e confirma o registro.
7. **`terminate`** — encerra o atendimento.

```
abre: message text="Vamos atualizar seu cadastro, {{chat_client_name}}."
form: sendForm formId=1 bodyText="Toque no botao para preencher seus dados." buttonText="Abrir formulario" headerText="Atualizacao de cadastro" footerText="Leva menos de 1 minuto" preFilledData.telefone="{{chat_client_number}}"
etapas: sendFormFlow flowId=1 bodyText="Agora complete as etapas restantes." buttonText="Continuar"
confere: showFormSync type=0 formId=2 resultVariableName="dados_conferidos" timeout=300
painel: showForm type=2 flowId=1 preFilledData.protocolo="{{chat_protocol}}"
avisa: message text="Obrigado! Registramos suas informacoes."
fim: terminate reason="Cadastro atualizado"
```

> **Resultado:** O visitante preenche o formulario e o fluxo multi-etapas; o atendente confere os dados num formulario antes de finalizar.

Arquivo para importar (`.ivr`): `automacoes-pesquisas-webchat-03-formulario-personalizado-e-fluxo-de-formularios-multi-etapas.ivr` · texto do fluxo (`.txt`): `automacoes-pesquisas-webchat-03-formulario-personalizado-e-fluxo-de-formularios-multi-etapas.txt`

### 4. Cartao de informacao exibido e depois removido compilado

Abrir um cartao de informacao para o atendimento, anexa-lo a uma mensagem e remove-lo em seguida.

**Elementos usados:** `addInformationCard` · `sendInformationCard` · `addInformationCardToMessage` · `removeInformationCardFromMessage` · `removeInformationCard` · `showInformationDialog` · `message` · `terminate`

1. **`addInformationCard`** — adiciona a lateral do atendimento o cartao Resumo do pedido.
2. **`sendInformationCard`** — envia a mensagem de cartao de informacao ao visitante do WebChat V2.
3. **`message`** — orienta o cliente a conferir o cartao.
4. **`showInformationDialog`** — avisa o atendente (sem esperar resposta) de que o cartao foi exibido.
5. **`addInformationCardToMessage`** — anexa um cartao dinamico a mensagem do atendimento.
6. **`removeInformationCardFromMessage`** — remove o cartao anexado aquela mensagem.
7. **`removeInformationCard`** — remove o cartao da lateral do atendimento.
8. **`terminate`** — encerra o atendimento.

```
prepara: addInformationCard type=0 cardId="resumo_pedido" sessionId="{{chat_id}}" sessionName="Resumo do pedido"
mostra: sendInformationCard type=0 cardId="resumo_pedido"
contexto: message text="Confira o resumo do seu pedido no cartao ao lado."
avisaAgente: showInformationDialog title="Cartao exibido" text="O cartao Resumo do pedido foi aberto para o atendimento {{chat_protocol}}."
anexa: addInformationCardToMessage messageId="{{chat_id}}" dynamicCardVarName="{{dynamic_card_data}}"
desanexa: removeInformationCardFromMessage messageId="{{chat_id}}"
remove: removeInformationCard cardId="resumo_pedido" sessionId="{{chat_id}}"
fim: terminate reason="Cartao exibido e removido"
```

> **Resultado:** O cliente ve o cartao ao lado da conversa e o atendente recebe o aviso; ao final o cartao e a anexacao sao removidos.

Arquivo para importar (`.ivr`): `automacoes-pesquisas-webchat-04-cartao-de-informacao-exibido-e-depois-removido.ivr` · texto do fluxo (`.txt`): `automacoes-pesquisas-webchat-04-cartao-de-informacao-exibido-e-depois-removido.txt`

### 5. WebChat V2: notificacoes push, migracao e confirmacao do atendente compilado

Pedir permissao de notificacao push, gerar o link de migracao para o WebChat V2 e confirmar o encerramento com o atendente.

**Elementos usados:** `requestPushPermission` · `generateWebchatMigrationLink` · `showConfirmationDialogSync` · `message` · `terminate`

1. **`requestPushPermission`** — envia ao visitante um botao que abre o dialogo de notificacoes (Relacionamento e Ofertas).
2. **`generateWebchatMigrationLink`** — gera um link efemero de uso unico para migrar o atendimento para a fila WebChat V2 e grava em webchat_migration_link (validade 60 min).
3. **`message`** — envia o link de migracao ao cliente.
4. **`showConfirmationDialogSync`** — pergunta ao atendente se pode encerrar e grava a resposta em migracao_confirmada.
5. **`terminate`** — encerra o atendimento.

```
push: requestPushPermission bodyText="Quer receber o andamento do seu pedido por notificacao?" buttonText="Ativar notificacoes"
gera: generateWebchatMigrationLink queueId=26 varName="webchat_migration_link" ttlMinutes=60
envia: message text="Continue seu atendimento pelo nosso WebChat: {{webchat_migration_link}}"
confirma: showConfirmationDialogSync title="Confirmar migracao" text="O cliente foi convidado a migrar para o WebChat V2. Podemos encerrar este atendimento?" cancelButtonText="Nao" confirmButtonText="Sim" confirmButtonColor="success" resultVariableName="migracao_confirmada" timeout=300
fim: terminate reason="Convidado a migrar para o WebChat V2"
```

> **Resultado:** O visitante ativa (ou nao) as notificacoes, recebe o link de migracao e o atendente confirma o encerramento.

Arquivo para importar (`.ivr`): `automacoes-pesquisas-webchat-05-webchat-v2-notificacoes-push-migracao-e-confirmacao-do-atend.ivr` · texto do fluxo (`.txt`): `automacoes-pesquisas-webchat-05-webchat-v2-notificacoes-push-migracao-e-confirmacao-do-atend.txt`

## Integrações, webhooks e extensões

2 exemplo(s) · ver as fichas dos elementos deste grupo

### 1. Consultar uma API externa, decidir pelo status e avisar a extensao compilado

Consultar o status de um pedido numa API externa, ramificar pelo codigo HTTP e publicar o resultado no canal de uma extensao instalada.

**Elementos usados:** `request` · `varCondition` · `publishToExtension` · `message` · `terminate`

1. **`request`** — faz um GET no endpoint externo e guarda a resposta em variaveis com o prefixo pedido (pedido_status, pedido.*).
2. **`varCondition`** — ramifica por expressao: se pedido_status == 200 segue o caminho de sucesso, senao o de falha.
3. **`message`** — confirma ao cliente que o pedido foi consultado.
4. **`publishToExtension`** — publica no canal da extensao painel-pedidos, no topico pedido_atualizado, avisando os agentes para recarregar os dados.
5. **`terminate`** — encerra o atendimento pelos dois caminhos.

```
consulta: request dataType="json" method="get" url="https://api.exemplo.com/pedidos/{{chat_protocol}}" varPrefix="pedido"
checa: varCondition {
  case ok conditionOperator="expression" conditionValue="pedido_status == 200" {
    bom: message text="Seu pedido foi consultado com sucesso."
    avisa: publishToExtension installId="painel-pedidos" topic="pedido_atualizado" target="type:agent" payload="{\"chatId\": \"{{chat_id}}\"}"
    f1: terminate reason="Pedido consultado"
  }
  else {
    ruim: message text="Nao consegui consultar seu pedido agora. Vou encaminhar para um atendente."
    f2: terminate reason="Falha na consulta"
  }
}
```

> **Resultado:** Se a API responde 200, o cliente ve a confirmacao e a extensao painel-pedidos recebe o aviso; senao o cliente e orientado.

Arquivo para importar (`.ivr`): `automacoes-integracoes-01-consultar-uma-api-externa-decidir-pelo-status-e-avisar-a-ext.ivr` · texto do fluxo (`.txt`): `automacoes-integracoes-01-consultar-uma-api-externa-decidir-pelo-status-e-avisar-a-ext.txt`

### 2. Responder a um webhook com JSON e gerar QR Code de um link compilado

Responder a uma captura de webhook com um JSON de confirmacao e gerar o QR Code de um link de acompanhamento.

**Elementos usados:** `webhookReply` · `generateQrCode` · `message` · `terminate`

1. **`webhookReply`** — define a resposta HTTP enviada a quem chamou o webhook: status 200 e um JSON de confirmacao com o protocolo.
2. **`generateQrCode`** — gera o QR Code do link de acompanhamento e guarda o ID do arquivo em qrcode_file_id.
3. **`message`** — avisa o cliente que o QR Code foi enviado.
4. **`terminate`** — encerra o atendimento.

```
responde: webhookReply httpStatus=200 contentType="application/json" content="{\"status\":\"ok\",\"protocolo\":\"{{chat_protocol}}\"}"
qrcode: generateQrCode content="https://exemplo.com/acompanhar/{{chat_protocol}}" resultVariableName="qrcode_file_id"
envia: message text="Segue o QR Code para acompanhar seu pedido."
fim: terminate reason="Webhook respondido e QR Code gerado"
```

> **Resultado:** Quem chamou o webhook recebe o JSON {"status":"ok",...} e o cliente recebe o QR Code do link de acompanhamento.

Arquivo para importar (`.ivr`): `automacoes-integracoes-02-responder-a-um-webhook-com-json-e-gerar-qr-code-de-um-link.ivr` · texto do fluxo (`.txt`): `automacoes-integracoes-02-responder-a-um-webhook-com-json-e-gerar-qr-code-de-um-link.txt`

## Tarefas, instâncias e administração

4 exemplo(s) · ver as fichas dos elementos deste grupo

### 1. Tarefa de acompanhamento ao final do atendimento e alerta a supervisao compilado

Ao encerrar o atendimento, criar a tarefa de retorno ao cliente e uma tarefa de monitoria para a supervisao.

**Elementos usados:** `createTask` · `message` · `terminate`

1. **`message`** — informa que vai registrar o acompanhamento.
2. **`createTask`** — cria a tarefa de retorno ao cliente, com acao Ligacao, vencimento para amanha e uma pessoa responsavel.
3. **`createTask`** — cria a tarefa de monitoria para a supervisao (responsaveis 15 e 18) com o observador 10 - esse e o alerta a supervisao.
4. **`terminate`** — encerra o atendimento.

```
fecha: message text="Encerrando o atendimento {{chat_protocol}}."
tarefa: createTask action=1 title="Retornar ligacao ao cliente {{chat_client_name}}" description="Acompanhar o atendimento {{chat_protocol}}." dueDate=1 associateToCurrentContact=true selectionMode=1 responsiblesIds=["12"]
monitoria: createTask action=0 title="Monitorar atendimento {{chat_protocol}}" description="Alerta a supervisao: revisar este atendimento." dueDate=0 selectionMode=1 responsiblesIds=["15","18"] watchersIds=["10"] tags=["monitoria"]
fim: terminate reason="Tarefas de acompanhamento e alerta criadas"
```

> **Resultado:** Ficam criadas a tarefa de retorno (para o atendente) e a tarefa de monitoria (para a supervisao).

Arquivo para importar (`.ivr`): `automacoes-admin-01-tarefa-de-acompanhamento-ao-final-do-atendimento-e-alerta-a-.ivr` · texto do fluxo (`.txt`): `automacoes-admin-01-tarefa-de-acompanhamento-ao-final-do-atendimento-e-alerta-a-.txt`

### 2. Concluir a tarefa de acompanhamento compilado

Marcar como concluida a tarefa de acompanhamento quando o cliente retorna o contato.

**Elementos usados:** `markTaskAsDone` · `message` · `terminate`

1. **`message`** — registra que o cliente retornou.
2. **`markTaskAsDone`** — marca a tarefa 36 como concluida.
3. **`message`** — confirma a conclusao.
4. **`terminate`** — encerra o atendimento.

```
retorno: message text="Registrando o retorno do cliente {{chat_client_name}}."
conclui: markTaskAsDone taskId="36"
avisa: message text="Tarefa de acompanhamento concluida."
fim: terminate reason="Tarefa concluida"
```

> **Resultado:** A tarefa de acompanhamento sai da lista de pendentes.

Arquivo para importar (`.ivr`): `automacoes-admin-02-concluir-a-tarefa-de-acompanhamento.ivr` · texto do fluxo (`.txt`): `automacoes-admin-02-concluir-a-tarefa-de-acompanhamento.txt`

### 3. Provisionar instancia de um cliente (somente instancia de revenda) compilado

Criar a instancia de um cliente, atualizar o plano e os dados de contato. So existe em instancia de revenda (parceiro).

**Elementos usados:** `createInstance` · `updateInstance` · `editInstanceContactDetails` · `message` · `terminate`

1. **`createInstance`** — cria a instancia do cliente com nome, documento e plano (so instancia de revenda).
2. **`updateInstance`** — atualiza o plano e os extras (agentes e armazenamento) da instancia (so instancia de revenda).
3. **`editInstanceContactDetails`** — edita os contatos da instancia (so instancia de revenda).
4. **`terminate`** — encerra o atendimento.

```
aviso: message text="Provisionando a instancia do cliente {{chat_client_name}}."
cria: createInstance instance.name="Cliente {{chat_client_name}}" instance.document="{{contact_document}}" instance.planId="profissional" instance.contact.clientName="{{chat_client_name}}" instance.contact.contactPhone1="{{chat_client_number}}" instance.contact.contactMail1="{{chat_client_email}}" resultVariablePrefix="nova"
plano: updateInstance instanceId="4321" planId="enterprise" extraAgents="5" extraStorage="10"
contato: editInstanceContactDetails instanceId="4321" contact.clientName="{{chat_client_name}}" contact.contactPhone1="{{chat_client_number}}" contact.contactMail1="{{chat_client_email}}"
fim: terminate reason="Instancia provisionada"
```

> **Resultado:** A instancia do cliente fica criada, com plano e contatos atualizados. Recurso exclusivo de instancia de revenda.

Arquivo para importar (`.ivr`): `automacoes-admin-03-provisionar-instancia-de-um-cliente-somente-instancia-de-rev.ivr` · texto do fluxo (`.txt`): `automacoes-admin-03-provisionar-instancia-de-um-cliente-somente-instancia-de-rev.txt`

### 4. Manutencao de instancias (somente instancia de revenda) compilado

Localizar uma instancia e executar as rotinas de bloqueio, reinicio, desbloqueio, exclusao e reativacao. So existe em instancia de revenda (parceiro).

**Elementos usados:** `searchInstance` · `blockInstance` · `restartInstance` · `restartInstanceContainer` · `unblockInstance` · `markInstanceForExclusion` · `reactivateInstance` · `terminate`

1. **`searchInstance`** — localiza a instancia pelo ID e disponibiliza o resultado no prefixo inst (so instancia de revenda).
2. **`blockInstance`** — bloqueia a instancia (so instancia de revenda).
3. **`restartInstance`** — reinicia a instancia (so instancia de revenda).
4. **`restartInstanceContainer`** — reinicia o container da instancia (so instancia de revenda).
5. **`unblockInstance`** — desbloqueia a instancia (so instancia de revenda).
6. **`markInstanceForExclusion`** — marca a instancia para exclusao (so instancia de revenda).
7. **`reactivateInstance`** — reativa a instancia marcada para exclusao (so instancia de revenda).
8. **`terminate`** — encerra o atendimento.

```
localiza: searchInstance searchField="id" searchValue="4321" resultVariablePrefix="inst"
bloqueia: blockInstance instanceId="4321"
reinicia: restartInstance instanceId="4321"
container: restartInstanceContainer instanceId="4321"
desbloqueia: unblockInstance instanceId="4321"
exclui: markInstanceForExclusion instanceId="4321"
reativa: reactivateInstance instanceId="4321"
fim: terminate reason="Manutencao de instancia concluida"
```

> **Resultado:** A instancia passa pelas rotinas de manutencao e volta ativa. Recurso exclusivo de instancia de revenda.

Arquivo para importar (`.ivr`): `automacoes-admin-04-manutencao-de-instancias-somente-instancia-de-revenda.ivr` · texto do fluxo (`.txt`): `automacoes-admin-04-manutencao-de-instancias-somente-instancia-de-revenda.txt`

---

# Mensagens e conteúdo

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-mensagens.html*

**Resumo.** O que o cliente vê: textos, perguntas, botões e listas. (15 elementos)

O que o cliente vê: textos, perguntas, botões e listas.

| Elemento | O que faz |
|---|---|
| message | Envia uma mensagem para o cliente. Não aguarda resposta e segue para o próximo elemento imediatamente. |
| info | Adiciona uma mensagem de informação ao atendimento. A mensagem de informação só poderá ser vista pelo atendente. |
| question | Enviar uma mensagem com uma pergunta para o cliente. Interrompe o fluxo de execução da URA até que o cliente envie uma nova mensagem. |
| options | Envia uma mensagem com múltiplas opções para o cliente e segue o fluxo de execução de acordo com a opção escolhida pelo cliente. |
| url | Envia uma mensagem com um botão de ação para o cliente. O botão pode ser uma URL ou um dado para ser copiado. Em fila Telegram vale para o t |
| requestLocation | Envia uma mensagem solicitando que o cliente compartilhe sua localização. |
| sendMail | Envia um e-mail para o cliente com base em um modelo pré-cadastrado. |
| sendTemplate | Envia um template de mensagem pré aprovada para o cliente. |
| sendFlow | Envia uma mensagem com um Whatsapp Flow pré-aprovado para o cliente. |
| clearFlowDataFromMessage | Limpa os dados da resposta de um Whatsapp Flow da mensagem mais recente recebida, excluindo inclusive do banco de dados. |
| changeMessageVisualGroup | Altera o grupo de visualização (fk_visualgroup) de uma mensagem do chat atual, restringindo quem pode vê-la. Somente mensagens do próprio at |
| cancelMessage | Interrompe o envio de uma mensagem que será enviada. |
| replyComment | Responde a um comentário recebido em uma publicação do instagram. |
| shareContact | Compartilha um contato com o cliente, enviando seus dados na forma de uma mensagem. |
| sendWaGroupMessage | Envia uma mensagem a um GRUPO do WhatsApp em nome do sistema (sem o nome de um agente). Não depende de atendimento: roda em URA e em automaç |

### message

Envia uma mensagem para o cliente. Não aguarda resposta e segue para o próximo elemento imediatamente.

> Quando utilizado em uma automação, é necessário que um atendimento esteja associado a essa. Caso nenhum atendimento esteja associado a automação, esse elemento será ignorado. Pode acompanhar botões de resposta rápida (campo buttons da MessageConfig). Diferente do elemento options, esses botões NÃO interrompem o fluxo: a mensagem é enviada com os botões e o fluxo segue imediatamente para o próximo elemento, sem aguardar a escolha do cliente. São úteis para enviar respostas rápidas em que não se aguarda retorno, ou cujo retorno virá de forma assíncrona em outro atendimento. Máximo de 3 botões. Os botões só são enviados em filas Webchat, WAGS, WA Cloud API, WA Dialog, WA Dialog Cloud, WA Smarte, FB e IG; nas demais filas apenas o texto é enviado. ENVIO FORA DO ATENDIMENTO DO FLUXO (campos opcionais da MessageConfig; vazios = comportamento acima): - chatId: envia em OUTRO atendimento aberto (por exemplo o aberto por openChat sem associar, ou um item da lista do queueChats). O fluxo não espera resposta dele. Em fila oficial com a janela de 24 horas fechada nada é enviado (WINDOW_CLOSED). - phoneNumber (com countryCode e, opcionalmente, queueId; vazio = fila do fluxo): envia para um NÚMERO sem abrir atendimento. Filas aceitas: WhatsApp não oficial e oficiais; Telegram e demais canais recusam (QUEUE_TYPE_UNSUPPORTED). Se já houver atendimento aberto para o número, actionWhenOpen decide: 0 envia nele, 1 não envia (CHAT_OPEN). Sem atendimento aberto: em fila OFICIAL só envia com a janela de 24 horas do número aberta (senão WINDOW_CLOSED; fora da janela use sendTemplate); em fila NÃO OFICIAL a mensagem entra na fila de disparo (a mesma das mensagens enviadas pela API), que respeita o ritmo de envio e confere se o número tem WhatsApp — ela sai logo depois, não na hora, e isso protege o número contra bloqueio por disparo em massa. Os botões são enviados também sem atendimento. - Fila NÃO OFICIAL que autenticou (conectou ou reconectou) há menos de 5 minutos: nada é enviado nem enfileirado — nem mesmo num atendimento já aberto para o número — e o erro é QUEUE_NOT_READY; trate o erro ou tente de novo mais tarde. - Com chatId ou phoneNumber o elemento roda também em automação sem atendimento associado. Na aba "Testar" nada é enviado (VIRTUAL_CHAT). - resultVariableName (opcional) recebe o ID da mensagem (ou do registro enfileirado), resultVariableName + "_status" recebe SENT ou QUEUED e resultVariableName + "_error" o código da recusa ("" em sucesso). Só recusas locais voltam ao fluxo: uma falha posterior do provedor não volta. VÍNCULO INTERNO COM PRODUTOS (campo opcional productIds): um ID de produto, lista de IDs separados por vírgula ("5,7"), array de números ou variável que resolva para um desses formatos. Os IDs viram o atalho "Ver produto(s)" no painel do atendente, para ele abrir o cadastro do item a partir da conversa. A mensagem enviada ao cliente continua sendo a mensagem de texto comum — não vira mensagem de produto em canal nenhum. Use quando a resposta da automação recomenda produtos que o atendente precisa enxergar (ex.: IDs vindos de um webhook de ERP). IDs inexistentes são descartados com aviso na depuração; se nenhum resolver, a mensagem sai sem vínculo. Vazio/omitido = sem vínculo. Esses campos valem só para o elemento message: info, question e requestLocation não os têm.

**No editor, escolha:** *Enviar mensagem* **Disponível em:** Todos **Tipo interno:** **Config padrão:** `{"nextElementId":"","text":"","fileChooseType":0,"fileId":"","buttons":[]}`

**Como se escreve:** `meu_rotulo: message`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma |
| `text` | `string` |  | Texto da mensagem que será enviada. Pode-se utilizar variáveis no conteúdo, exemplo: "Olá {{chat_client_name}}, como posso ajudar?" |
| `fileChooseType` | `0 \| 1` |  | Tipo de processo de escolha do arquivo pelo usuário durante a configuração do elemento. 0 - Será apresentada uma lista de seleção de arquivos com os arquivos da galeria, 1 - Caixa de texto, para que digite o ID ou variável contendo o ID. |
| `text` | `string` | sim | Texto exibido no botão de resposta rápida. Pode-se utilizar variáveis, exemplo: "Falar com {{chat_agent_name}}". Tamanho máximo de 30 caracteres. |

### info

Adiciona uma mensagem de informação ao atendimento. A mensagem de informação só poderá ser vista pelo atendente.

**No editor, escolha:** *Mensagem de informação* **Disponível em:** Todos **Tipo interno:** `3` **Config padrão:** `{"nextElementId":"","text":"","fileChooseType":0,"fileId":""}`

**Como se escreve:** `meu_rotulo: info`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma |
| `text` | `string` |  | Texto da mensagem que será enviada. Pode-se utilizar variáveis no conteúdo, exemplo: "Olá {{chat_client_name}}, como posso ajudar?" |
| `fileChooseType` | `0 \| 1` |  | Tipo de processo de escolha do arquivo pelo usuário durante a configuração do elemento. 0 - Será apresentada uma lista de seleção de arquivos com os arquivos da galeria, 1 - Caixa de texto, para que digite o ID ou variável contendo o ID. |

### question

Enviar uma mensagem com uma pergunta para o cliente. Interrompe o fluxo de execução da URA até que o cliente envie uma nova mensagem.

> Salva o conteúdo da mensagem enviada pelo cliente em uma variável.

**No editor, escolha:** *Enviar pergunta* **Disponível em:** Todos **Tipo interno:** `1` **Config padrão:** `{"nextElementId":"","text":"","fileChooseType":0,"fileId":"","varName":"","validate":0,"validateError":""}`

**Como se escreve:** `meu_rotulo: question varName="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `varName` | `string` | sim | Nome da variável que irá armazenar a resposta do cliente |
| `validate` | `0 \| 1 \| 2 \| 3 \| 4` |  | Se a resposta do cliente deve ser validada. 0 - Não validar, 1 - Validar CPF / CNPJ, 2 - Validar e-mail, 3 - Validar telefone, 4 - Validar número |

### options

Envia uma mensagem com múltiplas opções para o cliente e segue o fluxo de execução de acordo com a opção escolhida pelo cliente.

> Interrompe o fluxo de execução da URA até que o cliente envie uma nova mensagem com uma das opções. Caso nenhum atendimento esteja associado a automação, esse elemento será ignorado.

**No editor, escolha:** *Enviar múltiplas opções* **Disponível em:** Todos **Tipo interno:** `2` **Config padrão:** `{"nextElementId":"","text":"","fileChooseType":0,"fileId":"","type":0,"btnText":"","errorRetryCount":0,"errorRetryMessage":"","options":[]}`

**Como se escreve:** `meu_rotulo: options type=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo) Ramos: cada item de `options` vira um bloco `case`, e a saída padrão do elemento vira `else`: meu_rotulo: options { case id_do_ramo text="..." -> destino else -> destino_padrao }

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma quando a resposta do usuário não corresponder a nenhuma opção e o número de retentativas for excedido |
| `type` | `OptionsConfigType` | sim | Tipo de opções que serão enviadas para o cliente |
| `btnText` | `string` |  | Texto do botão de exibição da lista de opções. Só deve ser preenchido quando o type for 2 (list). Pode-se utilizar variáveis no conteúdo do botão, exemplo: "Selecione uma opção {{chat_client_name}}" |
| `errorRetryCount` | `number` |  | Número de tentativas que o cliente tem para enviar uma resposta válida. Caso o cliente não envie uma resposta válida após o número de tentativas, o fluxo seguirá para o nextElementId. Se 0 ou negativo, o fluxo seguirá para o nextElementId após a primeira resposta inválida. |
| `errorRetryMessage` | `string` |  | Mensagem que será enviada ao cliente caso a resposta não seja válida. Pode-se utilizar variáveis no conteúdo, exemplo: "Por favor, selecione uma opção válida {{chat_client_name}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma |
| `text` | `string` |  | Texto da mensagem que será enviada. Pode-se utilizar variáveis no conteúdo, exemplo: "Olá {{chat_client_name}}, como posso ajudar?" |
| `fileChooseType` | `0 \| 1` |  | Tipo de processo de escolha do arquivo pelo usuário durante a configuração do elemento. 0 - Será apresentada uma lista de seleção de arquivos com os arquivos da galeria, 1 - Caixa de texto, para que digite o ID ou variável contendo o ID. |
| `id` | `string` | sim | ID da opção |
| `text` | `string` | sim | Texto da opção que será exibido para o cliente. Pode-se utilizar variáveis no conteúdo, exemplo: "Opção 1 - {{chat_client_name}}". Se o elemento for do tipo text, esse mesmo texto deve ser repetido no corpo da mensagem. Se for do tipo button, o tamanho máximo desse texto é 30 caracteres. |
| `description` | `string` |  | Descrição da opção. Só deve ser preenchido caso o type seja 2 (list). Pode-se utilizar variáveis no conteúdo, exemplo: "Descrição da opção 1 - {{chat_client_name}}" |
| `buttonId` | `string` |  | ID da opção que será enviado para o cliente. O ID da opção selecionada pelo cliente será disponibilizado como uma variável caso o cliente pressione algum botão. Pode-se utilizar variáveis no conteúdo, exemplo: "{{option_id}}" |
| `alternativeTexts` | `string[]` |  | Lista de textos alternativos que o cliente pode enviar para selecionar essa opção. Não se pode utilizar variáveis. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado caso essa opção seja selecionada |

### url

Envia uma mensagem com um botão de ação para o cliente. O botão pode ser uma URL ou um dado para ser copiado. Em fila Telegram vale para o tipo atual (conta + bot) e depende da janela de 24 horas do bot.

**No editor, escolha:** *Enviar URL* **Disponível em:** WA Cloud API,Web Chat,Telegram **Tipo interno:** `9` **Config padrão:** `{"nextElementId":"","text":"","fileChooseType":0,"fileId":"","btnText":"","data":""}`

**Como se escreve:** `meu_rotulo: url btnText="..." data="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `btnText` | `string` | sim | Texto do botão de ação. Pode-se utilizar variáveis no conteúdo, exemplo: "Copiar {{tipo_do_dado}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma |
| `text` | `string` |  | Texto da mensagem que será enviada. Pode-se utilizar variáveis no conteúdo, exemplo: "Olá {{chat_client_name}}, como posso ajudar?" |
| `fileChooseType` | `0 \| 1` |  | Tipo de processo de escolha do arquivo pelo usuário durante a configuração do elemento. 0 - Será apresentada uma lista de seleção de arquivos com os arquivos da galeria, 1 - Caixa de texto, para que digite o ID ou variável contendo o ID. |

### requestLocation

Envia uma mensagem solicitando que o cliente compartilhe sua localização.

**No editor, escolha:** *Mensagem de solicitação de localização* **Disponível em:** WA Cloud API **Tipo interno:** `91` **Config padrão:** `{"nextElementId":"","text":"","fileChooseType":0,"fileId":""}`

**Como se escreve:** `meu_rotulo: requestLocation`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma |
| `text` | `string` |  | Texto da mensagem que será enviada. Pode-se utilizar variáveis no conteúdo, exemplo: "Olá {{chat_client_name}}, como posso ajudar?" |
| `fileChooseType` | `0 \| 1` |  | Tipo de processo de escolha do arquivo pelo usuário durante a configuração do elemento. 0 - Será apresentada uma lista de seleção de arquivos com os arquivos da galeria, 1 - Caixa de texto, para que digite o ID ou variável contendo o ID. |

### sendMail

Envia um e-mail para o cliente com base em um modelo pré-cadastrado.

**No editor, escolha:** *Enviar e-mail* **Disponível em:** Todos **Tipo interno:** `32` **Config padrão:** `{"mailQueueId":"","modelId":"","mails":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: sendMail mailQueueId="..." modelId="..." mails="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `mailQueueId` | `string` | sim | ID da fila de e-mail que será utilizada para envio do email. Pode-se utilizar variáveis no conteúdo, exemplo: "{{mail_queue_id}}" |
| `modelId` | `string` | sim | ID do modelo de e-mail que será enviado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{model_id}}" |
| `mails` | `string` | sim | Lista de e-mails dos destinatários, separas por vírgula. Pode-se utilizar variáveis no conteúdo, exemplo: "{{mail1}}, {{mail2}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### sendTemplate

Envia um template de mensagem pré aprovada para o cliente.

> ENVIO FORA DO ATENDIMENTO DO FLUXO (campos opcionais; vazios = envia no atendimento do fluxo, como sempre): - chatId: envia em OUTRO atendimento aberto, na fila dele (queueId é ignorado); o template precisa ser compatível com essa fila. - phoneNumber (com countryCode e, opcionalmente, queueId; vazio = fila do fluxo): envia para um NÚMERO sem abrir atendimento — é o jeito de mandar um template sem atendimento aberto. Só filas oficiais (QUEUE_TYPE_UNSUPPORTED nas demais). Contato bloqueado para a categoria do template (marketing/utilidade) não recebe (CONTACT_LOCKED). Se já houver atendimento aberto para o número, actionWhenOpen decide: 0 envia nele, 1 não envia (CHAT_OPEN). - Com chatId ou phoneNumber o elemento roda também em automação sem atendimento associado. Na aba "Testar" nada é enviado (VIRTUAL_CHAT). - resultVariableName (opcional) recebe o ID da mensagem enviada e resultVariableName + "_error" o código da recusa ("" em sucesso). Template de outra fila: TEMPLATE_QUEUE_MISMATCH.

**No editor, escolha:** *Enviar template* **Disponível em:** WA Cloud API **Tipo interno:** `66` **Config padrão:** `{"templateId":0,"templateData":[],"nextElementId":""}`

**Como se escreve:** `meu_rotulo: sendTemplate templateId=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `templateId` | `number` | sim | ID do template de mensagem pré-aprovado que será enviado ao cliente. |
| `templateData` | `string[]` |  | Lista de dados que serão utilizados para preencher o template de mensagem. Pode-se utilizar variáveis no conteúdo, exemplo: ["{{data1}}", "{{data2}}"] |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### sendFlow

Envia uma mensagem com um Whatsapp Flow pré-aprovado para o cliente.

**No editor, escolha:** *Enviar flow* **Disponível em:** WA Cloud API **Tipo interno:** `75` **Config padrão:** `{"flowId":"","initialScreenId":"","headerText":"","footerText":"","bodyText":"","btnText":"","flowData":{},"value":[],"nextElementId":""}`

**Como se escreve:** `meu_rotulo: sendFlow flowId="..." initialScreenId="..." bodyText="..." btnText="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `flowId` | `string` | sim | ID do Whatsapp Flow pré-aprovado que será enviado ao cliente. Pode-se utilizar variáveis no conteúdo, exemplo: "{{flow_id}}" |
| `initialScreenId` | `string` | sim | ID da tela inicial do Whatsapp Flow que será enviada ao cliente. Pode-se utilizar variáveis no conteúdo, exemplo: "{{initial_screen_id}}" |
| `headerText` | `string` |  | Texto que será exibido no cabeçalho do Whatsapp Flow. Pode-se utilizar variáveis no conteúdo, exemplo: "{{header_text}}" |
| `footerText` | `string` |  | Texto que será exibido no rodapé do Whatsapp Flow. Pode-se utilizar variáveis no conteúdo, exemplo: "{{footer_text}}" |
| `bodyText` | `string` | sim | Texto que será exibido no corpo do Whatsapp Flow. Pode-se utilizar variáveis no conteúdo, exemplo: "{{body_text}}" |
| `btnText` | `string` | sim | Texto que será exibido no botão de ação do Whatsapp Flow. Pode-se utilizar variáveis no conteúdo, exemplo: "{{btn_text}}" |
| `value` | `string }[]` |  | Lista de dados que serão utilizados para preencher o Whatsapp Flow. Necessário só quando o flow esperar dados. Pode-se utilizar variáveis no conteúdo, exemplo: [{key: "{{data1}}", value: "{{data2}}"] |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### clearFlowDataFromMessage

Limpa os dados da resposta de um Whatsapp Flow da mensagem mais recente recebida, excluindo inclusive do banco de dados.

> Por padrão, os dados de resposta de um Whatsapp Flow são mantidos na mensagem e salvos no banco de dados, para que possam ser utilizados em elementos subsequentes. Porém podem existir situações onde não se deseja que esses dados permaneçam salvos no banco de dados, como o caso de possuir dados sensíveis ou senhas.

**No editor, escolha:** *Limpar dados do flow da mensagem* **Disponível em:** Todos **Tipo interno:** `76` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: clearFlowDataFromMessage`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### changeMessageVisualGroup

Altera o grupo de visualização (fk_visualgroup) de uma mensagem do chat atual, restringindo quem pode vê-la. Somente mensagens do próprio atendimento associado ao fluxo podem ser alteradas — se a mensagem não for encontrada no chat atual, o elemento é ignorado e o fluxo segue normalmente. Tipicamente usado para ocultar uma mensagem (por exemplo, uma resposta de pesquisa) de agentes comuns antes de o atendimento ser atribuído; administradores e supervisores continuam vendo. A alteração é aplicada em memória e no banco de dados. Não gera variáveis.

**No editor, escolha:** *Alterar grupo de visualização da mensagem* **Disponível em:** Todos **Tipo interno:** `129` **Config padrão:** `{"messageId":"{{message_id}}","visualGroupId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: changeMessageVisualGroup messageId="{{message_id}}"`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `messageId` | `string` | sim | ID da mensagem do chat atual que terá o grupo de visualização alterado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{message_id}}" |
| `visualGroupId` | `string` |  | ID do grupo de visualização que poderá ver a mensagem. "0" torna a mensagem visível para todos. Pode-se utilizar variáveis no conteúdo |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### cancelMessage

Interrompe o envio de uma mensagem que será enviada.

> Só possui efeitos em automações que são executadas antes da mensagem ser enviada, como por exemplo, automações executadas por gatilhos de mensagens enviadas.

**No editor, escolha:** *Cancelar mensagem* **Disponível em:** Todos **Tipo interno:** `23` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: cancelMessage`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### replyComment

Responde a um comentário recebido em uma publicação do instagram.

> Pode-se identificar se uma mensagem recebida é na verdade um comentário utilizando a variável {{message_is_comment}}. Comentários só podem ser respondidos por esse elemento. O elemento de enviar mensagem na realidade irá enviar um direct para a conta do cliente ao invés de responder o comentário na publicação.

**No editor, escolha:** *Responder comentário* **Disponível em:** IG **Tipo interno:** `54` **Config padrão:** `{"text":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: replyComment text="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `text` | `string` | sim | Texto da resposta ao comentário. Pode-se utilizar variáveis no conteúdo, exemplo: "Resposta ao comentário: {{comment_text}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### shareContact

Compartilha um contato com o cliente, enviando seus dados na forma de uma mensagem.

**No editor, escolha:** *Compartilhar contato* **Disponível em:** Todos **Tipo interno:** `48` **Config padrão:** `{"contactId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: shareContact contactId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `contactId` | `string` | sim | ID do contato que será compartilhado com o cliente. Não se pode utilizar variáveis. |

### sendWaGroupMessage

Envia uma mensagem a um GRUPO do WhatsApp em nome do sistema (sem o nome de um agente). Não depende de atendimento: roda em URA e em automação, com ou sem atendimento associado, e não altera o atendimento do fluxo. Saída única; o fluxo sempre segue.

> FILA (queueId, opcional): fila WAMD 2 ou WAMD 3 cujo número participa do grupo, com "Habilitar grupos do WhatsApp" ligado na configuração da fila. Vazio = a fila do fluxo (numa automação costuma ser a fila técnica: prefira informar). Aceita variável. GRUPO (groupId, obrigatório): identificador do grupo, como aparece em Configurações > Filas > (fila) > "Ver grupos" — por exemplo "120363012345678901@g.us" (o final "@g.us" pode ser omitido). Aceita variável. Os grupos e identificadores também estão em automations_get_system_data (types ["wagroups"]). CONTEÚDO: text (aceita variáveis) e/ou arquivo (fileChooseType/fileId, como nos demais elementos de mensagem); pelo menos um dos dois. A mensagem aparece também no Chat interno para quem tem acesso ao grupo. REGRAS: a fila precisa estar conectada; o grupo precisa estar ativo (o número ainda participa); se o grupo só permite mensagens de administradores, o número da fila precisa ser administrador. No máximo uma mensagem por segundo por fila: envios em sequência esperam a vez e, com muitos pendentes, são recusados (RATE_LIMITED). RESULTADO (resultVariableName, opcional): recebe o ID da mensagem; resultVariableName + "_error" recebe "" em sucesso ou o código da recusa: QUEUE_NOT_FOUND, QUEUE_DISABLED, QUEUE_TYPE_UNSUPPORTED (fila que não é WAMD 2/WAMD 3), GROUPS_DISABLED, INVALID_GROUP, GROUP_NOT_FOUND, NOT_CONNECTED, NO_PERMISSION_IN_GROUP, EMPTY_MESSAGE, TEXT_TOO_LONG, FILE_NOT_FOUND, RATE_LIMITED, SEND_FAILED ou VIRTUAL_CHAT (na aba "Testar" nada é enviado).

**No editor, escolha:** *Enviar mensagem a grupo do WhatsApp* **Disponível em:** Todos **Tipo interno:** `155` **Config padrão:** `{"nextElementId":"","groupId":"","queueId":"","text":"","fileChooseType":0,"fileId":"","resultVariableName":""}`

**Como se escreve:** `meu_rotulo: sendWaGroupMessage groupId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |
| `queueId` | `string` |  | ID da fila WAMD 2 ou WAMD 3 (como texto, ex.: "12") cujo número participa do grupo. Vazio = fila do fluxo. Pode-se utilizar variáveis, exemplo: "{{fila_id}}" |
| `groupId` | `string` | sim | Identificador do grupo, ex.: "120363012345678901@g.us" (ver Configurações > Filas > "Ver grupos" ou automations_get_system_data ["wagroups"]). Pode-se utilizar variáveis, exemplo: "{{grupo}}" |
| `text` | `string` |  | Texto da mensagem. Pode-se utilizar variáveis. Obrigatório quando não há arquivo. |
| `fileChooseType` | `0 \| 1` |  | 0 - arquivo escolhido na galeria (fileId = ID fixo), 1 - fileId digitado (ID ou variável com o ID) |
| `fileId` | `string` |  | ID do arquivo a enviar junto, ou "" para não enviar arquivo. Pode-se utilizar variáveis, exemplo: "{{file_id}}" |
| `resultVariableName` | `string` |  | Nome da variável (sem chaves) que recebe o ID da mensagem enviada; resultVariableName + "_error" recebe "" em sucesso ou o código da recusa |

## Exemplos de uso

Fluxos completos que usam os elementos deste grupo. Cada exemplo foi compilado pelo próprio sistema antes de entrar aqui.

### Boas-vindas, menu principal e consulta com validação de CPF

Receber o cliente no primeiro contato, oferecer as opções da central em um menu tocável e só pedir o CPF quando ele escolhe consultar um pedido.

1. **`message`** — cumprimenta o cliente pelo nome e avisa que ele falou com a central de atendimento.
2. **`info`** — grava uma nota interna (só o atendente vê) dizendo que o cliente está sendo triado pelo menu.
3. **`options`** — apresenta o menu com três caminhos (consultar pedido, segunda via e falar com atendente) e um else para a escolha que não existe.
4. **`question`** — no caminho do pedido, pede o CPF do titular e valida o formato antes de seguir; se vier inválido, usa o texto de validateError.
5. **`message`** — confirma o CPF recebido e mostra o protocolo do atendimento.
6. **`url`** — no caminho da segunda via, envia um botão de ação com o link do boleto montado com o telefone do cliente.
7. **`terminate`** — fecha cada caminho com o motivo correspondente.

```
boas_vindas: message text="Olá, {{chat_client_name}}! Você está falando com a Central de Atendimento."
nota_triagem: info text="Triagem automática pelo menu principal. O cliente ainda não escolheu uma opção."
menu_principal: options text="Escolha uma opção para eu te ajudar mais rápido:" type=0 {
  case pedido text="Consultar um pedido" {
    pede_cpf: question varName="cpf_cliente" text="Informe o CPF do titular do pedido, apenas os números." validate=1 validateError="CPF inválido. Envie os 11 números, sem pontos nem traços."
    cpf_recebido: message text="Obrigado! Com o CPF {{cpf_cliente}} eu localizo o pedido e sigo com a consulta."
    aviso_protocolo: message text="Guardei este atendimento no protocolo {{chat_protocol}}."
    fim_pedido: terminate reason="Consulta de pedido iniciada"
  }
  case boleto text="Segunda via de boleto" {
    link_boleto: url text="Toque no botão abaixo para abrir a segunda via:" btnText="Abrir segunda via" data="https://financeiro.exemplo.com.br/boleto/{{chat_client_number}}"
    aviso_boleto: message text="Se o botão não abrir, responda esta conversa que um atendente gera o boleto para você."
    fim_boleto: terminate reason="Segunda via enviada ao cliente"
  }
  case humano text="Falar com um atendente" {
    aviso_fila: message text="Combinado! Estou te colocando na fila de atendimento humano agora."
    fim_humano: terminate reason="Cliente pediu atendimento humano"
  }
  else {
    nao_entendi: message text="Não entendi a opção. Sem problema: vou te encaminhar para um atendente para não te deixar esperando."
    fim_invalido: terminate reason="Opção inválida no menu principal"
  }
}
```

> **Resultado:** O cliente vê a saudação, toca em uma opção e recebe a confirmação (com o link do boleto ou o pedido de CPF validado); cada caminho encerra o atendimento com um motivo registrado.

### Pesquisa de satisfação com a nota protegida

Colher a nota do cliente no fim do atendimento e esconder a resposta dele dos atendentes comuns, deixando-a visível só para supervisores.

1. **`message`** — avisa que o atendimento está terminando e que vem uma pergunta rápida.
2. **`question`** — pergunta a nota de 0 a 10 e guarda a resposta na variável nota_atendimento, esperando a resposta do cliente.
3. **`changeMessageVisualGroup`** — move a mensagem mais recente ({{message_id}}) para o grupo de visualização 1, restringindo quem pode vê-la.
4. **`info`** — deixa a nota registrada como informação interna para quem pode ver a mensagem.
5. **`terminate`** — encerra o atendimento com o motivo pesquisa respondida.

```
abre_pesquisa: message text="Antes de encerrar, quero saber como foi este atendimento."
pede_nota: question varName="nota_atendimento" text="De 0 a 10, que nota você dá para o atendimento de hoje? Responda apenas com o número."
protege_nota: changeMessageVisualGroup messageId="{{message_id}}" visualGroupId="1"
nota_interna: info text="Nota informada pelo cliente: {{nota_atendimento}}. A mensagem com a resposta foi movida para o grupo de visualização 1: supervisores e administradores continuam vendo, atendentes comuns não."
agradece_nota: message text="Obrigado pela avaliação, {{chat_client_name}}! Sua nota {{nota_atendimento}} foi registrada e vai nos ajudar a melhorar."
fim_pesquisa: terminate reason="Pesquisa de satisfação respondida"
```

> **Resultado:** O cliente responde uma única pergunta e recebe o agradecimento; o atendente comum não vê a nota na conversa, mas o supervisor e o administrador continuam vendo.

### Coleta de endereço com Whatsapp Flow e limpeza do dado sensível

Pedir o endereço de entrega em um formulário nativo do WhatsApp, usar a localização compartilhada como conferência e apagar o conteúdo do Flow logo depois.

1. **`sendTemplate`** — abre a conversa com um template pré-aprovado (exemplo para fila WA Cloud API).
2. **`waitMessage`** — espera o cliente mandar a primeira mensagem antes de pedir dados.
3. **`requestLocation`** — envia o pedido de localização para conferir a região da entrega.
4. **`sendFlow`** — manda o Whatsapp Flow de endereço, com cabeçalho, corpo, rodapé e o texto do botão.
5. **`clearFlowDataFromMessage`** — limpa a resposta do Flow da última mensagem recebida, inclusive no banco de dados.
6. **`message`** — confirma o recebimento dos dados e avisa que o frete será calculado.
7. **`sendMail`** — envia o e-mail de confirmação de endereço usando o modelo cadastrado.
8. **`terminate`** — encerra o atendimento com o motivo endereço coletado.

```
abre_confirmacao: sendTemplate templateId=0
aguarda_cliente: waitMessage
pede_localizacao: requestLocation text="Para calcular o frete, toque em Anexar e compartilhe sua localização."
form_endereco: sendFlow flowId="flow-endereco-entrega" initialScreenId="ENDERECO_ENTREGA" headerText="Dados de entrega" bodyText="Confirme o endereço de entrega do pedido {{chat_protocol}}." footerText="Leva menos de um minuto." btnText="Preencher endereço"
limpa_dados_flow: clearFlowDataFromMessage
confirma_recebimento: message text="Prontinho, {{chat_client_name}}! Recebemos seus dados com segurança e o frete já vai ser calculado."
confirma_por_email: sendMail mailQueueId="fila-email-transacional" modelId="modelo-endereco-confirmado" mails="{{chat_client_email}}"
fim_endereco: terminate reason="Endereço coletado pelo Whatsapp Flow"
```

> **Resultado:** O cliente preenche o endereço dentro do WhatsApp, recebe a confirmação no chat e o e-mail; os dados do formulário deixam de ficar guardados na conversa.

### Comentário no Instagram respondido e convertido em atendimento no direct

Responder o comentário na publicação, chamar o cliente no direct e oferecer um menu com o contato do consultor para quem quer falar de planos.

1. **`replyComment`** — responde publicamente o comentário recebido na publicação (exemplo para fila IG).
2. **`message`** — continua a conversa no direct, já com o nome do contato.
3. **`options`** — mostra o menu com preços, suporte técnico e um else para quem escreve outro assunto; erra duas vezes e reapresenta com errorRetryMessage.
4. **`shareContact`** — no caminho de preços, compartilha o cartão de contato do consultor da região.
5. **`info`** — registra, no caminho sem escolha, que o comentário virou atendimento no direct.
6. **`terminate`** — fecha cada caminho com o motivo do encerramento.

```
responde_comentario: replyComment text="Oi, {{contact_name}}! Trouxe a conversa para o direct para te ajudar por lá."
boas_vindas_direct: message text="Vi seu comentário na publicação e vim falar com você por aqui. Como posso ajudar?"
menu_direct: options text="Me diga sobre o que você quer falar:" type=0 errorRetryCount=2 errorRetryMessage="Não entendi. Por favor, toque em uma das opções acima." {
  case precos text="Preços e planos" {
    resumo_precos: message text="Nossos planos incluem implantação assistida e suporte em horário comercial. Vou te passar o contato do consultor."
    contato_consultor: shareContact contactId="consultor-regiao-sul"
    orienta_contato: message text="Salve o contato acima: ele é o consultor responsável pela sua região e fala com você pelo WhatsApp."
    fim_precos: terminate reason="Comentário do Instagram atendido - planos"
  }
  case suporte text="Suporte técnico" {
    encaminha_suporte: message text="Certo! Vou te encaminhar para o time de suporte técnico, que responde em horário comercial."
    fim_suporte: terminate reason="Comentário do Instagram atendido - suporte"
  }
  else {
    outro_assunto: message text="Sem problema! Escreva aqui o que você precisa que eu sigo com você."
    nota_comentario: info text="Comentário do Instagram respondido e convertido em atendimento no direct; o cliente não escolheu uma opção do menu."
    fim_outros: terminate reason="Comentário do Instagram atendido - outros assuntos"
  }
}
```

> **Resultado:** Quem comentou recebe uma resposta pública e é atendido no direct; quem quer falar de planos sai da conversa com o contato do consultor salvo no aparelho.

### Cancelar a mensagem programada fora do horário comercial

Impedir que uma mensagem programada chegue ao cliente fora do horário de funcionamento, cancelando o envio e deixando o registro para o próximo dia útil.

1. **`businesshoursCheck`** — consulta a configuração de horário de funcionamento: dentro do horário o fluxo segue no caminho aberto, fora dele cai no bloco closed.
2. **`cancelMessage`** — no caminho fechado, interrompe o envio da mensagem programada.
3. **`info`** — explica no atendimento por que o envio foi interrompido e quando ele será retomado.
4. **`marker`** — no caminho aberto, etiqueta o atendimento para o controle de envios.
5. **`terminate`** — encerra os dois caminhos, cada um com o seu motivo.

```
checa_envio: businesshoursCheck configId="horario_comercial" {
  closed {
    cancela_envio: cancelMessage
    registra_cancelamento: info text="Envio cancelado: o cliente está fora do horário comercial e a mensagem programada só será retomada no próximo período de atendimento."
    fim_cancelado: terminate reason="Mensagem programada cancelada fora do horário"
  }
}
libera_envio: info text="Dentro do horário de funcionamento: a mensagem programada seguiu normalmente para o cliente."
etiqueta_envio: marker markerId="etiqueta-envio-controlado"
fim_liberado: terminate reason="Mensagem programada liberada"
```

> **Resultado:** O cliente só recebe a mensagem em horário comercial; fora dele o envio é cancelado e fica registrado no atendimento com etiqueta e motivo do encerramento.

---

# Fluxo, lógica e gatilhos

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-fluxo-logica.html*

**Resumo.** Decidir, repetir, esperar, encerrar e disparar. (18 elementos)

Decidir, repetir, esperar, encerrar e disparar.

| Elemento | O que faz |
|---|---|
| varCondition | Controla o fluxo de acordo com o valor de uma variável ou com expressões lógicas. Cada item de options é um ramo; os ramos são testados NA O |
| loop | Laço de repetição declarado — o jeito certo de repetir um trecho do fluxo (em vez de ligar a saída de um elemento de volta a um elemento ant |
| timetable | Controla o fluxo de acordo com a data / horário. Permite que o fluxo de execução siga por caminhos diferentes dependendo do dia e horário. |
| businesshoursCheck | Verifica se o momento atual está dentro do horário de funcionamento de uma configuração de horários cadastrada no sistema (considerando horá |
| sleep | Pausa a execução do fluxo por um determinado período de tempo. |
| waitMessage | Interrompe o fluxo de execução da automação até que o cliente envie uma nova mensagem. |
| terminate | Encerra o atendimento associado, quando este existir. O elemento terminate não possui um próximo elemento, pois ele encerra o fluxo de execu |
| transfer | Transfere o atendimento associado, quando este existir. O elemento transfer não possui um próximo elemento, pois ele encerra o fluxo de exec |
| marker | Adiciona uma etiqueta de atendimento ao atendimento. As etiquetas são utilizadas para classificar e priorizar os atendimentos, além de forne |
| protocol | Associa um protocolo ao atendimento. O protocolo pode ser gerado automaticamente ou pré-definido. |
| jscode | Executa um código JavaScript no servidor. O código pode ser utilizado para realizar operações complexas que não são possíveis com os element |
| newVar | Cria uma variável com o valor informado, ou altera o valor de uma variável criada pelo fluxo. Com o prefixo "global." no nome, grava uma var |
| execAutomation | Executa uma automação específica como parte do fluxo. O fluxo de execução será transferido para a automação selecionada. |
| setTriggers | Aplica um conjunto de gatilhos ao atendimento corrente. Se não houver atendimento associado, esse elemento será ignorado. |
| removeTrigger | Remove o gatilho que provocou a execução da automação. |
| removeAllTriggers | Remove todos os gatilhos associados ao atendimento corrente. Se não houver atendimento corrente, esse elemento é ignorado. |
| scheduleAutomation | Agenda a execução de uma automação sobre o atendimento atualmente associado ao fluxo, após o número de segundos informado. O id do agendamen |
| cancelSchedule | Cancela um agendamento de execução de automação previamente criado (pelo elemento "Agendar execução de automação"), a partir do id do agenda |

### varCondition

Controla o fluxo de acordo com o valor de uma variável ou com expressões lógicas. Cada item de options é um ramo; os ramos são testados NA ORDEM e o primeiro que casar define o caminho. Se nenhum casar, o fluxo segue por nextElementId (saída padrão).

> Há dois tipos de ramo, que podem ser misturados no mesmo elemento: 1) Ramo de OPERADOR (=,!=, >, >=, <, <=, in, not null): compara o resultado de value com conditionValue (ou com a lista conditionArray, no "="). Só é testado quando value resolve para algo não vazio — com value vazio, nenhum ramo de operador casa. "in" verifica se o texto de value CONTÉM o texto de conditionValue (trecho de texto, não pertinência a lista). >, >=, <, <= convertem conditionValue para número: vírgula decimal ("10,5") não é número e o ramo não casa. 2) Ramo de EXPRESSÃO (conditionOperator "expression"): conditionValue guarda uma expressão lógica completa, escrita SEM chaves e com as variáveis citadas pelo nome, ex.: pedido_valor > 100 && cidade == "SP". É avaliada SEMPRE, sem depender de value — que pode ficar vazio ("") quando todos os ramos forem de expressão. Aceita a mesma sintaxe das expressões {{...}}: && ||!, ==!= > >= < <=, + - * / %, ternário, parênteses, prefixo global. e filtros (ex.: (chat_client_name | toLowerCase) == "maria"). Use conditionArray: []. O ramo de expressão casa quando o resultado é VERDADEIRO no sentido do JavaScript: false, 0, "" (texto vazio), null e variável inexistente são falsos; qualquer texto não vazio é verdadeiro — inclusive "0" e "false". ARMADILHAS da expressão: variáveis costumam chegar como TEXTO — para comparar ou somar números com segurança converta com x * 1 ou +x (ex.: pedido_valor * 1 > 100); não existe Number(), parseInt() nem chamada de método (x.toString()): valem sempre vazio. Vírgula decimal ("10,5") não é número. Variável inexistente não é igual a "" (x == "" dá falso); para "vazia ou inexistente" use!x. Não use atribuição (= isolado; para comparar use ==), ponto e vírgula, nem {{ }} dentro da expressão. Expressão inválida (sintaxe, atribuição, filtro inexistente) é recusada na validação dos elementos. Se a avaliação falhar durante a execução, o ramo vale como falso, o fluxo segue para o ramo seguinte e o passo fica marcado como erro na depuração.

**No editor, escolha:** *Condição de variável* **Disponível em:** Todos **Tipo interno:** `11` **Config padrão:** `{"nextElementId":"","value":"","options":[]}`

**Como se escreve:** `meu_rotulo: varCondition`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo) Ramos: cada item de `options` vira um bloco `case`, e a saída padrão do elemento vira `else`: meu_rotulo: varCondition { case id_do_ramo conditionOperator="=" -> destino else -> destino_padrao }

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma como destino padrão. Esse será o destino se nenhuma das opções for satisfeita. |
| `value` | `string` |  | Valor comparado pelos ramos de OPERADOR (todos, exceto "expression"). Pode-se utilizar variáveis no conteúdo, exemplo: "{{variavel}}". Necessário quando houver ramo de operador (vazio = nenhum ramo de operador casa); pode ficar vazio ("") quando todos os ramos forem "expression" |
| `id` | `string` | sim | ID da opção de comparação |
| `conditionOperator` | `"=" \| "!=" \| ">" \| ">=" \| "<" \| "<=" \| "in" \| "not null" \| "expression"` | sim | Comparador que será utilizado para verificar a condição. "expression" = a condição é a expressão lógica de conditionValue, avaliada sem usar o value do elemento |
| `conditionValue` | `string` |  | Valor para comparação com o valor da variável. Pode-se utilizar variáveis no conteúdo, exemplo: "{{valor}}". Utilizar essa propriedade sempre que o conditionOperator for diferente de "=" e "not null". Com "expression", guarda a expressão lógica SEM chaves, com as variáveis pelo nome, exemplo: 'pedido_valor * 1 > 100 && cidade == "SP"' (sem atribuição, sem ";" e sem {{ }} dentro); a condição vale quando o resultado é verdadeiro |
| `conditionArray` | `string[]` |  | Array de valores para comparação com o valor da variável. Pode-se utilizar variáveis no conteúdo, exemplo: ["{{valor1}}", "{{valor2}}"]. Essa propriedade só é utilizada exclusivamente quando o conditionOperator for "=", para todos os outros operadores ela será ignorada e a conditionValue deve ser utilizada. Com "expression", use [] |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado caso essa condição seja verdadeira |

### loop

Laço de repetição declarado — o jeito certo de repetir um trecho do fluxo (em vez de ligar a saída de um elemento de volta a um elemento anterior). Tem DUAS saídas: bodyNextElementId (porta "body": o primeiro elemento do CORPO, o trecho que se repete) e nextElementId (saída "concluído", seguida quando o laço termina).

> COMO MONTAR: ligue bodyNextElementId ao primeiro elemento do corpo e ligue a saída do ÚLTIMO elemento do corpo de volta a ESTE laço — é essa volta que inicia a próxima repetição. Um caminho do corpo que não volte ao laço sai dele. Pelo MCP: automations_connect_element com edge "body" (corpo) e edge "default" (saída "concluído"). MODOS: forEach — uma volta por item de list, uma expressão entre chaves que resulta numa lista, ex.: "{{chat_opportunities_list}}" (o texto JSON de uma lista também é aceito). repeat — count voltas: um número inteiro >= 0 ou uma expressão entre chaves, ex.: "3" ou "{{quantidade}}". A cada volta, a variável itemVar (padrão loop_item) recebe o item atual (forEach) ou o número da volta começando em 1 (repeat), e indexVar (padrão loop_index) recebe a posição começando em 0. Use-as no corpo, ex.: {{loop_item.opportunity_title}}. Em laços dentro de laços, use nomes diferentes em cada um. Lista vazia ou contagem 0: nenhuma volta, segue direto pela saída "concluído". TETO POR LAÇO: maxIterations (padrão 100, máximo 1000). Lista ou contagem acima do teto: o laço NÃO executa nenhuma volta (não processa só uma parte) e segue pela saída "concluído" com erro. Para percorrer a lista do elemento queueChats, use maxIterations >= o limit dele. TETO POR TURNO: vale para toda execução, dentro ou fora de laço — por padrão, numa automação, 1.000 elementos, 100 mensagens enviadas, 100 requisições e 10 minutos de execução ativa entre duas esperas pelo cliente (numa URA, 5.000 / 500 / 500 / 24 horas). Estourado, a execução é interrompida (erro na depuração) e a automação é marcada como possível laço. ERRO: a variável <itemVar>_error (ex.: loop_item_error) fica vazia quando o laço começa normalmente e recebe o motivo quando ele não pôde começar — lista inválida, contagem inválida, acima do teto ou corpo não conectado; nesse caso nenhuma volta roda e o fluxo segue pela saída "concluído". Os elementos do trecho repetido (os que voltam ao laço) não sofrem a espera progressiva por repetição enquanto o laço está ativo; um caminho que sai do meio do corpo volta a sofrê-la. Elementos de interação (pergunta, opções) funcionam no corpo de uma URA: a volta continua depois da resposta do cliente. execAutomation NO CORPO: cada volta é uma nova partida da sub-automação e conta no limite de 50 partidas da mesma automação por atendimento a cada 2 minutos — a partir da 51ª ela não é executada e é marcada como possível laço; cada partida também grava uma mensagem de sistema no atendimento. Para muitos itens, faça o trabalho no próprio corpo. Não use o campo options neste elemento.

**No editor, escolha:** *Laço de repetição* **Disponível em:** Todos **Tipo interno:** `144` **Config padrão:** `{"mode":"forEach","count":"","list":"","itemVar":"loop_item","indexVar":"loop_index","maxIterations":100,"bodyNextElementId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: loop`

**Saídas e ramos:** bodyNextElementId → o bloco `{ body {...corpo... } }`; nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `mode` | `"forEach" \| "repeat"` |  | forEach = uma volta por item da lista; repeat = N vezes |
| `count` | `string` |  | (repeat) número de voltas: número literal ou {{expressão}} que resolve para inteiro >= 0 |
| `list` | `string` |  | (forEach) {{expressão}} que resolve para uma lista, ex.: {{chat_opportunities_list}}; texto JSON de lista também é aceito |
| `itemVar` | `string` |  | variável que recebe o item da volta (forEach) ou o número da volta começando em 1 (repeat). Padrão loop_item |
| `indexVar` | `string` |  | variável com o índice da volta começando em 0. Padrão loop_index |
| `maxIterations` | `number` |  | teto de voltas deste laço (padrão 100, máximo 1000). Lista ou contagem acima do teto: o laço não roda nenhuma volta e segue pela saída |
| `bodyNextElementId` | `string` |  | primeiro elemento do corpo; o último elemento do corpo deve apontar de volta para este laço |

### timetable

Controla o fluxo de acordo com a data / horário. Permite que o fluxo de execução siga por caminhos diferentes dependendo do dia e horário.

**No editor, escolha:** *Tabela de horários* **Disponível em:** Todos **Tipo interno:** `8` **Config padrão:** `{"nextElementId":"","options":[]}`

**Como se escreve:** `meu_rotulo: timetable`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo) Ramos: cada item de `options` vira um bloco `case`, e a saída padrão do elemento vira `else`: meu_rotulo: timetable { case id_do_ramo type=0 -> destino else -> destino_padrao }

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma como destino padrão. Esse será o destino se nenhuma das opções da timetable for satisfeita. |
| `id` | `string` | sim | ID de identificação do item |
| `type` | `0 \| 1 \| 2` | sim | Tipo de controle de horário. 0 - Por dia da semana, 1 - Data específica, 2 - Feriados |
| `weekDayBegin` | `number` |  | Caso o type seja 0, dia da semana em que o controle de horário começa. 0 - Domingo, 1 - Segunda, 2 - Terça, 3 - Quarta, 4 - Quinta, 5 - Sexta, 6 - Sábado |
| `weekDayEnd` | `number` |  | Caso o type seja 0, dia da semana em que o controle de horário termina. 0 - Domingo, 1 - Segunda, 2 - Terça, 3 - Quarta, 4 - Quinta, 5 - Sexta, 6 - Sábado |
| `specificDate` | `Date` |  | Caso o type seja 1, data específica em que o controle de horário será aplicado. Formato: "YYYY-MM-DD" |
| `hourBegin` | `number` |  | Hora do dia em que o controle de horário começa, nos dias em que o controle de horário é aplicado |
| `minuteBegin` | `number` |  | Minuto da hora em que o controle de horário começa, nos dias em que o controle de horário é aplicado |
| `hourEnd` | `number` |  | Hora do dia em que o controle de horário termina, nos dias em que o controle de horário é aplicado |
| `minuteEnd` | `number` |  | Minuto da hora em que o controle de horário termina, nos dias em que o controle de horário é aplicado |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma caso esse horário for o selecionado. |

### businesshoursCheck

Verifica se o momento atual está dentro do horário de funcionamento de uma configuração de horários cadastrada no sistema (considerando horário semanal, feriados e datas especiais).

> É um elemento de ramificação com dois caminhos: se estiver dentro do horário (aberto), o fluxo segue para nextElementId; se estiver fora do horário (fechado), o fluxo segue para closedNextElementId. As seguintes variáveis são criadas automaticamente: bh_is_open: true se está dentro do horário de funcionamento, false caso contrário. bh_reason: motivo do resultado. Valores possíveis: "weekly" (horário semanal), "special_date" (data especial), "holiday" (feriado), "holiday_no_config" (feriado sem configuração específica), "day_closed" (dia fechado), "config_inactive" (configuração inativa) e "config_not_found" (configuração não encontrada). bh_reason_label: descrição amigável do motivo. bh_message: mensagem configurada para o período, se houver. bh_description: descrição do período, exemplo: nome do feriado ou da data especial. bh_close_time: horário de fechamento do período atual no formato "HH:MM", quando aberto. bh_minutes_to_close: minutos restantes até o fechamento, quando aberto. Se o funcionamento for 24h sem interrupção prevista, o valor é -1. bh_minutes_to_open: minutos até a próxima abertura, quando fechado. bh_opens_within_24h: 1 se a próxima abertura ocorre em até 24 horas, 0 caso contrário. bh_next_open_date: data/hora da próxima abertura. bh_message_formatted: mensagem configurada com as variáveis de horário já substituídas. Se o configId for inválido ou a configuração não for encontrada, bh_is_open recebe false, bh_reason recebe "config_not_found" e o fluxo segue para closedNextElementId.

**No editor, escolha:** *Verificar horário de atendimento* **Disponível em:** Todos **Tipo interno:** `110` **Config padrão:** `{"configId":"","nextElementId":"","closedNextElementId":""}`

**Como se escreve:** `meu_rotulo: businesshoursCheck configId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo); closedNextElementId → o bloco `{ closed -> destino }`

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `configId` | `string` | sim | ID da configuração de horário de funcionamento cadastrada no sistema. Pode-se utilizar variáveis no conteúdo, exemplo: "{{config_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado quando estiver DENTRO do horário de funcionamento (aberto) |
| `closedNextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado quando estiver FORA do horário de funcionamento (fechado). Ao conectar elementos via automations_connect_element, utilize o edge 'closed' para esse caminho |

### sleep

Pausa a execução do fluxo por um determinado período de tempo.

**No editor, escolha:** *Pausar (Esperar)* **Disponível em:** Todos **Tipo interno:** `17` **Config padrão:** `{"time":2,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: sleep time=2`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `time` | `number` | sim | Tempo em segundos que o fluxo ficará pausado |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### waitMessage

Interrompe o fluxo de execução da automação até que o cliente envie uma nova mensagem.

**No editor, escolha:** *Aguardar mensagem* **Disponível em:** Todos **Tipo interno:** `26` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: waitMessage`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### terminate

Encerra o atendimento associado, quando este existir. O elemento terminate não possui um próximo elemento, pois ele encerra o fluxo de execução — exceto com chatId de OUTRO atendimento (ver abaixo).

> OUTRO ATENDIMENTO (chatId, opcional): com o ID de outro atendimento aberto (por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats), o elemento encerra ESSE atendimento e o fluxo NÃO termina: segue por nextElementId, a saída que o elemento ganha só nesse modo (sem ela, o fluxo termina ali). Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Com chatId vazio, ou com o ID do próprio atendimento do fluxo, vale o comportamento acima e nextElementId é ignorado.

**No editor, escolha:** *Encerrar atendimento* **Disponível em:** Todos **Tipo interno:** `4` **Config padrão:** `{"reason":"","obs":"","dontSendEndMsg":false,"reopen":false,"reopenDays":0,"reopenHour":0,"reopenMinute":0,"reopenAutomationId":0,"hidden":false}`

**Como se escreve:** `meu_rotulo: terminate`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `reason` | `string` |  | Motivo do encerramento do atendimento. Pode-se utilizar variáveis no conteúdo, exemplo: "Atendimento encerrado por {{chat_client_name}}" |
| `obs` | `string` |  | Observações adicionais sobre o encerramento do atendimento. Pode-se utilizar variáveis no conteúdo, exemplo: "Atendimento encerrado por {{chat_client_name}}", |
| `reopen` | `boolean` |  | Se true, o atendimento será agendada a reabertura automática desse atendimento em uma data futuro |
| `reopenDays` | `number` |  | Quantidade de dias para agendamento da reabertura do atendimento |
| `reopenHour` | `number` |  | Se agendada a reabertura, hora do dia em que o atendimento deverá ser reaberto |
| `reopenMinute` | `number` |  | Se agendada a reabertura, minuto da hora em que o atendimento deverá ser reaberto |

### transfer

Transfere o atendimento associado, quando este existir. O elemento transfer não possui um próximo elemento, pois ele encerra o fluxo de execução — exceto com chatId de OUTRO atendimento (ver abaixo).

> A transferência acontece sempre dentro da fila do atendimento: para colocar um cliente em outra fila, abra um atendimento lá com openChat/openChatCloud (queueId). OUTRO ATENDIMENTO (chatId, opcional): com o ID de outro atendimento aberto (por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats), o elemento transfere ESSE atendimento — destinationType 0 redistribui na fila dele com o filtro calculado pelas variáveis do fluxo, 1 entrega ao atendente (mesmas regras de disponibilidade), 2 inicia nele a URA indicada ou executa sobre ele a automação indicada — e o fluxo NÃO termina: segue por nextElementId, a saída que o elemento ganha só nesse modo (sem ela, o fluxo termina ali). As variáveis do fluxo NÃO são copiadas para o atendimento transferido. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Com chatId vazio, ou com o ID do próprio atendimento do fluxo, vale o comportamento acima e nextElementId é ignorado.

**No editor, escolha:** *Transferir atendimento* **Disponível em:** Todos **Tipo interno:** `5` **Config padrão:** `{"destinationType":0,"destinationId":"","filter":[]}`

**Como se escreve:** `meu_rotulo: transfer destinationType=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `destinationType` | `0 \| 1 \| 2` | sim | Tipo de destino para onde o atendimento será transferido. 0 - Para a fila de atendimento para distribuição automática, 1 - Para um atendente específico, 2 - Para uma URA específica |
| `destinationId` | `string` |  | ID do destino para onde o atendimento será transferido. Pode-se utilizar variáveis no conteúdo, exemplo: "{{ura_id}}". Só é utilizado caso o destinationType seja 1 ou 2. Caso o ID seja inválido, o atendimento será transferido para a fila. |

### marker

Adiciona uma etiqueta de atendimento ao atendimento. As etiquetas são utilizadas para classificar e priorizar os atendimentos, além de fornecer identificação visual do estado do atendimento para os atendentes e supervisores.

> Cada atendimento só pode possuir uma etiqueta de atendimento associada. Caso o atendimento já possua uma etiqueta, essa será substituída pela nova. OUTRO ATENDIMENTO (chatId, opcional): informe o ID de outro atendimento aberto — por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats — para aplicar o elemento a ele. O fluxo continua no seu próprio contexto (as variáveis e o atendimento do fluxo não mudam) e o elemento passa a rodar também em automação sem atendimento. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Vazio = comportamento acima.

**No editor, escolha:** *Adicionar etiqueta* **Disponível em:** Todos **Tipo interno:** `7` **Config padrão:** `{"nextElementId":"","markerId":""}`

**Como se escreve:** `meu_rotulo: marker`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma |

### protocol

Associa um protocolo ao atendimento. O protocolo pode ser gerado automaticamente ou pré-definido.

> OUTRO ATENDIMENTO (chatId, opcional): informe o ID de outro atendimento aberto — por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats — para aplicar o elemento a ele. O fluxo continua no seu próprio contexto (as variáveis e o atendimento do fluxo não mudam) e o elemento passa a rodar também em automação sem atendimento. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Vazio = comportamento acima.

**No editor, escolha:** *Gerar protocolo* **Disponível em:** Todos **Tipo interno:** `13` **Config padrão:** `{"type":0,"protocol":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: protocol type=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `type` | `0 \| 1` | sim | Forma de aplicação do protocolo ao atendimento. 0 - Gerar protocolo automaticamente, 1 - Usar protocolo pré-definido |

### jscode

Executa um código JavaScript no servidor. O código pode ser utilizado para realizar operações complexas que não são possíveis com os elementos padrão.

> O código é executado em um sandbox, sem acesso a recursos externos, como bancos de dados ou sistemas de arquivos. Todas as variáveis disponíveis no contexto do atendimento estão disponíveis para serem utilizadas no código através do objeto global vars. Para acessar a variável var1, por exemplo, basta utilizar vars.var1. O código pode criar variáveis novas e alterar as variáveis criadas pelo fluxo editando o objeto vars; o que ficar em vars é aplicado quando o código termina. As variáveis de SISTEMA (as fornecidas pelo sistema, ex.: chat_agent_id, chat_queue_id, general_now_date, message_text) são SOMENTE LEITURA: alterá-las no código não tem efeito e gera um alerta na depuração. Exceção — os dados do cliente do atendimento: chat_client_name (ou clientName), chat_client_number (clientNumber), chat_client_email (clientEmail), chat_client_profile_name (clientProfileName), chat_client_data (clientData) e clientDocument, quando o código muda o valor, são gravados no próprio atendimento. Não é permitido requerer módulos externos ou utilizar funções que possam causar efeitos colaterais, como console.log. Não é permitido realizar requisições HTTP ou acessar recursos externos. O pacote momentjs para manipulação de datas está disponível como um objeto global moment. Exemplo: moment().format('YYYY-MM-DD'). Não é necessário encapsular o código em uma função, ele será executado diretamente. Qualquer valor retornado pelo código será ignorado. Não é possível modificar a configuração de elementos do fluxo diretamente pelo código javascript, só é possível manipular variáveis.

**No editor, escolha:** *Código JavaScript* **Disponível em:** Todos **Tipo interno:** `21` **Config padrão:** `{"code":"// Escreva seu código aqui\n","nextElementId":""}`

**Como se escreve:** `meu_rotulo: jscode code="// Escreva seu código aqui\n"`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `code` | `string` | sim | Código JavaScript que será executado no servidor. Exemplo: "vars.var1 = 1 + 1;". O código javascript não consegue acessar ou modificar o objeto JSON de configuração diretamente, somente acessar o objeto vars com as variáveis. Variáveis de sistema são somente leitura, exceto os dados do cliente do atendimento (ver a descrição do elemento). |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### newVar

Cria uma variável com o valor informado, ou altera o valor de uma variável criada pelo fluxo. Com o prefixo "global." no nome, grava uma variável global da fila (compartilhada por todos os fluxos da mesma fila).

> As variáveis de SISTEMA (as fornecidas pelo sistema, ex.: chat_agent_id, chat_queue_id, general_now_date, message_text) são SOMENTE LEITURA: gravar num nome de sistema não tem efeito e gera um alerta na depuração. Exceção — os dados do cliente do atendimento: chat_client_name (ou clientName), chat_client_number (clientNumber), chat_client_email (clientEmail), chat_client_profile_name (clientProfileName), chat_client_data (clientData) e clientDocument são gravados no próprio atendimento.

**No editor, escolha:** *Nova variável* **Disponível em:** Todos **Tipo interno:** `20` **Config padrão:** `{"variableName":"","value":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: newVar variableName="..." value="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `variableName` | `string` | sim | Nome da variável que será criada ou alterada. Adicionar somente o nome da variável, sem chaves. Exemplo: "new_var". Com o prefixo "global." grava uma variável global da fila. Variável de sistema é somente leitura (a gravação é ignorada e aparece como alerta na depuração), exceto os dados do cliente do atendimento: chat_client_name, chat_client_number, chat_client_email, chat_client_profile_name, chat_client_data (ou clientName, clientNumber, clientEmail, clientProfileName, clientData) e clientDocument, gravados no próprio atendimento |
| `value` | `string` | sim | Valor inicial da variável. Pode-se utilizar variáveis no conteúdo, exemplo: "{{value}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### execAutomation

Executa uma automação específica como parte do fluxo. O fluxo de execução será transferido para a automação selecionada.

> Ao final da execução da automação, o fluxo de execução retornará para o próximo elemento no fluxograma de origem. Cada execução conta no limite de 50 partidas da mesma automação por atendimento a cada 2 minutos: a partir da 51ª ela não é executada e é marcada como possível laço. Por isso, dentro do corpo de um elemento de laço (loop), cada volta é uma partida.

**No editor, escolha:** *Executar automação* **Disponível em:** Todos **Tipo interno:** `27` **Config padrão:** `{"automationId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: execAutomation automationId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `automationId` | `string` | sim | ID da automação que será executada. Não se pode utilizar variáveis. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado, após a execução da automação |

### setTriggers

Aplica um conjunto de gatilhos ao atendimento corrente. Se não houver atendimento associado, esse elemento será ignorado.

> OUTRO ATENDIMENTO (chatId, opcional): informe o ID de outro atendimento aberto — por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats — para aplicar o elemento a ele. O fluxo continua no seu próprio contexto (as variáveis e o atendimento do fluxo não mudam) e o elemento passa a rodar também em automação sem atendimento. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Vazio = comportamento acima.

**No editor, escolha:** *Definir gatilhos* **Disponível em:** Todos **Tipo interno:** `18` **Config padrão:** `{"triggerSetId":0,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: setTriggers triggerSetId=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `triggerSetId` | `number` | sim | ID do conjunto de gatilhos que será aplicado ao atendimento. Não se pode utilizar variáveis. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### removeTrigger

Remove o gatilho que provocou a execução da automação.

**No editor, escolha:** *Remover gatilho* **Disponível em:** Todos **Tipo interno:** `24` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: removeTrigger`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### removeAllTriggers

Remove todos os gatilhos associados ao atendimento corrente. Se não houver atendimento corrente, esse elemento é ignorado.

> OUTRO ATENDIMENTO (chatId, opcional): informe o ID de outro atendimento aberto — por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats — para aplicar o elemento a ele. O fluxo continua no seu próprio contexto (as variáveis e o atendimento do fluxo não mudam) e o elemento passa a rodar também em automação sem atendimento. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Vazio = comportamento acima.

**No editor, escolha:** *Remover todos os gatilhos* **Disponível em:** Todos **Tipo interno:** `49` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: removeAllTriggers`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### scheduleAutomation

Agenda a execução de uma automação sobre o atendimento atualmente associado ao fluxo, após o número de segundos informado. O id do agendamento gerado é salvo na variável indicada (pode ser usado posteriormente pelo elemento de cancelamento de agendamento). Caso o fluxo não tenha atendimento associado, o elemento é ignorado e o fluxo segue para o próximo elemento. O agendamento é persistido no banco e executa mesmo após reinício da instância; se o atendimento já estiver encerrado no momento do disparo, a automação não é executada.

**No editor, escolha:** *Agendar execução de automação* **Disponível em:** Todos **Tipo interno:** `130` **Config padrão:** `{"automationId":"","delaySeconds":"","resultVariableName":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: scheduleAutomation automationId="..." delaySeconds="..." resultVariableName="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `automationId` | `string` | sim | ID da automação (fluxo do tipo automação) a ser agendada. Pode-se utilizar variáveis, exemplo: "{{automation_id}}" |
| `delaySeconds` | `string` | sim | Tempo em segundos até a execução da automação. Pode-se utilizar variáveis, exemplo: "300" ou "{{delay}}" |
| `resultVariableName` | `string` | sim | Nome da variável que receberá o id do agendamento gerado. Somente o nome, sem chaves. Exemplo: "schedule_id" |

### cancelSchedule

Cancela um agendamento de execução de automação previamente criado (pelo elemento "Agendar execução de automação"), a partir do id do agendamento. Só tem efeito se o agendamento ainda estiver pendente (ainda não executado nem cancelado).

**No editor, escolha:** *Cancelar agendamento* **Disponível em:** Todos **Tipo interno:** `131` **Config padrão:** `{"scheduleId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: cancelSchedule scheduleId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `scheduleId` | `string` | sim | ID do agendamento a ser cancelado (o valor salvo pelo elemento de agendamento). Pode-se utilizar variáveis, exemplo: "{{schedule_id}}" |

### startCall

Faz o PABX ligar para um número de telefone e, quando a pessoa atende, entrega a chamada no destino escolhido — um ramal, uma fila de chamadas, uma URA telefônica ou um grupo de toque —, como numa chamada que chega por um número de entrada. O elemento **dispara e segue**: não espera ninguém atender e o fluxo continua pelo próximo elemento assim que o PABX aceita a chamada. O desfecho do atendimento (atendeu, ocupado, não atendeu) não volta para este fluxo; para agir sobre ele, informe `endAutomationId`.

O destino é identificado pelo **número** discado internamente (o mesmo usado nas rotas de entrada), e não pelo id do cadastro — para uma fila de chamadas e para uma URA telefônica é o campo "número" da fila. A variável de resultado recebe o identificador da chamada quando ela é aceita e fica vazia quando não é; nesse caso, uma segunda variável com o sufixo `_error` traz o motivo (destino inexistente, número inválido, bina não autorizada, limite de chamadas por minuto atingido). O elemento nunca interrompe o fluxo por erro: segue sempre pelo caminho único de saída.

O elemento exige a telefonia integrada habilitada na instância. **Limites:** o ramal só é alcançável com 4 dígitos; a bina, quando informada, precisa ser um número já cadastrado no tenant (bina padrão de um tronco ou um número de entrada), senão a chamada é recusada; e há um teto de chamadas originadas por fluxo por minuto na instância inteira, para que um fluxo em laço não derrube a telefonia. No chat de teste ("Testar") a chamada não é originada de verdade.

**Como se escreve:** `meu_rotulo: startCall number="{{chat_client_number}}" destinationType="fila" destinationId="2000" resultVariableName="chamada"`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo); caminho único.

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `number` | `string` | sim | Número de telefone que será discado. Só dígitos (um "+" inicial é removido), de 3 a 20. Aceita variáveis, por exemplo "{{chat_client_number}}". |
| `destinationType` | `string` | sim | Tipo do destino que recebe a chamada quando ela é atendida: `ramal`, `fila`, `ivr` (URA telefônica) ou `grupo_toque`. |
| `destinationId` | `string` | sim | Número pelo qual o destino é discado internamente (não é o id do cadastro). Para fila de chamadas e URA telefônica é o campo "número" da fila. Só dígitos; ramal exige 4 dígitos. Aceita variáveis. |
| `callerId` | `string` | não | Número que aparece para quem recebe a chamada. Vazio usa o padrão do tronco. Só aceita números cadastrados no tenant; um valor não autorizado recusa a chamada. Aceita variáveis. |
| `trunkName` | `string` | não | Tronco por onde a chamada deve sair. Vazio usa as rotas de saída normais. Letras minúsculas, dígitos, "_" e "-". |
| `resultVariableName` | `string` | não | Nome da variável (sem chaves) que recebe o identificador da chamada quando ela é aceita. Fica vazia em erro, e a variável com o sufixo "_error" recebe o motivo. |
| `endAutomationId` | `string` | não | ID de uma automação (fluxo do tipo automação, não URA) executada quando a chamada termina — atendida ou não —, com as variáveis da categoria "call_end" e uma cópia das variáveis de usuário deste fluxo. Omita para não acompanhar o fim. |

## Exemplos de uso

Fluxos completos que usam os elementos deste grupo. Cada exemplo foi compilado pelo próprio sistema antes de entrar aqui.

### Triagem por horário de funcionamento com protocolo e rodízio de plantão

Separar quem chega dentro e fora do horário de funcionamento, registrar o protocolo e a etiqueta do atendimento e encaminhar por dia e hora (domingo, plantão noturno ou fila normal).

1. **`businesshoursCheck`** — testa o momento atual contra a configuração horario_comercial: dentro do horário segue na queda para a saudação, fora dele cai no bloco closed, que avisa o cliente, registra a informação interna e encerra.
2. **`message`** — cumprimenta o cliente pelo nome quando o atendimento está dentro do horário.
3. **`protocol`** — gera o protocolo automático do atendimento.
4. **`marker`** — aplica a etiqueta de triagem no atendimento.
5. **`info`** — registra na conversa que o cliente chegou fora do horário comercial.
6. **`timetable`** — decide pelo dia e pela hora: domingo inteiro, dias úteis das 18h às 23h59 no plantão e o restante no else.
7. **`transfer`** — encaminha o atendimento para a URA de plantão (destinationType=2) ou para a distribuição normal da fila (destinationType=0).
8. **`terminate`** — encerra o caminho de domingo e o caminho fora do horário, cada um com o seu motivo.

```
checa_expediente: businesshoursCheck configId="horario_comercial" {
  closed {
    fora_aviso: message text="No momento estamos fora do horário de atendimento. Funcionamos de segunda a sexta, das 8h às 18h."
    fora_registro: info text="Cliente chegou fora do horário comercial. Aviso automático enviado e atendimento encerrado sem agente."
    fora_fim: terminate reason="Fora do horário de atendimento"
  }
}
saudacao: message text="Olá, {{chat_client_name}}! Estamos em horário de atendimento e você já vai ser atendido."
cria_protocolo: protocol type=0
etiqueta_triagem: marker markerId="etiqueta-triagem"
avisa_protocolo: message text="Seu atendimento está registrado no protocolo {{chat_protocol}}."
rodizio_plantao: timetable {
  case domingo type=0 weekDayBegin=0 weekDayEnd=0 hourBegin=0 minuteBegin=0 hourEnd=23 minuteEnd=59 {
    aviso_domingo: message text="Aos domingos atendemos apenas por mensagem, sem atendente de plantão."
    protocolo_domingo: protocol type=0
    fim_domingo: terminate reason="Atendimento de domingo"
  }
  case plantao_noturno type=0 weekDayBegin=1 weekDayEnd=5 hourBegin=18 minuteBegin=0 hourEnd=23 minuteEnd=59 {
    vai_plantao: transfer destinationType=2 destinationId="ura-plantao"
  }
  else {
    distribui_fila: transfer destinationType=0
  }
}
```

> **Resultado:** Quem escreve dentro do horário ganha protocolo e etiqueta e vai para a fila ou para o plantão conforme o dia e a hora; quem escreve fora do horário recebe o aviso e o atendimento é encerrado com o motivo registrado.

### Resumo do carrinho item a item com laço de repetição

Percorrer as linhas do carrinho sincronizado com um laço, enviando uma mensagem por item com uma pequena pausa entre elas, e fechar com o total.

1. **`newVar`** — cria a variável resumo_carrinho já vazia, para ser preenchida mais adiante no fluxo.
2. **`varCondition`** — compara a quantidade de itens do carrinho com 1: o ramo carrinho_vazio avisa e encerra, o else segue com o resumo.
3. **`jscode`** — monta o texto de abertura do resumo com a contagem de itens do carrinho.
4. **`loop`** — percorre a lista do carrinho: a cada volta, o item cai em item e a posição em posicao; o corpo devolve o fluxo ao laço e a volta seguinte começa.
5. **`message`** — mostra a linha do item atual (posição, produto, quantidade e valor) e depois o total do carrinho.
6. **`sleep`** — espera um segundo entre uma linha e outra do carrinho, para as mensagens não chegarem todas de uma vez.
7. **`terminate`** — encerra o atendimento depois do resumo (ou avisa o carrinho vazio).

```
comeca_resumo: newVar variableName="resumo_carrinho" value=""
confere_carrinho: varCondition value="{{chat_cart_items_count}}" {
  case carrinho_vazio conditionOperator="<" conditionValue="1" {
    sem_itens: message text="Seu carrinho está vazio no momento, {{chat_client_name}}. Quer ver as novidades da loja?"
    fim_sem_itens: terminate reason="Carrinho vazio"
  }
  else {
    cabecalho: message text="Confira o que já está no seu carrinho:"
    prepara_titulo: jscode code="vars[\"resumo_carrinho\"] = \"Carrinho com \" + vars[\"chat_cart_items_count\"] + \" itens\""
    laco_itens: loop mode="forEach" list="{{chat_cart_lines}}" itemVar="item" indexVar="posicao" {
      body {
        mostra_item: message text="{{posicao}}. {{item.product_name}} - quantidade {{item.product_quantity}} - valor unitário {{item.product_value}}"
        pausa_envio: sleep time=1 -> laco_itens
      }
    }
    mostra_total: message text="{{resumo_carrinho}}. Total: {{chat_cart_total}}."
    fim_com_itens: terminate reason="Resumo do carrinho enviado"
  }
}
```

> **Resultado:** O cliente recebe uma lista organizada, com um item por mensagem e o total no fim; com o carrinho vazio, recebe o aviso e o atendimento encerra.

### Orçamento com acompanhamento agendado e cancelamento

Perguntar quando o cliente quer receber o orçamento, agendar a execução de uma automação de retorno e cancelar esse agendamento se o cliente responder antes.

1. **`options`** — pergunta se o cliente quer o orçamento agora ou amanhã e tenta de novo (duas vezes) quando não entende a resposta.
2. **`message`** — confirma a escolha do cliente e explica o que vai acontecer em cada caminho.
3. **`scheduleAutomation`** — agenda a automação de orçamento para 10 minutos depois (ou a de acompanhamento para 24 horas) e guarda o id do agendamento em uma variável.
4. **`waitMessage`** — para o fluxo até o cliente enviar uma nova mensagem.
5. **`cancelSchedule`** — cancela o agendamento pendente pelo id guardado, porque o cliente respondeu antes.
6. **`info`** — registra no atendimento o id do agendamento criado.
7. **`sleep`** — dá uma pequena pausa antes de encerrar o caminho do amanhã, para o cliente ler a confirmação.
8. **`varCondition`** — no caminho sem escolha, verifica se a fila do atendimento comercial cuida do assunto (operador in) para encaminhar via transfer; senão encerra.
9. **`transfer`** — encaminha para a distribuição normal da fila no caminho de fallback.
10. **`terminate`** — encerra os caminhos do agora, do amanhã e da falta de escolha.

```
pergunta_quando: options text="Posso te mandar o orçamento agora ou prefere que eu retome amanhã?" type=0 errorRetryCount=2 errorRetryMessage="Não entendi. Toque em uma das opções acima, por favor." {
  case agora text="Quero agora" {
    manda_agora: message text="Perfeito! Estou montando o orçamento e te envio por aqui em instantes."
    agenda_retorno: scheduleAutomation automationId="automacao-orcamento" delaySeconds="600" resultVariableName="agendamento_orcamento"
    aguarda_cliente: waitMessage
    cancela_retorno: cancelSchedule scheduleId="{{agendamento_orcamento}}"
    cliente_respondeu: message text="Recebi sua mensagem, {{chat_client_name}}! O acompanhamento automático foi cancelado e eu sigo com você por aqui."
    fim_agora: terminate reason="Cliente respondeu antes do retorno programado"
  }
  case amanha text="Prefiro amanhã" {
    combinado: message text="Combinado! Vou retomar este assunto amanhã pela manhã por aqui mesmo."
    agenda_manha: scheduleAutomation automationId="automacao-followup" delaySeconds="86400" resultVariableName="agendamento_followup"
    registro_agenda: info text="Retorno agendado para daqui a 24 horas. Id do agendamento: {{agendamento_followup}}."
    respira: sleep time=2
    fim_amanha: terminate reason="Retorno agendado pelo cliente"
  }
  else {
    sem_escolha: varCondition value="{{chat_fila}}" {
      case fila_comercial conditionOperator="in" conditionValue="Comercial" {
        encaminha_fila: transfer destinationType=0
      }
      else {
        sem_encaminhamento: message text="Vou encerrar por aqui, mas você pode escrever de novo a qualquer momento."
        fim_sem_escolha: terminate reason="Cliente não escolheu uma opção"
      }
    }
  }
}
```

> **Resultado:** O cliente escolhe quando quer o orçamento; ou o retorno automático fica agendado, ou é cancelado porque ele respondeu antes, e o atendimento encerra com o motivo certo.

### Classificar o cliente com código, variáveis e gatilhos

Descobrir no início do atendimento se o cliente já é cadastrado, gravar a fila de destino em uma variável e usar gatilhos para que a automação pare de se repetir em quem já foi classificado.

1. **`jscode`** — roda um trecho de JavaScript que olha o documento do contato e grava cadastrado ou novo na variável tipo_cliente.
2. **`newVar`** — grava o nome da fila de destino na variável fila_destino, escolhendo entre Clientes e Novos atendimentos.
3. **`marker`** — etiqueta o atendimento para a triagem visual na fila.
4. **`protocol`** — gera o protocolo automático do atendimento antes de qualquer desvio.
5. **`message`** — informa o protocolo ao cliente.
6. **`varCondition`** — usa um ramo de operador (=) para o cliente cadastrado e um ramo de expressão (!contact_document) para o cliente novo, deixando o else para os casos que não casarem.
7. **`removeTrigger`** — no caminho do cadastrado, remove o gatilho que provocou a execução, para a automação não se repetir na mesma mensagem.
8. **`setTriggers`** — aplica o conjunto de gatilhos do atendimento já classificado.
9. **`removeAllTriggers`** — no caminho do cliente novo, limpa todos os gatilhos do atendimento antes de encaminhar.
10. **`execAutomation`** — dispara a automação que sincroniza os dados do cliente no CRM antes do encaminhamento.
11. **`transfer`** — encaminha para a fila de clientes (distribuição normal) ou para a URA de cadastro (destinationType=2).
12. **`terminate`** — encerra o caminho de quem não entrou em nenhuma classificação.

```
identifica_tipo: jscode code="vars[\"tipo_cliente\"] = vars[\"contact_document\"] ? \"cadastrado\" : \"novo\""
define_fila: newVar variableName="fila_destino" value="{{tipo_cliente == \"cadastrado\" ? \"Clientes\" : \"Novos atendimentos\"}}"
etiqueta_cadastro: marker markerId="etiqueta-triagem"
cria_protocolo: protocol type=0
avisa_protocolo: message text="Atendimento registrado no protocolo {{chat_protocol}}."
decide_caminho: varCondition value="{{tipo_cliente}}" {
  case cadastrado conditionOperator="=" conditionValue="cadastrado" {
    tira_gatilho: removeTrigger
    aplica_gatilhos: setTriggers triggerSetId=0
    sincroniza_crm: execAutomation automationId="automacao-crm"
    avisa_fila: message text="Cadastro localizado. Vou te encaminhar para a fila {{fila_destino}}."
    encaminha_cadastrado: transfer destinationType=0
  }
  case novo_contato conditionOperator="expression" conditionValue="!contact_document" {
    limpa_gatilhos: removeAllTriggers
    acolhe_novo: message text="Não encontrei seu cadastro por aqui. Vou te encaminhar para o time de novos clientes para agilizarmos."
    encaminha_novo: transfer destinationType=2 destinationId="ura-cadastro"
  }
  else {
    sem_classificacao: message text="Vou encaminhar seu atendimento para a equipe responsável."
    fim_sem_classificacao: terminate reason="Sem classificação automática"
  }
}
```

> **Resultado:** O cliente cadastrado cai na fila certa com a etiqueta e o protocolo e sem a automação repetindo o trabalho; o cliente novo vai para a URA de cadastro; o resto é encerrado com o motivo registrado.

### Retorno por ligação: oferta, confirmação e desfecho da chamada

Oferecer um retorno por telefone num fluxo por mensagem e tratar o que acontece depois da chamada (que é disparada pelo elemento de discagem e devolve o desfecho numa automação de fim de ligação).

1. **`startCall`** — é o elemento de voz que disca para o telefone do atendimento; o exemplo usa o pedido por mensagem e, na automação de voz, o startCall aponta no campo endAutomationId a automação de fim de ligação que trata o desfecho (atendeu, não atendeu, ocupado) — aqui ele é citado como o passo que faz a ponte entre a conversa e a chamada.
2. **`message`** — oferece o retorno por telefone antes de pedir qualquer dado.
3. **`question`** — pergunta se o cliente quer receber a ligação e guarda o SIM ou NAO na variável quer_ligacao.
4. **`varCondition`** — compara a resposta em maiúsculas (filtro toUpperCase) procurando o texto SIM no ramo decide_retorno.
5. **`info`** — registra internamente que o cliente aceitou o retorno por telefone.
6. **`sleep`** — espera dois segundos antes de seguir, para o cliente ler a confirmação.
7. **`waitMessage`** — para o fluxo até o cliente escrever de novo, o que acontece quando a ligação termina.
8. **`terminate`** — encerra o atendimento nos dois caminhos, com o motivo da escolha do cliente.

```
oferece_ligacao: message text="Se preferir, eu peço para te ligarmos e resolvemos por telefone."
confirma_ligacao: question varName="quer_ligacao" text="Responda SIM para receber a ligação ou NAO para continuar por mensagem."
decide_retorno: varCondition value="{{quer_ligacao | toUpperCase}}" {
  case aceita conditionOperator="in" conditionValue="SIM" {
    confirma_retorno: message text="Combinado! Registrei o pedido de ligação para o número {{chat_client_number}}."
    registra_pedido: info text="Cliente aceitou o retorno por telefone. O pedido fica registrado para a discagem pela automação de voz."
    pausa: sleep time=2
    aguarda_cliente: waitMessage
    apos_ligacao: message text="Se a ligação não completou, escreva aqui que eu sigo com você por mensagem."
    fim_retorno: terminate reason="Retorno por telefone solicitado"
  }
  else {
    continua_chat: message text="Sem problema! Seguimos por aqui. Escreva o que você precisa que eu te ajudo."
    fim_chat: terminate reason="Cliente preferiu continuar por mensagem"
  }
}
```

> **Resultado:** O cliente que aceita recebe a confirmação e tem o pedido de ligação registrado; quem prefere continuar escrevendo segue no chat. Nos dois casos o atendimento encerra com o motivo registrado.

---

# Atendimento, fila e bloqueios

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-atendimento.html*

**Resumo.** Abrir, localizar, distribuir, travar e liberar o atendimento. (17 elementos)

Abrir, localizar, distribuir, travar e liberar o atendimento.

| Elemento | O que faz |
|---|---|
| openChat | Abre um novo atendimento com base no número de telefone informado. Em fila Telegram, o número é resolvido para a conta correspondente no Tel |
| openChatCloud | Abre um novo atendimento com base no número de telefone informado. |
| searchChat | Busca um atendimento atualmente em aberto, em andamento, com base no dado informado e associa-o ao fluxo corrente. |
| queueChats | Lista os atendimentos ABERTOS de uma fila no momento da execução e grava o resultado em variáveis, sem alterar nada. Só leitura; tem saída ú |
| addToWaitingList | Envia o atendimento associado ao fluxo para a fila de espera. |
| removeFromWaitingList | Remove o atendimento associado ao fluxo da fila de espera. |
| lock | Aplica um bloqueio ao atendimento associado, vinculando a um agente específico, de forma que o atendimento não possa ser |
| blockChatManualEnd | Impede que o atendimento associado ao fluxo seja encerrado manualmente por um agente humano. Se nenhum atendimento associado estiver disponí |
| unblockChatManualEnd | Remove o impedimento de encerramento manual por um agente humano do atendimento associado ao fluxo. Se nenhum atendimento associado estiver |
| blockChatManualTransfer | Impede que o atendimento associado ao fluxo seja transferido manualmente por um agente humano — para outro agente, para a fila ou por filtro |
| unblockChatManualTransfer | Remove o impedimento de transferência manual por um agente humano do atendimento associado ao fluxo. Se nenhum atendimento associado estiver |
| userAvailable | Verifica o estado de um agente de atendimento com base em seu ID, salvando o resultado em uma variável. |
| sendNotification | Envia uma notificação para um ou mais usuários do sistema (agentes, supervisores ou administradores). |
| sendAlert | Envia um alerta para um conjunto de usuários do sistema. |
| showSnackNotification | Exibe uma notificação de snack para o agente responsável pelo atendimento associado ao fluxo. |
| addChatGuests | Convida um ou mais agentes para o atendimento, com o mesmo efeito do diálogo "Convidados" da tela do agente: os convidados passam a ver o at |
| removeChatGuests | Remove agentes convidados do atendimento, com o mesmo efeito de o agente desmarcá-los no diálogo "Convidados": o convidado deixa de ver o at |

### openChat

Abre um novo atendimento com base no número de telefone informado. Em fila Telegram, o número é resolvido para a conta correspondente no Telegram antes de abrir o atendimento; se a pessoa não tiver Telegram, ou não permitir ser encontrada pelo telefone, o atendimento não é aberto (NOT_ON_WHATSAPP, o mesmo código do número sem WhatsApp numa fila WAMD). Vale apenas para o tipo de fila Telegram atual (conta + bot), e não para as filas antigas TG e TG Bot, que não abrem atendimento ativo.

> FILA E ASSOCIAÇÃO (queueId, opcional; vazio = a fila do fluxo): sem queueId, destinationType, destinationId e resultVariableName, é o elemento de sempre — o atendimento aberto é ASSOCIADO ao fluxo. Com qualquer um desses campos preenchido (destinationType diferente de 0): se a fila (a informada, ou a do fluxo quando queueId está vazio) for a própria fila do fluxo e o fluxo ainda não tiver atendimento, associa do mesmo jeito; em QUALQUER outro caso (fila diferente, ou fluxo que já tem atendimento) o atendimento é aberto SEM associar — o fluxo continua no seu contexto, os elementos seguintes NÃO agem sobre o novo atendimento (para agir nele use o campo chatId de message, sendTemplate, marker, transfer, terminate etc. com a variável de resultado), e as variáveis de usuário do fluxo são copiadas para ele sem sobrescrever as dele. Nesse modo o elemento roda também em automação que já tem atendimento. resultVariableName (vale com ou sem queueId) recebe o ID do atendimento e resultVariableName + "_error" o código da recusa ("" em sucesso). Na aba "Testar" nada é aberto sem associar (VIRTUAL_CHAT). DESTINO (destinationType/destinationId, opcional; vale com ou sem queueId, associando ou não, e só para atendimento RECÉM-aberto): 0 distribuição normal da fila; 1 um atendente específico (precisa estar disponível, poder receber atendimentos e estar vinculado à fila; senão distribuição normal com USER_UNAVAILABLE); 2 um fluxo — uma URA recebe o atendimento sem passar por atendente (um assistente de IA é uma URA com o elemento de assistente), uma automação roda sobre ele depois da distribuição normal. Se já havia atendimento aberto para o número ele é reaproveitado sem aplicar o destino e, no modo sem associar, o erro é CHAT_OPEN.

**No editor, escolha:** *Abrir atendimento* **Disponível em:** WAMD,Telegram **Tipo interno:** `29` **Config padrão:** `{"countryCode":"","phoneNumber":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: openChat countryCode="..." phoneNumber="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `countryCode` | `string` | sim | O código do país de onde o número de telefone pertence. Deve ser informado no formato ISO 3166-1 alpha-2 (ex: BR, US, ES, etc). Informar DNV se não houver correspondência ou a informação não estiver disponível. Pode-se utilizar variáveis. |
| `phoneNumber` | `string` | sim | O número de telefone do destinatário para abertura do atendimento. Deve ser informado no formato internacional sem o + (ex: 5511987654321). |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### openChatCloud

Abre um novo atendimento com base no número de telefone informado.

> Esse elemento deve ser utilizado em filas do tipo WA Cloud API enquanto o openChat deve ser utilizado em filas WAMD. FILA E ASSOCIAÇÃO (queueId, opcional; vazio = a fila do fluxo): sem queueId, destinationType, destinationId e resultVariableName, é o elemento de sempre — o atendimento aberto é ASSOCIADO ao fluxo. Com qualquer um desses campos preenchido (destinationType diferente de 0): se a fila (a informada, ou a do fluxo quando queueId está vazio) for a própria fila do fluxo e o fluxo ainda não tiver atendimento, associa do mesmo jeito; em QUALQUER outro caso (fila diferente, ou fluxo que já tem atendimento) o atendimento é aberto SEM associar — o fluxo continua no seu contexto, os elementos seguintes NÃO agem sobre o novo atendimento (para agir nele use o campo chatId de message, sendTemplate, marker, transfer, terminate etc. com a variável de resultado), e as variáveis de usuário do fluxo são copiadas para ele sem sobrescrever as dele. Nesse modo o elemento roda também em automação que já tem atendimento. resultVariableName (vale com ou sem queueId) recebe o ID do atendimento e resultVariableName + "_error" o código da recusa ("" em sucesso). Na aba "Testar" nada é aberto sem associar (VIRTUAL_CHAT). DESTINO (destinationType/destinationId, opcional; vale com ou sem queueId, associando ou não, e só para atendimento RECÉM-aberto): 0 distribuição normal da fila; 1 um atendente específico (precisa estar disponível, poder receber atendimentos e estar vinculado à fila; senão distribuição normal com USER_UNAVAILABLE); 2 um fluxo — uma URA recebe o atendimento sem passar por atendente (um assistente de IA é uma URA com o elemento de assistente), uma automação roda sobre ele depois da distribuição normal. Se já havia atendimento aberto para o número ele é reaproveitado sem aplicar o destino e, no modo sem associar, o erro é CHAT_OPEN. No openChatCloud, a URA de destino só é iniciada DEPOIS do envio bem-sucedido do template, então o primeiro elemento dela deve ESPERAR a resposta do cliente (question, options ou waitMessage). No modo sem associar, se já houver atendimento aberto para o número, o template NÃO é enviado. O template precisa ser da fila escolhida (TEMPLATE_QUEUE_MISMATCH). Para só enviar um template, sem abrir atendimento, use sendTemplate com phoneNumber.

**No editor, escolha:** *Abrir atendimento (Cloud)* **Disponível em:** WA Cloud API **Tipo interno:** `31` **Config padrão:** `{"countryCode":"","phoneNumber":"","templateId":0,"templateData":[],"nextElementId":""}`

**Como se escreve:** `meu_rotulo: openChatCloud countryCode="..." phoneNumber="..." templateId=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `countryCode` | `string` | sim | O código do país de onde o número de telefone pertence. Deve ser informado no formato ISO 3166-1 alpha-2 (ex: BR, US, ES, etc). Informar DNV se não houver correspondência ou a informação não estiver disponível. Pode-se utilizar variáveis. |
| `phoneNumber` | `string` | sim | O número de telefone do destinatário para abertura do atendimento. Deve ser informado no formato internacional sem o + (ex: 5511987654321). |
| `templateId` | `number` | sim | ID do template de mensagem pré-aprovado que será enviado ao cliente para abertura do atendimento. Não se pode utilizar variáveis. |
| `templateData` | `string[]` |  | Lista de dados que serão utilizados para preencher o template de mensagem. Pode-se utilizar variáveis no conteúdo, exemplo: ["{{data1}}", "{{data2}}"] |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### searchChat

Busca um atendimento atualmente em aberto, em andamento, com base no dado informado e associa-o ao fluxo corrente.

> Caso o fluxo de execução já esteja associado a um atendimento, esse elemento será ignorado.

**No editor, escolha:** *Buscar atendimento* **Disponível em:** Todos **Tipo interno:** `30` **Config padrão:** `{"searchField":"clientNumber","searchValue":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: searchChat searchField="clientNumber" searchValue="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `searchField` | `"clientNumber" \| "protocol" \| "id" \| "clientId" \| "clientDocument" \| "clientData" \| "clientProfileName" \| "clientEmail"` | sim | Campo que será utilizado para buscar o atendimento. clientNumber - Número de telefone do cliente, protocol - Protocolo do atendimento, id - ID do atendimento, clientId - ID do cliente no serviço de mensageria, clientDocument - Documento do cliente conforme cadastrado no contato, clientData - Dado livre do cliente, clientProfileName - Nome do perfil do cliente, clientEmail - Email do cliente conforme cadastrado no contato associado |
| `searchValue` | `string` | sim | Valor que será utilizado para buscar o atendimento. Esse valor será comparado com o valor do campo especificado em searchField. Pode-se utilizar variáveis no conteúdo, exemplo: "{{search_value}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### queueChats

Lista os atendimentos ABERTOS de uma fila no momento da execução e grava o resultado em variáveis, sem alterar nada. Só leitura; tem saída única.

> FILA: queueId (ID da fila, aceita variável). Vazio = a fila do fluxo — numa automação ela costuma ser a fila TÉCNICA em que a automação roda (a fila de automações do funil, do contato etc.), e não a que você quer observar: informe a fila explicitamente. Fila inexistente ou desativada: lista vazia, contadores 0 e o código do erro em resultVariableName + "_error" (QUEUE_NOT_FOUND ou QUEUE_DISABLED; o terceiro código possível é FLOW_TYPE_UNSUPPORTED, fora de automação). ESTADOS (status), exclusivos entre si nesta ordem de precedência: 4 - em URA (inclui atendimento com assistente de IA; uma automação rodando sobre o atendimento NÃO conta como URA), 3 - na sala de espera, 2 - com atendente (inclui atendente robô), 1 - aguardando atendente na fila (inclui o recém-aberto ainda não distribuído), 0 - todos os abertos. O "aguardando" daqui não inclui URA nem sala de espera, diferente do indicador "Aguardando atendimento na fila" dos relatórios de SLA. ORDEM: com status 1, a ordem real de distribuição da fila (prioridade, depois antiguidade); nos demais, do mais antigo para o mais novo. VARIÁVEIS criadas (resultVariableName = nome escolhido): resultVariableName: lista (até limit itens, padrão 100, máximo 500) de objetos com id (ID do atendimento — use no campo chatId dos outros elementos), protocol, client_name, client_number, client_id, contact_id, agent_id, agent_name, on_ivr (0/1), ivr_id (0 fora de URA), on_waiting_room (0/1), marker_id, begin_time e wait_seconds (segundos desde a ABERTURA do atendimento, não desde a entrada na fila); resultVariableName + "_count": total do estado pedido, SEM o limite; resultVariableName + "_open", "_waiting", "_assigned", "_waiting_room" e "_on_ivr": contadores de cada estado; resultVariableName + "_error": "" em sucesso ou o código do erro. PARA PERCORRER A LISTA use o elemento loop (type 144) em modo forEach com list "{{nome}}" e maxIterations >= limit (acima do teto o laço não executa nenhuma volta). Valem os tetos por turno da automação (1.000 elementos e 100 mensagens por padrão): uma lista grande com envio de mensagem a cada item estoura o turno. Para só saber QUANTOS atendimentos há na fila do atendimento, sem lista, use as variáveis de sistema chat_queue_open_count, chat_queue_waiting_count, chat_queue_assigned_count, chat_queue_waiting_room_count e chat_queue_on_ivr_count (categoria chat). Só existe em AUTOMAÇÕES: a lista traz dados de outros clientes, que não podem ficar ao alcance de um atendimento de URA. Numa URA (ou URA telefônica) a gravação do fluxo recusa o elemento e, se ele estiver lá mesmo assim, NÃO executa: lista vazia, contadores 0 e resultVariableName + "_error" = FLOW_TYPE_UNSUPPORTED, e o fluxo segue. Na aba "Testar" a fila é simulada: lista vazia e contadores 0.

**No editor, escolha:** *Consultar atendimentos da fila* **Disponível em:** Todos **Tipo interno:** `145` **Config padrão:** `{"status":0,"resultVariableName":"","nextElementId":"","queueId":"","limit":100}`

**Como se escreve:** `meu_rotulo: queueChats status=0 resultVariableName="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `status` | `0 \| 1 \| 2 \| 3 \| 4` | sim | Estado dos atendimentos listados. 0 - todos os abertos, 1 - aguardando atendente, 2 - com atendente, 3 - na sala de espera, 4 - em URA (inclui assistente de IA) |
| `resultVariableName` | `string` | sim | Nome da variável (sem chaves) que recebe a lista. Também são criadas resultVariableName + "_count", "_open", "_waiting", "_assigned", "_waiting_room", "_on_ivr" e "_error" ("" em sucesso ou QUEUE_NOT_FOUND, QUEUE_DISABLED, FLOW_TYPE_UNSUPPORTED — fora de automação). Só letras sem acento, números e _, começando por letra ou _, até 80 caracteres; nem o nome nem os derivados podem ser variável de sistema. Exemplo: "fila_aguardando" |

### addToWaitingList

Envia o atendimento associado ao fluxo para a fila de espera.

> Atendimentos na fila de espera não são distribuídos automaticamente para os agentes, sendo necessário que um agente manualmente puxe o atendimento. Caso o fluxo não possua um atendimento associado esse elemento é ignorado. OUTRO ATENDIMENTO (chatId, opcional): informe o ID de outro atendimento aberto — por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats — para aplicar o elemento a ele. O fluxo continua no seu próprio contexto (as variáveis e o atendimento do fluxo não mudam) e o elemento passa a rodar também em automação sem atendimento. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Vazio = comportamento acima.

**No editor, escolha:** *Adicionar à lista de espera* **Disponível em:** Todos **Tipo interno:** `68` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: addToWaitingList`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### removeFromWaitingList

Remove o atendimento associado ao fluxo da fila de espera.

> Caso o fluxo não possua um atendimento associado esse elemento é ignorado. OUTRO ATENDIMENTO (chatId, opcional): informe o ID de outro atendimento aberto — por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats — para aplicar o elemento a ele. O fluxo continua no seu próprio contexto (as variáveis e o atendimento do fluxo não mudam) e o elemento passa a rodar também em automação sem atendimento. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Vazio = comportamento acima.

**No editor, escolha:** *Remover da lista de espera* **Disponível em:** Todos **Tipo interno:** `69` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: removeFromWaitingList`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### lock

Aplica um bloqueio ao atendimento associado, vinculando a um agente específico, de forma que o atendimento não possa ser

> recebido por outro atendente até que a trava seja removida. Só pode existir um bloqueio por atendimento. Se um novo bloqueio for aplicado, o anterior será removido. OUTRO ATENDIMENTO (chatId, opcional): informe o ID de outro atendimento aberto — por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats — para aplicar o elemento a ele. O fluxo continua no seu próprio contexto (as variáveis e o atendimento do fluxo não mudam) e o elemento passa a rodar também em automação sem atendimento. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Vazio = comportamento acima.

**No editor, escolha:** *Bloquear atendimento* **Disponível em:** Todos **Tipo interno:** `25` **Config padrão:** `{"userId":"","lockTime":0,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: lock userId="..." lockTime=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `userId` | `string` | sim | ID do agente ao qual o atendimento será vinculado. Somente esse agente poderá receber o atendimento até que ele seja desbloqueado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{user_id}}" |
| `lockTime` | `number` | sim | Tempo em segundos que o atendimento ficará bloqueado. Se 0, o atendimento será desbloqueado imediatamente, inclusive se ele possuir outro bloqueio anterior aplicado. Não se pode utilizar variáveis. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### blockChatManualEnd

Impede que o atendimento associado ao fluxo seja encerrado manualmente por um agente humano. Se nenhum atendimento associado estiver disponível, esse elemento será ignorado. Após a execução desse elemento, o atendimento não poderá ser encerrado manualmente por um agente humano, somente poderá ser encerrado por automação ou por um supervisor / administrador. Não afeta a transferência manual, que tem o seu próprio elemento (blockChatManualTransfer).

> OUTRO ATENDIMENTO (chatId, opcional): informe o ID de outro atendimento aberto — por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats — para aplicar o elemento a ele. O fluxo continua no seu próprio contexto (as variáveis e o atendimento do fluxo não mudam) e o elemento passa a rodar também em automação sem atendimento. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Vazio = comportamento acima.

**No editor, escolha:** *Impedir encerramento manual* **Disponível em:** Todos **Tipo interno:** `84` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: blockChatManualEnd`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### unblockChatManualEnd

Remove o impedimento de encerramento manual por um agente humano do atendimento associado ao fluxo. Se nenhum atendimento associado estiver disponível, esse elemento será ignorado. Após a execução desse elemento, o atendimento poderá novamente ser encerrado manualmente por um agente humano caso este estivesse bloqueado. Caso o atendimento não possuísse bloqueio de encerramento, esse elemento será ignorado. Não afeta o impedimento de transferência manual (unblockChatManualTransfer).

> OUTRO ATENDIMENTO (chatId, opcional): informe o ID de outro atendimento aberto — por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats — para aplicar o elemento a ele. O fluxo continua no seu próprio contexto (as variáveis e o atendimento do fluxo não mudam) e o elemento passa a rodar também em automação sem atendimento. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Vazio = comportamento acima.

**No editor, escolha:** *Desimpedir encerramento manual* **Disponível em:** Todos **Tipo interno:** `85` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: unblockChatManualEnd`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### blockChatManualTransfer

Impede que o atendimento associado ao fluxo seja transferido manualmente por um agente humano — para outro agente, para a fila ou por filtro de distribuição. Se nenhum atendimento associado estiver disponível, esse elemento será ignorado. Após a execução desse elemento, o atendimento não poderá ser transferido manualmente por um agente humano; somente poderá ser transferido pelo próprio fluxo (elemento transfer, assistente de IA) ou por um supervisor / administrador. O impedimento acompanha o atendimento até ser removido pelo unblockChatManualTransfer ou até o atendimento ser encerrado, inclusive se ele for transferido pelo fluxo ou por um supervisor. Não afeta o encerramento manual, que tem o seu próprio elemento (blockChatManualEnd).

> OUTRO ATENDIMENTO (chatId, opcional): informe o ID de outro atendimento aberto — por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats — para aplicar o elemento a ele. O fluxo continua no seu próprio contexto (as variáveis e o atendimento do fluxo não mudam) e o elemento passa a rodar também em automação sem atendimento. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Vazio = comportamento acima.

**No editor, escolha:** *Impedir transferência manual* **Disponível em:** Todos **Tipo interno:** `146` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: blockChatManualTransfer`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### unblockChatManualTransfer

Remove o impedimento de transferência manual por um agente humano do atendimento associado ao fluxo. Se nenhum atendimento associado estiver disponível, esse elemento será ignorado. Após a execução desse elemento, o atendimento poderá novamente ser transferido manualmente por um agente humano caso este estivesse bloqueado. Caso o atendimento não possuísse bloqueio de transferência, esse elemento será ignorado. Não afeta o impedimento de encerramento manual (unblockChatManualEnd).

> OUTRO ATENDIMENTO (chatId, opcional): informe o ID de outro atendimento aberto — por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats — para aplicar o elemento a ele. O fluxo continua no seu próprio contexto (as variáveis e o atendimento do fluxo não mudam) e o elemento passa a rodar também em automação sem atendimento. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Vazio = comportamento acima.

**No editor, escolha:** *Desimpedir transferência manual* **Disponível em:** Todos **Tipo interno:** `147` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: unblockChatManualTransfer`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### userAvailable

Verifica o estado de um agente de atendimento com base em seu ID, salvando o resultado em uma variável.

**No editor, escolha:** *Verificar disponibilidade do usuário* **Disponível em:** Todos **Tipo interno:** `16` **Config padrão:** `{"variableName":"","userId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: userAvailable variableName="..." userId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `variableName` | `string` | sim | Nome da variável que será criada e receberá o resultado da verificação. Se o agente for encontrado, a variável conterá um objeto com todas as variáveis de agente como propriedades. Adicionar somente o nome da variável, sem chaves. Exemplo: "user_available" |
| `userId` | `string` | sim | ID do agente de atendimento que será verificado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{user_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### sendNotification

Envia uma notificação para um ou mais usuários do sistema (agentes, supervisores ou administradores).

**No editor, escolha:** *Enviar notificação* **Disponível em:** Todos **Tipo interno:** `33` **Config padrão:** `{"selectionMode":0,"userId":"","usersIds":[],"text":"","type":0,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: sendNotification selectionMode=0 text="..." type=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `selectionMode` | `0 \| 1` | sim | Usuários selecionados a partir de uma lista, cujos IDs ficam salvos na lista usersIds, 0 - Um único usuário especificado pela variável userId |
| `userId` | `string` |  | ID do usuário de destino. Pode-se utilizar variáveis, exemplo: "{{user_id}}". Só é utilizando caso sendTo seja 0. |
| `usersIds` | `string[]` |  | Lista de IDs dos usuários que receberão a notificação. Não se pode utilizar variáveis. Só é utilizando caso sendTo seja 1. Ao menos um usuário deve ser informado. |
| `type` | `0 \| 1 \| 2 \| 3` | sim | Tipo da notificação. 0 - Informação, 1 - Sucesso, 2 - Alerta, 3 - Erro |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### sendAlert

Envia um alerta para um conjunto de usuários do sistema.

**No editor, escolha:** *Enviar alerta* **Disponível em:** Todos **Tipo interno:** `22` **Config padrão:** `{"nextElementId":"","text":"","fileChooseType":0,"fileId":"","usersIds":[]}`

**Como se escreve:** `meu_rotulo: sendAlert usersIds=[]`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `usersIds` | `string[]` | sim | Lista de IDs dos usuários que receberão o alerta. Não se pode utilizar variáveis. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma |
| `text` | `string` |  | Texto da mensagem que será enviada. Pode-se utilizar variáveis no conteúdo, exemplo: "Olá {{chat_client_name}}, como posso ajudar?" |
| `fileChooseType` | `0 \| 1` |  | Tipo de processo de escolha do arquivo pelo usuário durante a configuração do elemento. 0 - Será apresentada uma lista de seleção de arquivos com os arquivos da galeria, 1 - Caixa de texto, para que digite o ID ou variável contendo o ID. |

### showSnackNotification

Exibe uma notificação de snack para o agente responsável pelo atendimento associado ao fluxo.

> Caso o fluxo não possua um atendimento associado ou o atendimento não possua um agente esse elemento é ignorado.

**No editor, escolha:** *Exibir notificação rápida* **Disponível em:** Todos **Tipo interno:** `72` **Config padrão:** `{"message":"","duration":0,"buttonText":"","style":"default","nextElementId":""}`

**Como se escreve:** `meu_rotulo: showSnackNotification message="..." buttonText="..." style="default"`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `message` | `string` | sim | Mensagem que será exibida na notificação de snack. Pode-se utilizar variáveis no conteúdo, exemplo: "Nova notificação: {{notification_message}}" |
| `duration` | `number` |  | Duração em milliseconds que a notificação de snack será exibida. Não se pode utilizar variáveis. Exemplo: 2000 para 2 segundos. |
| `buttonText` | `string` | sim | Texto do botão que será exibido na notificação de snack. Pode-se utilizar variáveis no conteúdo, exemplo: "Fechar {{notification_type}}" |
| `style` | `"default" \| "info" \| "success" \| "alert" \| "warning" \| "danger"` | sim | Estilo visual da notificação de snack. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### addChatGuests

Convida um ou mais agentes para o atendimento, com o mesmo efeito do diálogo "Convidados" da tela do agente: os convidados passam a ver o atendimento e as mesmas mensagens que o atendente atribuído e podem enviar mensagens nele; cada convite registra uma mensagem de sistema no atendimento. Saída única; o fluxo sempre segue.

> USUÁRIOS (userIds): IDs de usuários separados por vírgula ("12,15") ou uma variável que contenha um ID ou uma lista de IDs (ex.: "{{agentes}}"). No máximo 20 por elemento. Os IDs dos usuários estão em automations_get_system_data (types ["users"]). REGRAS (as mesmas da tela do agente): o atendimento precisa ter um atendente atribuído e estar FORA de URA — numa URA, sem chatId, o atendimento do próprio fluxo está em URA e nada é feito; use o elemento numa automação (por exemplo, disparada por gatilho depois da atribuição) ou com chatId de outro atendimento. Só usuários do tipo agente podem ser convidados; o próprio atendente atribuído e quem já é convidado são ignorados. O convidado não precisa estar online. Se o atendimento voltar para a fila ou para uma URA, os convidados são removidos automaticamente. O que não pôde ser feito (usuário inexistente, que não é agente, já convidado; atendimento sem atendente, em URA ou em encerramento) é ignorado sem interromper o fluxo e registrado na depuração. Os convidados atuais ficam nas variáveis de sistema chat_guests_ids_list e chat_guests_ids_count. Na aba "Testar" os convidados não são alterados. Para remover convidados use removeChatGuests. OUTRO ATENDIMENTO (chatId, opcional): informe o ID de outro atendimento aberto — por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats — para aplicar o elemento a ele. O fluxo continua no seu próprio contexto (as variáveis e o atendimento do fluxo não mudam) e o elemento passa a rodar também em automação sem atendimento. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Vazio = comportamento acima.

**No editor, escolha:** *Adicionar convidados* **Disponível em:** Todos **Tipo interno:** `153` **Config padrão:** `{"nextElementId":"","userIds":""}`

**Como se escreve:** `meu_rotulo: addChatGuests`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |
| `userIds` | `string` |  | IDs dos agentes a convidar, separados por vírgula (ex.: "12,15"), ou uma variável com um ID ou uma lista de IDs (ex.: "{{agentes}}"). Obrigatório; no máximo 20. Só usuários do tipo agente são aceitos. |
| `chatId` | `string` |  | ID de OUTRO atendimento aberto sobre o qual o elemento age (ex.: um atendimento aberto pelo openChat sem associar, ou um item da lista do queueChats). Omita ou deixe vazio para agir no atendimento do fluxo, como sempre. Pode-se utilizar variáveis, exemplo: "{{novo_atendimento}}". Com chatId preenchido o elemento roda também em fluxo sem atendimento, e o fluxo continua no seu próprio contexto; atendimento não encontrado ou encerrado: nada acontece (registrado na depuração) e o fluxo segue. |

### removeChatGuests

Remove agentes convidados do atendimento, com o mesmo efeito de o agente desmarcá-los no diálogo "Convidados": o convidado deixa de ver o atendimento e uma mensagem de sistema é registrada. Saída única; o fluxo sempre segue.

> QUEM REMOVER: removeAll: true remove todos os convidados atuais (userIds é ignorado); senão, userIds com os IDs separados por vírgula ("12,15") ou uma variável com um ID ou uma lista de IDs. No máximo 20 por elemento. Quem não é convidado do atendimento é ignorado e registrado na depuração. Remover não depende de atendente atribuído nem de URA. Os convidados atuais ficam nas variáveis de sistema chat_guests_ids_list e chat_guests_ids_count. Na aba "Testar" os convidados não são alterados. Para convidar use addChatGuests. OUTRO ATENDIMENTO (chatId, opcional): informe o ID de outro atendimento aberto — por exemplo o aberto por openChat/openChatCloud sem associar, ou um item da lista do queueChats — para aplicar o elemento a ele. O fluxo continua no seu próprio contexto (as variáveis e o atendimento do fluxo não mudam) e o elemento passa a rodar também em automação sem atendimento. Atendimento não encontrado ou encerrado: nada acontece, o motivo fica na depuração e o fluxo segue. Vazio = comportamento acima.

**No editor, escolha:** *Remover convidados* **Disponível em:** Todos **Tipo interno:** `154` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: removeChatGuests`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |
| `removeAll` | `boolean` |  | true = remove TODOS os convidados atuais e ignora userIds. Padrão false. |
| `userIds` | `string` |  | IDs dos convidados a remover, separados por vírgula (ex.: "12,15"), ou uma variável com um ID ou uma lista de IDs (ex.: "{{agentes}}"). Obrigatório quando removeAll não é true; no máximo 20. |
| `chatId` | `string` |  | ID de OUTRO atendimento aberto sobre o qual o elemento age (ex.: um atendimento aberto pelo openChat sem associar, ou um item da lista do queueChats). Omita ou deixe vazio para agir no atendimento do fluxo, como sempre. Pode-se utilizar variáveis, exemplo: "{{novo_atendimento}}". Com chatId preenchido o elemento roda também em fluxo sem atendimento, e o fluxo continua no seu próprio contexto; atendimento não encontrado ou encerrado: nada acontece (registrado na depuração) e o fluxo segue. |

## Exemplos de uso

Fluxos completos que usam os elementos deste grupo. Cada exemplo foi compilado pelo próprio sistema antes de entrar aqui.

### Retomar o atendimento em aberto pelo protocolo

Quando o cliente volta a falar, localizar o atendimento que ja esta aberto pelo protocolo e devolve-lo a fila do proprio atendimento.

1. **`searchChat`** — procura um atendimento em aberto pelo campo protocol e o associa ao fluxo corrente; se o fluxo ja tem atendimento associado, o elemento e ignorado.
2. **`message`** — avisa o cliente que o atendimento {{chat_protocol}} foi localizado e que a conversa vai continuar de onde parou.
3. **`transfer`** — com destinationType=0 devolve o atendimento para a fila, na distribuicao automatica (o filtro da fila vale se existir); o fluxo termina aqui.

```
localiza: searchChat searchField="protocol" searchValue="{{chat_protocol}}"
aviso: message text="Encontrei seu atendimento de protocolo {{chat_protocol}}. Vou continuar do ponto onde paramos."
volta_fila: transfer destinationType=0 -> end
```

> **Resultado:** O cliente ve a mensagem de retomada e o atendimento volta para a fila para ser distribuido a um agente.

### Abrir um atendimento ativo pelo telefone

Criar um atendimento novo a partir do numero informado e deixar o cliente aguardando um agente dentro da propria fila do fluxo.

1. **`message`** — sauda o cliente e avisa que o atendimento sera aberto.
2. **`openChat`** — abre um atendimento com countryCode=BR e o telefone {{chat_client_number}}; sem queueId nem resultVariableName, o atendimento aberto fica associado ao fluxo. Em fila Telegram o numero precisa ter conta no Telegram (senao nada e aberto, com o codigo NOT_ON_WHATSAPP, o mesmo de numero sem WhatsApp em fila WAMD).
3. **`terminate`** — encerra a execucao do fluxo registrando o motivo e a observacao; o atendimento segue aberto e aguardando distribuicao.

```
saudacao: message text="Ola {{chat_client_name}}! Vou abrir seu atendimento agora."
abre: openChat countryCode="BR" phoneNumber="{{chat_client_number}}"
confirma: message text="Atendimento aberto. Protocolo {{chat_protocol}}, chat {{chat_id}}."
fim: terminate reason="Atendimento aberto pelo fluxo" obs="Numero com canal ativo: atendimento criado e aguardando distribuicao."
```

> **Resultado:** O cliente recebe a confirmacao com protocolo e chat, e entra na fila do fluxo esperando um agente.

### Fila de espera com agente preferencial travado

Colocar o cliente na fila de espera, checar se o agente preferencial esta livre e, se estiver, travar o atendimento para ele.

1. **`message`** — avisa o cliente que a disponibilidade de um agente sera verificada.
2. **`addToWaitingList`** — manda o atendimento associado para a fila de espera, onde ele nao e distribuido automaticamente.
3. **`userAvailable`** — verifica o agente de id 4 e grava o resultado na variavel agente (quando encontrado, a variavel traz as variaveis do agente, como agent_full_name).
4. **`varCondition`** — com value="{{agente}}" e o operador not null, decide entre entregar ao agente (ramo livre) ou manter o cliente esperando (else).
5. **`removeFromWaitingList`** — tira o atendimento da fila de espera antes de entrega-lo.
6. **`lock`** — trava o atendimento para o usuario 4 por 300 segundos, de forma que nenhum outro agente possa recebe-lo ate a trava cair.
7. **`transfer`** — com destinationType=1 e destinationId=4 entrega o atendimento direto ao agente travado e encerra o fluxo.
8. **`terminate`** — no ramo else, encerra o fluxo mantendo o cliente na fila de espera.

```
aviso: message text="Vou verificar se ha um agente livre para te atender agora."
espera: addToWaitingList
checa: userAvailable variableName="agente" userId="4"
decide: varCondition value="{{agente}}" {
  case livre conditionOperator="not null" {
    sai_espera: removeFromWaitingList
    trava: lock userId="4" lockTime=300
    avisa_cliente: message text="Pronto! {{agente.agent_full_name}} vai assumir seu atendimento. Aguarde um instante."
    entrega: transfer destinationType=1 destinationId="4" -> end
  }
  else {
    mantem: message text="Todos os agentes estao ocupados. Voce ficou na fila de espera e sera chamado assim que alguem liberar."
    fim: terminate reason="Cliente na fila de espera" obs="Nenhum agente disponivel agora: atendimento mantido na fila de espera."
  }
}
```

> **Resultado:** Se o agente estiver livre, o cliente ve o nome de quem vai atender e o atendimento chega travado na mao dele; se nao, o cliente permanece na fila de espera.

### Blindar o atendimento durante a coleta de dados

Impedir que um agente encerre ou transfira o atendimento no meio de uma coleta de dado sensivel, avisando o agente na tela, e liberar tudo depois.

1. **`message`** — avisa o cliente que o atendimento sera protegido durante a coleta.
2. **`blockChatManualEnd`** — impede o encerramento manual do atendimento por um agente humano (supervisor e administrador continuam podendo, e a automacao tambem).
3. **`blockChatManualTransfer`** — impede a transferencia manual do atendimento pelo agente (o fluxo, um assistente de IA ou um supervisor ainda podem transferir).
4. **`showSnackNotification`** — mostra um aviso em snack na tela do agente responsavel, com botao Entendi e estilo de alerta, explicando os bloqueios.
5. **`question`** — pede o CPF com validate=1 (validacao de CPF/CNPJ) e repete a pergunta enquanto a resposta for invalida.
6. **`unblockChatManualEnd`** — devolve ao agente o direito de encerrar o atendimento manualmente.
7. **`unblockChatManualTransfer`** — devolve ao agente o direito de transferir o atendimento manualmente.
8. **`terminate`** — encerra o fluxo depois de tudo liberado.

```
aviso: message text="Vou proteger este atendimento enquanto coletamos seus dados. Pode ficar tranquilo."
trava_fim: blockChatManualEnd
trava_transf: blockChatManualTransfer
avisa_agente: showSnackNotification message="Coleta de dados em andamento: encerramento e transferencia manual bloqueados." buttonText="Entendi" style="warning" duration=8000
pede_documento: question varName="documento_cliente" text="Informe seu CPF, somente numeros, para consultarmos seu cadastro." validate=1 validateError="CPF invalido. Digite apenas os numeros do CPF."
libera_fim: unblockChatManualEnd
libera_transf: unblockChatManualTransfer
fim: terminate reason="Coleta concluida" obs="Bloqueios de encerramento e transferencia removidos apos a coleta."
```

> **Resultado:** Durante a coleta o agente nao consegue encerrar nem transferir o atendimento e ve o aviso na tela; ao final tudo volta ao normal e o fluxo encerra.

### Abrir atendimento em fila oficial com template

Iniciar um atendimento em fila WA Cloud API enviando um template aprovado e seguir a conversa no atendimento aberto.

1. **`message`** — avisa o cliente que o atendimento sera aberto no canal oficial com a mensagem de autorizacao.
2. **`openChatCloud`** — abre o atendimento com countryCode=BR, o telefone {{chat_client_number}} e templateId=7, preenchendo o template com templateData=["{{chat_client_name}}"]. Sem queueId nem resultVariableName, o atendimento aberto fica associado ao fluxo. O template precisa pertencer a fila (senao TEMPLATE_QUEUE_MISMATCH).
3. **`terminate`** — encerra o fluxo registrando o motivo, deixando o atendimento aberto e aguardando atendimento.

```
aviso: message text="Vou abrir seu atendimento pelo WhatsApp oficial com a mensagem de autorizacao."
abre_cloud: openChatCloud countryCode="BR" phoneNumber="{{chat_client_number}}" templateId=7 templateData=["{{chat_client_name}}"]
confirma: message text="Atendimento {{chat_id}} iniciado na fila oficial. Ja vamos continuar por aqui."
fim: terminate reason="Atendimento Cloud aberto" obs="Template enviado e atendimento aberto na fila oficial."
```

> **Resultado:** O cliente recebe o template no WhatsApp oficial e a conversa continua no atendimento {{chat_id}}, na fila oficial.

### Alerta de fila acima do limite para a supervisao

Ler quantos atendimentos estao aguardando agente numa fila e avisar a supervisao somente quando a fila passa do limite.

1. **`queueChats`** — le os atendimentos da fila 3 no estado 1 (aguardando atendente), guarda a lista em aguardando (ate 100 itens) e cria os contadores derivados, entre eles aguardando_count.
2. **`varCondition`** — sem value (todos os ramos sao de expressao), usa o ramo expression aguardando_count * 1 > 5: a conversao com * 1 e necessaria porque os contadores chegam como texto.
3. **`sendAlert`** — no ramo acima do limite, manda um alerta para os usuarios da lista usersIds (o campo nao aceita variaveis) com o total de aguardando.
4. **`sendNotification`** — tambem envia uma notificacao para o supervisor: tipo 2 (alerta) quando a fila esta cheia, tipo 0 (informacao) quando esta sob controle.
5. **`terminate`** — encerra o fluxo em cada ramo, registrando o motivo.

```
le_fila: queueChats status=1 resultVariableName="aguardando" queueId="3" limit=100
checa: varCondition {
  case acima conditionOperator="expression" conditionValue="aguardando_count * 1 > 5" {
    alerta: sendAlert usersIds=["supervisor_plantao"] text="Fila de suporte acima do limite: {{aguardando_count}} atendimento(s) aguardando agente."
    notifica: sendNotification selectionMode=0 userId="supervisor_plantao" text="Verifique a fila de suporte: {{aguardando_count}} aguardando atendente." type=2
    fim_alerta: terminate reason="Fila acima do limite" obs="Alerta enviado a supervisao."
  }
  else {
    tranquilo: sendNotification selectionMode=0 userId="supervisor_plantao" text="Fila de suporte sob controle: {{aguardando_count}} aguardando atendente." type=0
    fim_ok: terminate reason="Fila sob controle" obs="Nenhum alerta necessario."
  }
}
```

> **Resultado:** A supervisao recebe um alerta e uma notificacao apenas quando a fila passa de 5 aguardando; abaixo disso chega so um aviso informativo.

---

# Contatos e dados persistentes

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-contatos-dados.html*

**Resumo.** Cadastro do cliente e memória que sobrevive ao atendimento. (6 elementos)

Cadastro do cliente e memória que sobrevive ao atendimento.

| Elemento | O que faz |
|---|---|
| searchContact | Busca um contato na base de dados do sistema. O contato pode ser buscado por CPF/CNPJ, telefone ou email. |
| addContact | Adiciona um novo contato na base de dados do sistema. |
| editContact | Edita um contato existente na base de dados do sistema. |
| addPersistent | Adiciona um valor persistente ao banco de dados. Valores persistentes são armazenados no banco de dados e podem ser acessados em qualquer, i |
| searchPersistent | Busca um valor persistente no banco de dados e disponibiliza seu valor em uma variável. |
| removePersistent | Remove um valor persistente do banco de dados. |

### searchContact

Busca um contato na base de dados do sistema. O contato pode ser buscado por CPF/CNPJ, telefone ou email.

> Se encontrado, o resultado será disponibilizado em uma variável e se desejado pode ser associado ao atendimento atual.

**No editor, escolha:** *Buscar contato* **Disponível em:** Todos **Tipo interno:** `14` **Config padrão:** `{"resultVariableName":"","searchField":"number","searchValue":"","associateToCurrent":false,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: searchContact searchField="number" searchValue="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `resultVariableName` | `string` |  | Nome da variável que receberá o resultado da busca. Adicionar somente o nome da variável, sem o prefixo. Exemplo: "contact_result" |
| `searchField` | `"number" \| "email" \| "document" \| "free1" \| "free2" \| "instagram" \| "facebook" \| "id"` | sim | Nome do campo que será utilizado para buscar o contato. |
| `searchValue` | `string` | sim | Valor que será utilizado para buscar o contato. Esse valor será comparado com o valor do campo especificado em searchField. Pode-se utilizar variáveis no conteúdo, exemplo: "{{search_value}}" |
| `associateToCurrent` | `boolean` |  | Se true, o contato encontrado será associado ao atendimento atual. |

### addContact

Adiciona um novo contato na base de dados do sistema.

**No editor, escolha:** *Adicionar contato* **Disponível em:** Todos **Tipo interno:** `15` **Config padrão:** `{"contact":{"name":{"enabled":0,"content":""},"number":{"enabled":0,"content":""},"instagram":{"enabled":0,"content":""},"facebook":{"enabled":0,"content":""},"email":{"enabled":0,"content":""},"document":{"enabled":0,"content":""},"birthdate":{"enabled":0,"content":""},"tags":{"enabled":0,"content":[]},"free1":{"enabled":0,"content":""},"free2":{"enabled":0,"content":""},"address":{"enabled":0,"content":""},"city":{"enabled":0,"content":""},"neighborhood":{"enabled":0,"content":""},"postalcode":{"enabled":0,"content":""},"state":{"enabled":0,"content":""},"country":{"enabled":0,"content":""},"housenumber":{"enabled":0,"content":""},"addresscomp":{"enabled":0,"content":""},"preferredagents":{"enabled":0,"content":[]},"groups":{"enabled":0,"content":[]},"extradata":{},"donotdisturb":{"enabled":0,"content":false},"blockmarketingcampaigns":{"enabled":0,"content":false},"blockutilitiescampaigns":{"enabled":0,"content":false}},"associateToCurrent":false,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: addContact contact={...}`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `contact` | `ContactConfig` | sim | Dados para adição do contato. |
| `associateToCurrent` | `boolean` |  | Se true, o novo contato criado encontrado será associado ao atendimento atual. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado após o contato ser adicionado |
| `name` | `StringObjectAddEditConfig` |  | Nome do contato |
| `number` | `StringObjectAddEditConfig` |  | Telefone do contato |
| `instagram` | `StringObjectAddEditConfig` |  | Instagram do contato |
| `facebook` | `StringObjectAddEditConfig` |  | Facebook do contato |
| `email` | `StringObjectAddEditConfig` |  | Email do contato |
| `document` | `StringObjectAddEditConfig` |  | Documento do contato (Exemplo: CPF/CNPJ) |
| `birthdate` | `StringObjectAddEditConfig` |  | Data de nascimento do contato |
| `gbid` | `StringObjectAddEditConfig` |  | DEPRECATED, não utilizar |
| `tags` | `ArrayObjectAddEditConfig` |  | Lista de etiquetas do contato |
| `free1` | `StringObjectAddEditConfig` |  | Campo livre 1 do contato |
| `free2` | `StringObjectAddEditConfig` |  | Campo livre 2 do contato |
| `address` | `StringObjectAddEditConfig` |  | Endereço do contato |
| `city` | `StringObjectAddEditConfig` |  | Cidade do contato |
| `neighborhood` | `StringObjectAddEditConfig` |  | Bairro do contato |
| `postalcode` | `StringObjectAddEditConfig` |  | CEP do contato |
| `state` | `StringObjectAddEditConfig` |  | Estado do contato |
| `country` | `StringObjectAddEditConfig` |  | País do contato |
| `housenumber` | `StringObjectAddEditConfig` |  | Número do endereço do contato |
| `addresscomp` | `StringObjectAddEditConfig` |  | Complemento do endereço do contato |
| `preferredagents` | `ArrayObjectAddEditConfig` |  | Lista de IDs dos atendentes preferidos do contato |
| `groups` | `ArrayObjectAddEditConfig` |  | Lista de IDs dos grupos aos quais o contato pertence |
| `extradata` | `{ [key: string]: StringObjectAddEditConfig }` |  | Objeto contendo campos extras personalizados do contato. Pode-se utilizar variáveis no conteúdo, exemplo: {"custom_field_1": {enabled: true, content: "{{custom_field_1_content}}"}}. |
| `donotdisturb` | `BooleanObjectAddEditConfig` |  | Se true, não será permitido iniciar um atendimento ativo com esse contato. A comunicação com ele deverá sempre ser passiva, ou seja, o contato precisa iniciar o atendimento. |
| `blockmarketingcampaigns` | `BooleanObjectAddEditConfig` |  | Se true, o contato não receberá campanhas de marketing do sistema |
| `enabled` | `number` |  | Só é utilizado em operações de edição. Se 1, o campo será editado. Se 0, o campo será mantido igual, sem edição e o valor de content será ignorado. |
| `enabled` | `number` |  | Só é utilizado em operações de edição. Se 1, o campo será editado. Se 0, o campo será mantido igual, sem edição e o valor de content será ignorado. |
| `enabled` | `number` |  | Só é utilizado em operações de edição. Se 1, o campo será editado. Se 0, o campo será mantido igual, sem edição e o valor de content será ignorado. |

### editContact

Edita um contato existente na base de dados do sistema.

**No editor, escolha:** *Editar contato* **Disponível em:** Todos **Tipo interno:** `28` **Config padrão:** `{"id":"","contact":{"name":{"enabled":0,"content":""},"number":{"enabled":0,"content":""},"instagram":{"enabled":0,"content":""},"facebook":{"enabled":0,"content":""},"email":{"enabled":0,"content":""},"document":{"enabled":0,"content":""},"birthdate":{"enabled":0,"content":""},"tags":{"enabled":0,"content":[]},"free1":{"enabled":0,"content":""},"free2":{"enabled":0,"content":""},"address":{"enabled":0,"content":""},"city":{"enabled":0,"content":""},"neighborhood":{"enabled":0,"content":""},"postalcode":{"enabled":0,"content":""},"state":{"enabled":0,"content":""},"country":{"enabled":0,"content":""},"housenumber":{"enabled":0,"content":""},"addresscomp":{"enabled":0,"content":""},"preferredagents":{"enabled":0,"content":[]},"groups":{"enabled":0,"content":[]},"extradata":{},"donotdisturb":{"enabled":0,"content":false},"blockmarketingcampaigns":{"enabled":0,"content":false},"blockutilitiescampaigns":{"enabled":0,"content":false}},"nextElementId":""}`

**Como se escreve:** `meu_rotulo: editContact id="..." contact={...}`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `id` | `string` | sim | ID do contato que será editado na base de dados do sistema. Pode-se utilizar variáveis no conteúdo, exemplo: "{{contact_id}}" |
| `contact` | `ContactConfig` | sim | Dados para edição do contato. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado após o contato ser editado |
| `name` | `StringObjectAddEditConfig` |  | Nome do contato |
| `number` | `StringObjectAddEditConfig` |  | Telefone do contato |
| `instagram` | `StringObjectAddEditConfig` |  | Instagram do contato |
| `facebook` | `StringObjectAddEditConfig` |  | Facebook do contato |
| `email` | `StringObjectAddEditConfig` |  | Email do contato |
| `document` | `StringObjectAddEditConfig` |  | Documento do contato (Exemplo: CPF/CNPJ) |
| `birthdate` | `StringObjectAddEditConfig` |  | Data de nascimento do contato |
| `gbid` | `StringObjectAddEditConfig` |  | DEPRECATED, não utilizar |
| `tags` | `ArrayObjectAddEditConfig` |  | Lista de etiquetas do contato |
| `free1` | `StringObjectAddEditConfig` |  | Campo livre 1 do contato |
| `free2` | `StringObjectAddEditConfig` |  | Campo livre 2 do contato |
| `address` | `StringObjectAddEditConfig` |  | Endereço do contato |
| `city` | `StringObjectAddEditConfig` |  | Cidade do contato |
| `neighborhood` | `StringObjectAddEditConfig` |  | Bairro do contato |
| `postalcode` | `StringObjectAddEditConfig` |  | CEP do contato |
| `state` | `StringObjectAddEditConfig` |  | Estado do contato |
| `country` | `StringObjectAddEditConfig` |  | País do contato |
| `housenumber` | `StringObjectAddEditConfig` |  | Número do endereço do contato |
| `addresscomp` | `StringObjectAddEditConfig` |  | Complemento do endereço do contato |
| `preferredagents` | `ArrayObjectAddEditConfig` |  | Lista de IDs dos atendentes preferidos do contato |
| `groups` | `ArrayObjectAddEditConfig` |  | Lista de IDs dos grupos aos quais o contato pertence |
| `extradata` | `{ [key: string]: StringObjectAddEditConfig }` |  | Objeto contendo campos extras personalizados do contato. Pode-se utilizar variáveis no conteúdo, exemplo: {"custom_field_1": {enabled: true, content: "{{custom_field_1_content}}"}}. |
| `donotdisturb` | `BooleanObjectAddEditConfig` |  | Se true, não será permitido iniciar um atendimento ativo com esse contato. A comunicação com ele deverá sempre ser passiva, ou seja, o contato precisa iniciar o atendimento. |
| `blockmarketingcampaigns` | `BooleanObjectAddEditConfig` |  | Se true, o contato não receberá campanhas de marketing do sistema |
| `enabled` | `number` |  | Só é utilizado em operações de edição. Se 1, o campo será editado. Se 0, o campo será mantido igual, sem edição e o valor de content será ignorado. |
| `enabled` | `number` |  | Só é utilizado em operações de edição. Se 1, o campo será editado. Se 0, o campo será mantido igual, sem edição e o valor de content será ignorado. |
| `enabled` | `number` |  | Só é utilizado em operações de edição. Se 1, o campo será editado. Se 0, o campo será mantido igual, sem edição e o valor de content será ignorado. |

### addPersistent

Adiciona um valor persistente ao banco de dados. Valores persistentes são armazenados no banco de dados e podem ser acessados em qualquer, inclusive por outros atendimentos em outras filas.

> Útil para manter registros de informações importantes que devem ser acessadas em diferentes momentos e de forma global, como por exemplo, um contador de atendimentos ou chaves de autenticação dinâmicas em serviços externos.

**No editor, escolha:** *Adicionar dado persistente* **Disponível em:** Todos **Tipo interno:** `51` **Config padrão:** `{"key":"","value":"","ttl":0,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: addPersistent key="..." value="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `key` | `string` | sim | Chave que será utilizada para acessar o valor persistente. Pode-se utilizar variáveis no conteúdo, exemplo: "{{persistent_key}}" |
| `value` | `string` | sim | Valor persistente que será armazenado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{persistent_value}}" |
| `ttl` | `number` |  | Tempo em segundos que o valor persistente ficará armazenado. Se 0, o valor persistente será armazenado indefinidamente. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### searchPersistent

Busca um valor persistente no banco de dados e disponibiliza seu valor em uma variável.

**No editor, escolha:** *Buscar dado persistente* **Disponível em:** Todos **Tipo interno:** `52` **Config padrão:** `{"key":"","resultVariableName":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: searchPersistent key="..." resultVariableName="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `key` | `string` | sim | Chave que será utilizada para acessar o valor persistente. Pode-se utilizar variáveis no conteúdo, exemplo: "{{persistent_key}}" |
| `resultVariableName` | `string` | sim | Nome da variável que receberá o valor persistente encontrado. Adicionar somente o nome da variável, sem chaves. Exemplo: "persistent_result" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### removePersistent

Remove um valor persistente do banco de dados.

**No editor, escolha:** *Remover dado persistente* **Disponível em:** Todos **Tipo interno:** `53` **Config padrão:** `{"key":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: removePersistent key="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `key` | `string` | sim | Chave que será utilizada para identificar o valor persistente que deve ser removido. Pode-se utilizar variáveis no conteúdo, exemplo: "{{persistent_key}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

## Exemplos de uso

Fluxos completos que usam os elementos deste grupo. Cada exemplo foi compilado pelo próprio sistema antes de entrar aqui.

### Identificar o cliente pelo CPF: atualizar ou cadastrar

Perguntar o CPF, procurar o contato na base e atualizar quem ja existe ou cadastrar quem ainda nao esta na base.

1. **`question`** — pede o CPF com validate=1 (validacao de CPF/CNPJ) e so segue quando a resposta for valida, guardando em cpf_cliente.
2. **`searchContact`** — busca o contato pelo campo document usando {{cpf_cliente}}, grava o resultado em contato e associa o contato ao atendimento atual (associateToCurrent=true).
3. **`varCondition`** — com value="{{contato}}" e o operador not null, separa quem foi encontrado (ramo achou) de quem nao existe na base (else).
4. **`editContact`** — no ramo dos encontrados, edita o contato pelo id e grava o ultimo protocolo no campo livre free1.
5. **`addContact`** — no ramo dos novos, cria o contato com nome, numero e documento e ja o associa ao atendimento atual.
6. **`message`** — confirma para o cliente se o cadastro ja existia ou se acabou de ser criado.
7. **`terminate`** — encerra o fluxo em cada ramo.

```
pede_cpf: question varName="cpf_cliente" text="Para localizar seu cadastro, informe o CPF com somente numeros." validate=1 validateError="CPF invalido. Digite apenas os numeros do CPF."
busca: searchContact searchField="document" searchValue="{{cpf_cliente}}" resultVariableName="contato" associateToCurrent=true
decide: varCondition value="{{contato}}" {
  case achou conditionOperator="not null" {
    atualiza: editContact id="{{contato}}" contact.free1.enabled=1 contact.free1.content="ultimo atendimento: {{chat_protocol}}"
    ola: message text="Bem-vindo de volta, {{contact_name}}! Ja localizei seu cadastro pelo CPF."
    fim: terminate reason="Cliente identificado pelo CPF" obs="Contato encontrado e atualizado."
  }
  else {
    cadastra: addContact associateToCurrent=true contact.name.enabled=1 contact.name.content="{{chat_client_name}}" contact.number.enabled=1 contact.number.content="{{chat_client_number}}" contact.document.enabled=1 contact.document.content="{{cpf_cliente}}"
    boas_vindas: message text="Cadastro criado com sucesso, {{chat_client_name}}. Agora ja consigo te reconhecer."
    fim_novo: terminate reason="Novo contato cadastrado" obs="Contato criado e associado ao atendimento."
  }
}
```

> **Resultado:** O cliente e reconhecido pelo CPF (ou passa a existir na base) e o atendimento segue com o contato associado.

### Reconhecer quem esta falando pelo telefone

Descobrir se o numero que esta na conversa ja e um contato conhecido e, se nao for, registrar na hora.

1. **`searchContact`** — busca o contato pelo campo number com o telefone {{chat_client_number}}, grava em cliente e associa o contato ao atendimento.
2. **`varCondition`** — decide pelo resultado da busca: ramo conhecido quando {{cliente}} nao e nulo, else quando o numero nao esta na base.
3. **`addContact`** — no else, cria o contato com o numero da conversa e com a origem gravada no campo livre free2; tambem associa ao atendimento atual.
4. **`message`** — cumprimenta o cliente pelo nome no ramo conhecido e confirma a criacao no ramo novo, mostrando o numero com o filtro de formatacao.
5. **`terminate`** — encerra o fluxo nos dois ramos.

```
reconhece: searchContact searchField="number" searchValue="{{chat_client_number}}" resultVariableName="cliente" associateToCurrent=true
decide: varCondition value="{{cliente}}" {
  case conhecido conditionOperator="not null" {
    ola: message text="Ola {{contact_name}}! Reconheci seu numero e ja associei seu cadastro a este atendimento."
    fim: terminate reason="Contato reconhecido" obs="Contato associado ao atendimento pelo numero."
  }
  else {
    registra: addContact associateToCurrent=true contact.number.enabled=1 contact.number.content="{{chat_client_number}}" contact.free2.enabled=1 contact.free2.content="origem: atendimento {{chat_protocol}}"
    pronto: message text="Registrei seu numero {{contact_number | phone:\"BR\"}}. Seu cadastro sera usado nos proximos atendimentos."
    fim_novo: terminate reason="Contato criado na conversa" obs="Numero novo cadastrado e associado."
  }
}
```

> **Resultado:** O atendimento fica associado a um contato conhecido ou a um contato recem-criado, e o cliente ve esse resultado na conversa.

### Enriquecer o cadastro com endereco e etiquetas

Aproveitar a conversa para completar o endereco de entrega do contato e marcar etiquetas de classificacao.

1. **`searchContact`** — localiza o contato pelo telefone e associa ao atendimento, guardando o contato em cliente (a variavel e usada como id na edicao).
2. **`question`** — coleta CEP, endereco e cidade em tres perguntas, validando o CEP com validate=4 (validacao de numero).
3. **`editContact`** — edita o contato gravando postalcode, address e city pelo caminho pontilhado dos campos do objeto contact e envia a lista inteira de tags (endereco_atualizado e cliente_ativo).
4. **`message`** — devolve ao cliente o endereco como ficou gravado.
5. **`terminate`** — encerra o fluxo com o cadastro enriquecido.

```
localiza: searchContact searchField="number" searchValue="{{chat_client_number}}" resultVariableName="cliente" associateToCurrent=true
pede_cep: question varName="cep_entrega" text="Vou atualizar seu endereco de entrega. Informe o CEP, somente numeros." validate=4 validateError="CEP invalido. Digite somente numeros."
pede_endereco: question varName="endereco_entrega" text="Qual a rua, o numero e o complemento?"
pede_cidade: question varName="cidade_entrega" text="Qual a cidade e o estado? Exemplo: Sao Paulo/SP."
grava: editContact id="{{cliente}}" contact.postalcode.enabled=1 contact.postalcode.content="{{cep_entrega}}" contact.address.enabled=1 contact.address.content="{{endereco_entrega}}" contact.city.enabled=1 contact.city.content="{{cidade_entrega}}" contact.tags.enabled=1 contact.tags.content=["endereco_atualizado","cliente_ativo"]
confirma: message text="Endereco atualizado: {{endereco_entrega}}, CEP {{cep_entrega}}, {{cidade_entrega}}."
fim: terminate reason="Endereco atualizado" obs="Cadastro enriquecido com endereco e etiquetas."
```

> **Resultado:** O contato passa a ter endereco completo e as etiquetas de classificacao gravadas, e o cliente ouve a confirmacao do que foi salvo.

### Preferencia que sobrevive de um atendimento para o outro

Lembrar o periodo de atendimento preferido do cliente gravando um valor persistente que qualquer atendimento, em qualquer fila, pode ler.

1. **`searchPersistent`** — procura a chave persistente preferencia_horario:{{chat_client_number}} e disponibiliza o valor na variavel preferencia.
2. **`varCondition`** — se a preferencia ja existe (not null), lembra o cliente do que ele escolheu antes; no else, coleta a preferencia e grava.
3. **`question`** — pergunta o periodo preferido e guarda a resposta na variavel preferencia.
4. **`addPersistent`** — grava a chave preferencia_horario:{{chat_client_number}} com o valor informado; sem ttl (padrao 0), o valor fica guardado indefinidamente e vale para outros atendimentos e outras filas.
5. **`transfer`** — no ramo de quem ja tinha preferencia, devolve o atendimento para a fila (destinationType=0), encerrando o fluxo.
6. **`terminate`** — encerra o fluxo depois de gravar e confirmar a preferencia.

```
busca_preferencia: searchPersistent key="preferencia_horario:{{chat_client_number}}" resultVariableName="preferencia"
decide: varCondition value="{{preferencia}}" {
  case tem conditionOperator="not null" {
    lembra: message text="Que bom te ver de novo! Da ultima vez voce escolheu o periodo da {{preferencia}} para ser atendido."
    encaminha: transfer destinationType=0 -> end
  }
  else {
    pergunta: question varName="preferencia" text="Qual periodo voce prefere para ser atendido: manha, tarde ou noite?"
    guarda: addPersistent key="preferencia_horario:{{chat_client_number}}" value="{{preferencia}}"
    confirma: message text="Anotei sua preferencia: {{preferencia}}. Nos proximos contatos ja vou considerar isso."
    fim: terminate reason="Preferencia registrada" obs="Valor persistente gravado sem prazo de expiracao (ttl 0)."
  }
}
```

> **Resultado:** Na primeira vez a preferencia e perguntada e gravada; nas vezes seguintes o fluxo se lembra e ja encaminha o cliente sem perguntar de novo.

### Descadastro de campanhas com limpeza da memoria

Atender o pedido de sair das campanhas: remover a marca de opt-in, registrar o opt-out e confirmar para o cliente.

1. **`searchPersistent`** — le a chave persistente opt_in_campanhas:{{chat_client_number}} e deixa o valor em opt_in.
2. **`varCondition`** — ramo inscrito quando {{opt_in}} nao e nulo; else quando o cliente nao estava inscrito.
3. **`removePersistent`** — apaga a chave de opt-in, tirando o cliente das campanhas.
4. **`addPersistent`** — grava a chave opt_out_campanhas:{{chat_client_number}} com valor sim e ttl=0, para que outros fluxos respeitem a decisao.
5. **`message`** — confirma o descadastro, ou avisa que nao havia inscricao ativa no ramo else.
6. **`terminate`** — encerra o fluxo em cada ramo.

```
busca_optin: searchPersistent key="opt_in_campanhas:{{chat_client_number}}" resultVariableName="opt_in"
decide: varCondition value="{{opt_in}}" {
  case inscrito conditionOperator="not null" {
    remove_marca: removePersistent key="opt_in_campanhas:{{chat_client_number}}"
    registra_saida: addPersistent key="opt_out_campanhas:{{chat_client_number}}" value="sim" ttl=0
    confirma: message text="Pronto: removi seu cadastro das campanhas de marketing. Se mudar de ideia, e so avisar."
    fim_saida: terminate reason="Descadastro de campanhas" obs="Chave persistente de opt-in removida e opt-out registrado."
  }
  else {
    nada: message text="Voce nao estava inscrito nas campanhas de marketing. Nao ha o que remover."
    fim_nada: terminate reason="Sem inscricao ativa" obs="Nada foi alterado no cadastro."
  }
}
```

> **Resultado:** O cliente inscrito sai das campanhas, a decisao fica registrada em uma chave persistente de opt-out e ele recebe a confirmacao.

---

# CRM, oportunidade e carrinho

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-crm-carrinho.html*

**Resumo.** Funil de vendas, produtos da oportunidade e carrinho sincronizado. (22 elementos)

Funil de vendas, produtos da oportunidade e carrinho sincronizado.

| Elemento | O que faz |
|---|---|
| addOpportunity | Adiciona uma nova oportunidade no sistema. |
| editOpportunity | Edita uma oportunidade existente no sistema. |
| searchOpportunity | Busca uma oportunidade na base de dados do sistema e disponibiliza seus dados em uma variável. |
| cloneOpportunity | Clona uma oportunidade existente, criando uma nova oportunidade com os mesmos dados da oportunidade original. |
| moveOpportunity | Move uma oportunidade existente para um novo estágio do funil de vendas. Em fila de WebChat V2 com CARRINHO SINCRONIZADO, NÃO use este eleme |
| winOpportunity | Encerra uma oportunidade existente marcando-a como ganha. Se o estágio onde a oportunidade está associada não for um estágio que permite o g |
| loseOpportunity | Encerra uma oportunidade existente marcando-a como perdida. Em fila de WebChat V2 com CARRINHO SINCRONIZADO, não aponte este elemento para a |
| reopenOpportunity | Reabre uma oportunidade que foi fechada anteriormente. |
| transferOpportunity | Transfere uma oportunidade para um novo responsável. |
| freezeOpportunity | Congela uma oportunidade, ocultando ela da visualização do agente. |
| unfreezeOpportunity | Descongela uma oportunidade congelada. |
| clearOpportunityTasks | Limpa todas as tarefas associadas a uma oportunidade. As tarefas são excluídas. |
| insertFileOpportunity | Associa um arquivo a uma oportunidade do sistema. |
| cancelOpportunityMove | Cancela o movimento de etapa de uma oportunidade que estava em andamento. Esse elemento só tem efeito quando executado em uma automação disp |
| cancelOpportunityWin | Cancela o processo de ganho de uma oportunidade que estava em andamento. Esse elemento só tem efeito quando executado em uma automação dispa |
| lockOpportunityCart | Bloqueia o carrinho de uma oportunidade do CRM: a lista de produtos e o valor do frete passam a ser somente leitura para TODOS os usuários d |
| unlockOpportunityCart | Desfaz o bloqueio aplicado por lockOpportunityCart: a lista de produtos e o valor do frete voltam a ser editáveis pelos usuários no formulár |
| replaceOpportunityCart | Substitui o carrinho INTEIRO de uma oportunidade pelo conteúdo de um objeto JSON. Serve para reescrever a lista de itens de uma vez a partir |
| sendCartButton | Envia ao cliente uma MENSAGEM com um botão que ABRE O CARRINHO dele para conferência. |
| addOrEditProductToOpportunity | Adiciona ou modifica um produto a uma oportunidade no CRM do sistema. Permite definir quantidade, desconto e estratégia de conflito quando o |
| removeProductFromOpportunity | Remove um produto de uma oportunidade no CRM do sistema. O produto é completamente removido da lista de produtos da oportunidade. |
| clearProductListOfOpportunity | Limpa completamente a lista de produtos associados a uma oportunidade no CRM do sistema. Todos os produtos serão removidos da oportunidade. |

### addOpportunity

Adiciona uma nova oportunidade no sistema.

**No editor, escolha:** *Adicionar oportunidade* **Disponível em:** Todos **Tipo interno:** `35` **Config padrão:** `{"pipelineId":0,"stageId":0,"resultVariableName":"","opportunity":{"title":{"enabled":0,"content":""},"mainphone":{"enabled":0,"content":""},"mainmail":{"enabled":0,"content":""},"origin":{"enabled":0,"content":""},"value":{"enabled":0,"content":""},"recurrentvalue":{"enabled":0,"content":""},"probability":{"enabled":0,"content":""},"tags":{"enabled":0,"content":[]},"description":{"enabled":0,"content":""},"associateToCurrentChat":{"enabled":0,"content":false},"associateToCurrentContact":{"enabled":0,"content":false},"products":{"enabled":0,"content":[]},"customFormsData":{},"freight":{"enabled":0,"content":""}},"nextElementId":""}`

**Como se escreve:** `meu_rotulo: addOpportunity pipelineId=0 stageId=0 opportunity={...}`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `pipelineId` | `number` | sim | ID do funil de vendas ao qual a oportunidade será associada. Não se pode utilizar variáveis. |
| `stageId` | `number` | sim | ID do estágio do funil de vendas ao qual a oportunidade será associada. Não se pode utilizar variáveis. |
| `resultVariableName` | `string` |  | Nome da variável que receberá o objeto com as variáveis da nova oportunidade criada. Adicionar somente o nome da variável, sem chaves. Exemplo: "opportunity_result" |
| `opportunity` | `OpportunityConfig` | sim | Dados para adição da oportunidade |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |
| `title` | `StringObjectAddEditConfig` | sim | Título da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_title}}" |
| `mainphone` | `StringObjectAddEditConfig` |  | Telefone principal da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_phone}}" |
| `mainmail` | `StringObjectAddEditConfig` |  | Email principal da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_email}}" |
| `origin` | `StringObjectAddEditConfig` |  | ID da origem da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_origin}}" |
| `value` | `StringObjectAddEditConfig` |  | Valor da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_value}}" |
| `recurrentvalue` | `StringObjectAddEditConfig` |  | Valor recorrente da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_recurrent_value}}" |
| `probability` | `StringObjectAddEditConfig` |  | Probabilidade de fechamento da oportunidade, entre 0 e 100. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_probability}}" |
| `tags` | `ArrayObjectAddEditConfig` |  | Lista de IDs das etiquetas associadas da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: ["{{tag_id}}"] |
| `description` | `StringObjectAddEditConfig` |  | Descrição da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_description}}" |
| `associateToCurrentChat` | `BooleanObjectAddEditConfig` |  | Se true, a oportunidade será associada ao atendimento atual. |
| `associateToCurrentContact` | `BooleanObjectAddEditConfig` |  | Se true, a oportunidade será associada ao contato atual do atendimento, se houver. |
| `content` | `ProductCartConfig[] }` |  | Lista de produtos associados à oportunidade. |
| `customFormsData` | `{ [key: string]: StringObjectAddEditConfig }` |  | Objeto contando o conteúdo dos campos dos formulários personalizados associados ao funil da oportunidade. Contém o ID do campo personalizado como chave e o valor do campo como valor. Pode-se utilizar variáveis no conteúdo, exemplo: {"custom_field_1": {enabled: true, content: "{{custom_field_1_content}}"}}. |
| `id` | `number` | sim | ID do produto. Não se pode utilizar variáveis. |
| `qty` | `number` | sim | Quantidade do produto. Não se pode utilizar variáveis. |
| `discount` | `number` |  | Desconto aplicado ao valor produto. Não se pode utilizar variáveis. |

### editOpportunity

Edita uma oportunidade existente no sistema.

**No editor, escolha:** *Editar oportunidade* **Disponível em:** Todos **Tipo interno:** `38` **Config padrão:** `{"pipelineId":0,"opportunityId":"","opportunity":{"title":{"enabled":0,"content":""},"mainphone":{"enabled":0,"content":""},"mainmail":{"enabled":0,"content":""},"origin":{"enabled":0,"content":""},"value":{"enabled":0,"content":""},"recurrentvalue":{"enabled":0,"content":""},"probability":{"enabled":0,"content":""},"tags":{"enabled":0,"content":[]},"description":{"enabled":0,"content":""},"associateToCurrentChat":{"enabled":0,"content":false},"associateToCurrentContact":{"enabled":0,"content":false},"products":{"enabled":0,"content":[]},"customFormsData":{},"freight":{"enabled":0,"content":""}},"nextElementId":""}`

**Como se escreve:** `meu_rotulo: editOpportunity pipelineId=0 opportunityId="..." opportunity={...}`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `pipelineId` | `number` | sim | ID do funil do CRM onde a oportunidade está associada. Não se pode utilizar variáveis. |
| `opportunityId` | `string` | sim | ID da oportunidade que será editada. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" |
| `opportunity` | `OpportunityConfig` | sim | Dados para edição da oportunidade |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |
| `title` | `StringObjectAddEditConfig` | sim | Título da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_title}}" |
| `mainphone` | `StringObjectAddEditConfig` |  | Telefone principal da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_phone}}" |
| `mainmail` | `StringObjectAddEditConfig` |  | Email principal da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_email}}" |
| `origin` | `StringObjectAddEditConfig` |  | ID da origem da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_origin}}" |
| `value` | `StringObjectAddEditConfig` |  | Valor da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_value}}" |
| `recurrentvalue` | `StringObjectAddEditConfig` |  | Valor recorrente da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_recurrent_value}}" |
| `probability` | `StringObjectAddEditConfig` |  | Probabilidade de fechamento da oportunidade, entre 0 e 100. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_probability}}" |
| `tags` | `ArrayObjectAddEditConfig` |  | Lista de IDs das etiquetas associadas da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: ["{{tag_id}}"] |
| `description` | `StringObjectAddEditConfig` |  | Descrição da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_description}}" |
| `associateToCurrentChat` | `BooleanObjectAddEditConfig` |  | Se true, a oportunidade será associada ao atendimento atual. |
| `associateToCurrentContact` | `BooleanObjectAddEditConfig` |  | Se true, a oportunidade será associada ao contato atual do atendimento, se houver. |
| `content` | `ProductCartConfig[] }` |  | Lista de produtos associados à oportunidade. |
| `customFormsData` | `{ [key: string]: StringObjectAddEditConfig }` |  | Objeto contando o conteúdo dos campos dos formulários personalizados associados ao funil da oportunidade. Contém o ID do campo personalizado como chave e o valor do campo como valor. Pode-se utilizar variáveis no conteúdo, exemplo: {"custom_field_1": {enabled: true, content: "{{custom_field_1_content}}"}}. |
| `id` | `number` | sim | ID do produto. Não se pode utilizar variáveis. |
| `qty` | `number` | sim | Quantidade do produto. Não se pode utilizar variáveis. |
| `discount` | `number` |  | Desconto aplicado ao valor produto. Não se pode utilizar variáveis. |

### searchOpportunity

Busca uma oportunidade na base de dados do sistema e disponibiliza seus dados em uma variável.

**No editor, escolha:** *Buscar oportunidade* **Disponível em:** Todos **Tipo interno:** `41` **Config padrão:** `{"resultVariableName":"","searchField":"id","searchValue":"","pipelineId":0,"associateToCurrentChat":false,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: searchOpportunity resultVariableName="..." searchField="id" searchValue="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `resultVariableName` | `string` | sim | Nome da variável que receberá o resultado da busca. Adicionar somente o nome da variável, sem chaves. Exemplo: "opportunity_result" |
| `searchField` | `"id" \| "mainphone" \| "mainmail"` | sim | Campo que será utilizado para buscar a oportunidade. |
| `searchValue` | `string` | sim | Valor que será utilizado para buscar a oportunidade. Esse valor será comparado com o valor do campo especificado em searchField. Pode-se utilizar variáveis no conteúdo, exemplo: "{{search_value}}" |
| `pipelineId` | `number` |  | Se desejar, pode-se buscar somente oportunidades de um funil específico. Se 0, buscará em todos os funis, se preenchido, só buscará oportunidades do funil especificado. Não se pode utilizar variáveis. |
| `associateToCurrentChat` | `boolean` |  | Se true, a oportunidade encontrada será associada ao atendimento atual. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### cloneOpportunity

Clona uma oportunidade existente, criando uma nova oportunidade com os mesmos dados da oportunidade original.

**No editor, escolha:** *Clonar oportunidade* **Disponível em:** Todos **Tipo interno:** `39` **Config padrão:** `{"pipelineId":0,"stageId":0,"opportunityId":"","resultVariableName":"","associateToCurrentChat":false,"allowViewParent":false,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: cloneOpportunity pipelineId=0 stageId=0 opportunityId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `pipelineId` | `number` | sim | ID do funil do CRM onde a nova oportunidade será associada. Não se pode utilizar variáveis. |
| `stageId` | `number` | sim | ID do estágio do funil de vendas ao qual a nova oportunidade será associada. Não se pode utilizar variáveis. |
| `opportunityId` | `string` | sim | ID da oportunidade que será clonada. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" |
| `resultVariableName` | `string` |  | Nome da variável que receberá o objeto com as variáveis da nova oportunidade criada. Adicionar somente o nome da variável, sem chaves. Exemplo: "opportunity_result" |
| `associateToCurrentChat` | `boolean` |  | Se true, a nova oportunidade será associada ao atendimento atual. |
| `allowViewParent` | `boolean` |  | Se true, usuários que puderem visualizar a nova oportunidade (o clone) também poderão visualizar a oportunidade de origem, mesmo que não tenham acesso ao funil da oportunidade de origem nem sejam responsáveis/seguidores dela. Útil para que o responsável pela oportunidade clonada consiga acompanhar a oportunidade que a originou. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### moveOpportunity

Move uma oportunidade existente para um novo estágio do funil de vendas. Em fila de WebChat V2 com CARRINHO SINCRONIZADO, NÃO use este elemento para fechar o pedido do carrinho: mover a oportunidade-carrinho para a etapa de pedido por aqui a desconecta do atendimento sem executar o fechamento — o carrinho não é travado, a mensagem de pedido não é enviada, e na alteração seguinte o cliente ganha um carrinho novo e vazio. O fechamento do pedido é feito pelo próprio cliente, pelo agente no painel ou pelo assistente de IA do atendimento, e é ele que executa a movimentação junto com o resto. Pela mesma razão, evite mover essa oportunidade para qualquer outra etapa enquanto o atendimento estiver aberto.

**No editor, escolha:** *Mover oportunidade* **Disponível em:** Todos **Tipo interno:** `40` **Config padrão:** `{"opportunityId":"","stageId":0,"pipelineId":0,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: moveOpportunity opportunityId="..." stageId=0 pipelineId=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade que será movida. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" |
| `stageId` | `number` | sim | ID do estágio do funil de vendas ao qual a oportunidade será movida. Não se pode utilizar variáveis. |
| `pipelineId` | `number` | sim | ID do funil de vendas ao qual a oportunidade está associada. Não se pode utilizar variáveis. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### winOpportunity

Encerra uma oportunidade existente marcando-a como ganha. Se o estágio onde a oportunidade está associada não for um estágio que permite o ganho, esse elemento será ignorado. Em fila de WebChat V2 com CARRINHO SINCRONIZADO, não aponte este elemento para a oportunidade que está servindo de carrinho do atendimento: encerrá-la a desconecta do atendimento, o cliente fica com um carrinho que não sincroniza mais e um carrinho novo e vazio nasce na alteração seguinte. O sistema já encerra essa oportunidade sozinho quando o atendimento termina, conforme a política configurada na fila.

**No editor, escolha:** *Ganhar oportunidade* **Disponível em:** Todos **Tipo interno:** `36` **Config padrão:** `{"opportunityId":"","value":"","recurrentValue":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: winOpportunity opportunityId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade que será encerrada. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" |
| `value` | `string` |  | Valor de fechamento da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_value}}" |
| `recurrentValue` | `string` |  | Valor recorrente de fechamento da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_recurrent_value}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### loseOpportunity

Encerra uma oportunidade existente marcando-a como perdida. Em fila de WebChat V2 com CARRINHO SINCRONIZADO, não aponte este elemento para a oportunidade que está servindo de carrinho do atendimento: encerrá-la a desconecta do atendimento, o cliente fica com um carrinho que não sincroniza mais e um carrinho novo e vazio nasce na alteração seguinte. O sistema já encerra essa oportunidade sozinho quando o atendimento termina, conforme a política configurada na fila.

**No editor, escolha:** *Perder oportunidade* **Disponível em:** Todos **Tipo interno:** `37` **Config padrão:** `{"opportunityId":"","reason":"","obs":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: loseOpportunity opportunityId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade que será encerrada. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" |
| `reason` | `string` |  | Motivo pelo qual a oportunidade foi perdida. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_lose_reason}}" |
| `obs` | `string` |  | Observações sobre a perda da oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_lose_obs}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### reopenOpportunity

Reabre uma oportunidade que foi fechada anteriormente.

**No editor, escolha:** *Reabrir oportunidade* **Disponível em:** Todos **Tipo interno:** `50` **Config padrão:** `{"opportunityId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: reopenOpportunity opportunityId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade que será reaberta. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### transferOpportunity

Transfere uma oportunidade para um novo responsável.

**No editor, escolha:** *Transferir oportunidade* **Disponível em:** Todos **Tipo interno:** `42` **Config padrão:** `{"opportunityId":"","transferType":0,"autoTransferStrategy":0,"agentsFilters":[],"preferOnlineAgents":false,"responsibleId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: transferOpportunity opportunityId="..." transferType=0 autoTransferStrategy=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade que será transferida. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" |
| `transferType` | `0 \| 1` | sim | Tipo de transferência. 0 - Transferir selecionando o usuário automaticamente com base nos filtros, 1 - Transferência para um usuário específico |
| `autoTransferStrategy` | `0 \| 1 \| 2` | sim | Estratégia de transferência automática. Somente se transferType for 0. 0 - Transferir para o usuário com menos oportunidades associadas, 1 - Transferência circular, 2 - Selecionar um usuário de forma aleatória |
| `agentsFilters` | `string[]` |  | Lista de filtros para seleção do novo responsável. Somente agentes que possuem ao menos um dos itens da lista serão selecionados. Somente se transferType for 0. Pode-se utilizar variáveis no conteúdo, exemplo: ["{{filter1}}", "{{filter2}}"] |
| `preferOnlineAgents` | `boolean` |  | Se true, a transferência será preferencialmente para agentes online no momento da transferência. Somente se transferType for 0. |
| `responsibleId` | `string` |  | ID do novo responsável pela oportunidade. Somente se transferType for 1. Pode-se utilizar variáveis no conteúdo, exemplo: "{{user_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### freezeOpportunity

Congela uma oportunidade, ocultando ela da visualização do agente.

> Uma tarefa pode ser congelada por um período de tempo, após o qual ela será descongelada automaticamente.

**No editor, escolha:** *Congelar oportunidade* **Disponível em:** Todos **Tipo interno:** `46` **Config padrão:** `{"opportunityId":"","freezeUntil":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: freezeOpportunity opportunityId="..." freezeUntil="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade que será congelada. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" |
| `freezeUntil` | `string` | sim | String no formato "YYYY-MM-DD" que representa a data até a qual a oportunidade ficará congelada. Pode-se utilizar variáveis no conteúdo, exemplo: "{{freeze_until}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### unfreezeOpportunity

Descongela uma oportunidade congelada.

**No editor, escolha:** *Descongelar oportunidade* **Disponível em:** Todos **Tipo interno:** `47` **Config padrão:** `{"opportunityId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: unfreezeOpportunity opportunityId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade que será descongelada. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### clearOpportunityTasks

Limpa todas as tarefas associadas a uma oportunidade. As tarefas são excluídas.

**No editor, escolha:** *Limpar tarefas da oportunidade* **Disponível em:** Todos **Tipo interno:** `45` **Config padrão:** `{"opportunityId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: clearOpportunityTasks opportunityId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade que terá suas tarefas excluídas. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### insertFileOpportunity

Associa um arquivo a uma oportunidade do sistema.

**No editor, escolha:** *Inserir arquivo na oportunidade* **Disponível em:** Todos **Tipo interno:** `43` **Config padrão:** `{"opportunityId":"","fileId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: insertFileOpportunity opportunityId="..." fileId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade que receberá o arquivo. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" |
| `fileId` | `string` | sim | ID do arquivo que será associado a oportunidade. Pode-se utilizar variáveis no conteúdo, exemplo: "{{file_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### cancelOpportunityMove

Cancela o movimento de etapa de uma oportunidade que estava em andamento. Esse elemento só tem efeito quando executado em uma automação disparada por um gatilho de movimento de oportunidade.

**No editor, escolha:** *Cancelar movimento de oportunidade* **Disponível em:** Todos **Tipo interno:** `104` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: cancelOpportunityMove`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

### cancelOpportunityWin

Cancela o processo de ganho de uma oportunidade que estava em andamento. Esse elemento só tem efeito quando executado em uma automação disparada por um gatilho de ganho de oportunidade.

**No editor, escolha:** *Cancelar ganho de oportunidade* **Disponível em:** Todos **Tipo interno:** `105` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: cancelOpportunityWin`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

### lockOpportunityCart

Bloqueia o carrinho de uma oportunidade do CRM: a lista de produtos e o valor do frete passam a ser somente leitura para TODOS os usuários do sistema, inclusive administradores e supervisores. As URAs e automações continuam podendo alterar o carrinho normalmente pelos elementos addOrEditProductToOpportunity, removeProductFromOpportunity e clearProductListOfOpportunity — o bloqueio vale apenas para a edição manual. Use este elemento quando o fluxo monta o pedido e precisa garantir que ninguém o altere no meio do caminho (aguardando pagamento, pedido já enviado ao cliente, etc). O bloqueio não depende do estado da oportunidade: uma oportunidade aberta, congelada, ganha ou perdida pode ter o carrinho bloqueado. Se a oportunidade não for encontrada ou o carrinho já estiver bloqueado, o elemento não faz nada e o fluxo segue normalmente. Para liberar, use unlockOpportunityCart. O estado atual fica disponível na variável opportunity_cart_locked. BLOQUEAR CONGELA OS PREÇOS: o preço de cada item passa a ser o que valia no momento do bloqueio, e uma alteração posterior no cadastro do produto não muda mais o total daquele pedido — desbloquear descongela e os itens voltam a seguir o preço vigente. Em fila de WebChat V2 com CARRINHO SINCRONIZADO, o bloqueio tem um efeito a mais: além de deixar o carrinho somente leitura para o cliente e para o agente, ele IMPEDE o fechamento do pedido — o cliente clica em finalizar e a conversão é recusada. Nessa fila, bloqueie o carrinho DEPOIS do fechamento (ou deixe que a própria conversão o faça, se a fila estiver configurada para travar automaticamente), nunca antes.

> CARRINHO DE UM ATENDIMENTO (cartTarget: "chat", opcional): em vez do ID da oportunidade, o elemento pode agir no carrinho sincronizado de um atendimento — o do próprio fluxo (chatId vazio) ou outro atendimento aberto (chatId, ex.: um item da lista do queueChats). Se o atendimento ainda não tiver carrinho, o elemento não faz nada e o fluxo segue. Só vale em fila com Carrinho sincronizado ativo, e numa automação sem atendimento (a "ao alterar o carrinho" da fila, a de etapa do funil) o chatId vazio não tem carrinho: ali use opportunityId {{opportunity_id}}. Omitido = pelo opportunityId, como sempre.

**No editor, escolha:** *Bloquear carrinho da oportunidade* **Disponível em:** Todos **Tipo interno:** `138` **Config padrão:** `{"opportunityId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: lockOpportunityCart opportunityId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade cujo carrinho (produtos e frete) será bloqueado para edição pelos usuários. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" Exceção: com cartTarget 'chat' deixe vazio (o campo é ignorado). |

### unlockOpportunityCart

Desfaz o bloqueio aplicado por lockOpportunityCart: a lista de produtos e o valor do frete voltam a ser editáveis pelos usuários no formulário da oportunidade, respeitando as permissões normais do funil. Se a oportunidade não for encontrada ou o carrinho já estiver desbloqueado, o elemento não faz nada e o fluxo segue normalmente. O estado atual fica disponível na variável opportunity_cart_locked. Desbloquear DESCONGELA os preços congelados no bloqueio: os itens voltam a seguir o preço vigente do cadastro, e o total do pedido pode mudar. Em fila com Carrinho sincronizado, desbloquear devolve ao cliente e ao agente a edição do carrinho e volta a permitir o fechamento do pedido.

> CARRINHO DE UM ATENDIMENTO (cartTarget: "chat", opcional): em vez do ID da oportunidade, o elemento pode agir no carrinho sincronizado de um atendimento — o do próprio fluxo (chatId vazio) ou outro atendimento aberto (chatId, ex.: um item da lista do queueChats). Se o atendimento ainda não tiver carrinho, o elemento não faz nada e o fluxo segue. Só vale em fila com Carrinho sincronizado ativo, e numa automação sem atendimento (a "ao alterar o carrinho" da fila, a de etapa do funil) o chatId vazio não tem carrinho: ali use opportunityId {{opportunity_id}}. Omitido = pelo opportunityId, como sempre.

**No editor, escolha:** *Desbloquear carrinho da oportunidade* **Disponível em:** Todos **Tipo interno:** `139` **Config padrão:** `{"opportunityId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: unlockOpportunityCart opportunityId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade cujo carrinho (produtos e frete) voltará a ser editável pelos usuários. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" Exceção: com cartTarget 'chat' deixe vazio (o campo é ignorado). |

### replaceOpportunityCart

Substitui o carrinho INTEIRO de uma oportunidade pelo conteúdo de um objeto JSON. Serve para reescrever a lista de itens de uma vez a partir da resposta de um ERP ou de um cálculo do fluxo — inclusive removendo o que NÃO veio no JSON, o que os elementos de adicionar/remover produto não conseguem fazer sem saber de antemão o que está no carrinho.

> O conteúdo pode vir como texto JSON (o caso comum, uma variável interpolada) ou como objeto já estruturado. Aceita `{"items": [...]}` ou o array puro. Cada item aceita: `id` (id do produto) OU `internalcode` (código interno do catálogo); `qty` (quantidade, padrão 1); `discount` e `recurrentdiscount` (percentuais de 0 a 100 concedidos ao cliente); `systemdiscount` e `systemrecurrentdiscount` (desconto do SISTEMA, que o agente não altera pela tela e que não é limitado pelo teto do cadastro do produto — soma com o desconto do agente, teto de 100%); `disableUsersDiscount` (true zera o desconto do agente naquele item e bloqueia a edição); e `notes` (recado curto exibido só no carrinho do ATENDENTE). No nível do objeto, `freight` define o frete em unidades monetárias. Item sem produto correspondente no catálogo é IGNORADO e registrado no depurador; o restante é aplicado. Campos de sistema AUSENTES preservam o que a linha já tinha (exceto `notes`, em que texto vazio limpa a observação). `freight` ausente não altera o frete. Como o setter de lista completa, ignora o bloqueio do carrinho: carrinho travado é somente leitura para os usuários, nunca para o fluxo. Em fila com CARRINHO SINCRONIZADO, a substituição aparece AO VIVO na tela do cliente. O elemento não recusa produto arquivado, indisponível ou fora do catálogo da fila — o fluxo é considerado autoridade. ATENÇÃO — o elemento pode ser IGNORADO de propósito: dentro da automação "ao alterar o carrinho" da fila, se uma PESSOA (atendente, cliente ou assistente de IA) alterar o carrinho enquanto a automação roda, a substituição é descartada e o fluxo segue pelo caminho normal, sem erro. Isso evita que a lista montada antes — em geral a resposta de um ERP consultado segundos atrás — apague o item recém-acrescentado; a execução pendente da automação refaz a conferência com o carrinho atual. Use onConcurrentChange: "apply" para gravar assim mesmo. A ocorrência é registrada no depurador do fluxo. CARRINHO DE UM ATENDIMENTO (cartTarget: "chat", opcional): em vez do ID da oportunidade, o elemento pode agir no carrinho sincronizado de um atendimento — o do próprio fluxo (chatId vazio) ou outro atendimento aberto (chatId, ex.: um item da lista do queueChats). Se o atendimento ainda não tiver carrinho, o elemento o cria. Só vale em fila com Carrinho sincronizado ativo, e numa automação sem atendimento (a "ao alterar o carrinho" da fila, a de etapa do funil) o chatId vazio não tem carrinho: ali use opportunityId {{opportunity_id}}. Omitido = pelo opportunityId, como sempre.

**No editor, escolha:** *Substituir carrinho da oportunidade* **Disponível em:** Todos **Tipo interno:** `141` **Config padrão:** `{"opportunityId":"","cartData":"","nextElementId":"","onConcurrentChange":"skip"}`

**Como se escreve:** `meu_rotulo: replaceOpportunityCart opportunityId="..." cartData="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade cujo carrinho será substituído. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" Exceção: com cartTarget 'chat' deixe vazio (o campo é ignorado). |
| `cartData` | `string` | sim | Objeto JSON com o carrinho completo. Normalmente uma variável interpolada, exemplo: "{{resposta_erp}}". Formato: {"items": [{"id": 12, "qty": 2, "discount": 5, "systemdiscount": 10, "disableUsersDiscount": true, "notes": "Preço de contrato"}], "freight": 15.90}. Também aceita o array puro. Em cada item, "internalcode" pode substituir "id". Itens sem produto correspondente no catálogo são ignorados. O que NÃO estiver na lista é REMOVIDO do carrinho. |

### sendCartButton

Envia ao cliente uma MENSAGEM com um botão que ABRE O CARRINHO dele para conferência.

> É apenas um ATALHO DE NAVEGAÇÃO: não altera o carrinho, não acrescenta nem remove itens, não fecha pedido e não muda etapa de oportunidade nenhuma. Serve para quando o cliente montou o carrinho e não percebeu onde ele fica, ou para convidá-lo a conferir antes de fechar. Funciona por DOIS caminhos, conforme a fila: - WebChat V2 (type 26) com o catálogo habilitado: a mensagem chega como uma bolha de atalho dentro do próprio chat. - Filas com Catálogo sincronizado local (Facebook, Telegram, WhatsApp não oficial (WAMD 2 e WAMD 3), WhatsApp Cloud API, Instagram e Genérica 2): a mensagem chega como um BOTÃO DE URL que abre o catálogo da empresa direto no carrinho. NÃO depende do Carrinho sincronizado: funciona igual com o carrinho local. Depende de a fila entregar catálogo ao cliente por um desses caminhos — sem catálogo o cliente não tem carrinho para abrir. Se o fluxo não possuir atendimento associado, ou a fila não entregar catálogo, o elemento é IGNORADO e o fluxo segue normalmente, sem aresta de erro e sem enviar mensagem nenhuma. A mensagem fica no histórico: reaparece no recarregamento e no eco ao agente.

**No editor, escolha:** *Enviar botão de ver carrinho* **Disponível em:** Todos **Tipo interno:** `140` **Config padrão:** `{"bodyText":"","buttonText":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: sendCartButton bodyText="..." buttonText="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `bodyText` | `string` | sim | Texto exibido no corpo da mensagem, junto ao botão que abre o carrinho. Pode-se utilizar variáveis no conteúdo, exemplo: "{{body_text}}" |
| `buttonText` | `string` | sim | Texto do botão que abre o carrinho no WebChat (ex.: "Ver carrinho"). Pode-se utilizar variáveis no conteúdo, exemplo: "{{button_text}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### addOrEditProductToOpportunity

Adiciona ou modifica um produto a uma oportunidade no CRM do sistema. Permite definir quantidade, desconto e estratégia de conflito quando o produto já existir. O desconto é sempre PERCENTUAL (0 a 100). Em fila de WebChat V2 com CARRINHO SINCRONIZADO, se a oportunidade for o carrinho do atendimento em curso, o item entra AO VIVO na tela do cliente. Atenção: ao contrário do que o cliente, o agente e o assistente de IA conseguem lançar, este elemento NÃO está limitado ao catálogo daquela fila e não recusa produto arquivado, indisponível ou oculto para clientes — o fluxo é considerado autoridade. Um produto que o cliente não encontraria sozinho pode, por aqui, aparecer no carrinho dele com nome, foto e preço. Se o carrinho estiver bloqueado, o elemento ainda assim altera o carrinho: o bloqueio vale para os usuários, não para o fluxo.

> Além do desconto normal, o elemento aplica o DESCONTO DO SISTEMA (systemDiscount / systemRecurrentDiscount): um desconto que o agente NÃO consegue alterar pela tela e que NÃO é limitado pelo teto de desconto do cadastro do produto. Ele SOMA com o desconto concedido pelo agente, com teto de 100%. Para impedir a soma, use disableUsersDiscount, que zera o desconto do agente naquele item e bloqueia a edição. `notes` é um recado curto que aparece só no carrinho do ATENDENTE, nunca no catálogo do cliente. Estes quatro campos são opcionais e, DEIXADOS EM BRANCO, NÃO ALTERAM o que a linha já tinha — mande 0 explicitamente para zerar. CARRINHO DE UM ATENDIMENTO (cartTarget: "chat", opcional): em vez do ID da oportunidade, o elemento pode agir no carrinho sincronizado de um atendimento — o do próprio fluxo (chatId vazio) ou outro atendimento aberto (chatId, ex.: um item da lista do queueChats). Se o atendimento ainda não tiver carrinho, o elemento o cria. Só vale em fila com Carrinho sincronizado ativo, e numa automação sem atendimento (a "ao alterar o carrinho" da fila, a de etapa do funil) o chatId vazio não tem carrinho: ali use opportunityId {{opportunity_id}}. Omitido = pelo opportunityId, como sempre.

**No editor, escolha:** *Adicionar/Editar produto na oportunidade* **Disponível em:** Todos **Tipo interno:** `96` **Config padrão:** `{"opportunityId":"","searchType":"id","productId":"","quantity":"1","discount":"0","conflictStrategy":"sum","nextElementId":""}`

**Como se escreve:** `meu_rotulo: addOrEditProductToOpportunity opportunityId="..." searchType="id" productId="..." quantity="1"`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade que receberá o produto. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" Exceção: com cartTarget 'chat' deixe vazio (o campo é ignorado). |
| `searchType` | `'id' \| 'code'` | sim | Tipo de busca para localizar o produto. 'id' para buscar pelo ID do produto no sistema, 'code' para buscar pelo código interno do produto. |
| `productId` | `string` | sim | Lista de códigos internos ou IDs dos produtos que compõem o pedido, separados por vírgula quando mais de um. Pode-se utilizar variáveis no conteúdo, exemplo: "{{product_ids}}" ou "123,456,789" |
| `quantity` | `string` | sim | Lista de quantidades dos produtos que compõem o pedido, separados por vírgula quando mais de um. Deve estar na mesma ordem dos productId. Pode-se utilizar variáveis no conteúdo, exemplo: "{{quantities}}" ou "2,1,5" |
| `discount` | `string` |  | Desconto PERCENTUAL aplicado ao produto, de 0 a 100 (ex.: "10" para 10%). Não existe desconto por valor absoluto. Pode-se utilizar variáveis no conteúdo, exemplo: "{{discount}}" |
| `conflictStrategy` | `'sum' \| 'replace' \| 'ignore' \| 'subtract'` | sim | Estratégia de conflito quando o produto já existir na oportunidade. 'sum' para somar a quantidade, 'replace' para substituir a configuração, 'ignore' para ignorar se já existir, 'subtract' para subtrair a quantidade informada. |

### removeProductFromOpportunity

Remove um produto de uma oportunidade no CRM do sistema. O produto é completamente removido da lista de produtos da oportunidade.

> CARRINHO DE UM ATENDIMENTO (cartTarget: "chat", opcional): em vez do ID da oportunidade, o elemento pode agir no carrinho sincronizado de um atendimento — o do próprio fluxo (chatId vazio) ou outro atendimento aberto (chatId, ex.: um item da lista do queueChats). Se o atendimento ainda não tiver carrinho, o elemento não faz nada e o fluxo segue. Só vale em fila com Carrinho sincronizado ativo, e numa automação sem atendimento (a "ao alterar o carrinho" da fila, a de etapa do funil) o chatId vazio não tem carrinho: ali use opportunityId {{opportunity_id}}. Omitido = pelo opportunityId, como sempre.

**No editor, escolha:** *Remover produto da oportunidade* **Disponível em:** Todos **Tipo interno:** `97` **Config padrão:** `{"opportunityId":"","searchType":"id","productId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: removeProductFromOpportunity opportunityId="..." searchType="id" productId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade de onde o produto será removido. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" Exceção: com cartTarget 'chat' deixe vazio (o campo é ignorado). |
| `searchType` | `'id' \| 'code'` | sim | Tipo de busca para localizar o produto. 'id' para buscar pelo ID do produto no sistema, 'code' para buscar pelo código interno do produto. |
| `productId` | `string` | sim | ID ou código interno do produto que será removido. Pode-se utilizar variáveis no conteúdo, exemplo: "{{product_id}}" |

### clearProductListOfOpportunity

Limpa completamente a lista de produtos associados a uma oportunidade no CRM do sistema. Todos os produtos serão removidos da oportunidade.

> CARRINHO DE UM ATENDIMENTO (cartTarget: "chat", opcional): em vez do ID da oportunidade, o elemento pode agir no carrinho sincronizado de um atendimento — o do próprio fluxo (chatId vazio) ou outro atendimento aberto (chatId, ex.: um item da lista do queueChats). Se o atendimento ainda não tiver carrinho, o elemento não faz nada e o fluxo segue. Só vale em fila com Carrinho sincronizado ativo, e numa automação sem atendimento (a "ao alterar o carrinho" da fila, a de etapa do funil) o chatId vazio não tem carrinho: ali use opportunityId {{opportunity_id}}. Omitido = pelo opportunityId, como sempre.

**No editor, escolha:** *Limpar lista de produtos da oportunidade* **Disponível em:** Todos **Tipo interno:** `98` **Config padrão:** `{"opportunityId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: clearProductListOfOpportunity opportunityId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `opportunityId` | `string` | sim | ID da oportunidade que terá sua lista de produtos limpa. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}" Exceção: com cartTarget 'chat' deixe vazio (o campo é ignorado). |

## Exemplos de uso

Fluxos completos que usam os elementos deste grupo. Cada exemplo foi compilado pelo próprio sistema antes de entrar aqui.

### Detectar interesse, criar oportunidade e mover no funil

Quando o cliente diz que quer comprar, cria a oportunidade no funil de vendas e ja a posiciona na etapa de negociacao.

1. **`options`** — abre o menu de intencao e separa quem quer comprar de quem so tem duvida.
2. **`question`** — pergunta qual produto despertou o interesse e guarda o texto em produto_interesse.
3. **`addOpportunity`** — cria a oportunidade no funil 1, etapa 1, com titulo, telefone, e-mail e valor; associa ao atendimento e ao contato atuais e devolve os dados em opp_interesse.
4. **`moveOpportunity`** — move a oportunidade recem-criada para a etapa 2 (Negociacao) do mesmo funil.
5. **`message`** — confirma ao cliente que o interesse foi registrado e que a negociacao segue no funil.
6. **`terminate`** — encerra a cadeia do menu.

```
inicio: options text="Como posso ajudar hoje?" type=0 {
  case quero text="Quero comprar" {
    pede: question varName="produto_interesse" text="Qual produto voce procura?"
    cria: addOpportunity pipelineId=1 stageId=1 resultVariableName="opp_interesse" opportunity.title.enabled=1 opportunity.title.content="Interesse - {{produto_interesse}}" opportunity.mainphone.enabled=1 opportunity.mainphone.content="{{contact_number}}" opportunity.mainmail.enabled=1 opportunity.mainmail.content="{{contact_email}}" opportunity.value.enabled=1 opportunity.value.content="{{chat_cart_total}}" opportunity.probability.enabled=1 opportunity.probability.content="30" opportunity.products.enabled=1 opportunity.products.content=[{"id":101,"qty":2}] opportunity.associateToCurrentChat.enabled=1 opportunity.associateToCurrentChat.content=true opportunity.associateToCurrentContact.enabled=1 opportunity.associateToCurrentContact.content=true
    move: moveOpportunity opportunityId="{{opportunity_id}}" stageId=2 pipelineId=1
    avisa: message text="Anotei seu interesse em {{produto_interesse}} e ja coloquei a oportunidade no funil de vendas."
    fim: terminate
  }
  case duvida text="Tenho uma duvida" {
    ajuda: message text="Vou passar voce para um atendente resolver a duvida."
    fimd: terminate
  }
  else {
    nao: message text="Nao entendi. Escolha uma das opcoes do menu."
    fimn: terminate
  }
}
```

> **Resultado:** O cliente ve a confirmacao do interesse e o time encontra a oportunidade ja criada na etapa de negociacao do funil.

### Montar o carrinho e enviar o botao para conferencia

Lanca os produtos que o cliente pediu no carrinho do atendimento e entrega a ele o botao que abre o carrinho para conferir.

1. **`addOrEditProductToOpportunity`** — lanca o produto 101 (2 unidades) somando a quantidade caso ele ja exista no carrinho.
2. **`addOrEditProductToOpportunity`** — lanca o produto de codigo SKU-204, 1 unidade e 10% de desconto, substituindo a configuracao anterior desse item.
3. **`message`** — mostra o resumo com o total do carrinho e a quantidade de itens.
4. **`sendCartButton`** — envia a mensagem com o botao que abre o carrinho do cliente para ele conferir itens e frete.
5. **`terminate`** — encerra a cadeia.

```
monta: addOrEditProductToOpportunity opportunityId="{{opportunity_id}}" searchType="id" productId="101" quantity="2" conflictStrategy="sum"
junta: addOrEditProductToOpportunity opportunityId="{{opportunity_id}}" searchType="code" productId="SKU-204" quantity="1" discount="10" conflictStrategy="replace"
resumo: message text="Seu carrinho esta em {{chat_cart_total}} com {{chat_cart_items_count}} itens."
botao: sendCartButton bodyText="Confira os itens e o frete antes de finalizar." buttonText="Abrir meu carrinho"
fim: terminate
```

> **Resultado:** O cliente recebe o resumo do total e o botao Abrir meu carrinho para revisar o pedido antes de finalizar.

### Bloquear o carrinho na conferencia e liberar depois

Trava o carrinho de um pedido em conferencia para ninguem alterar itens ou frete e o libera quando a conferencia termina.

1. **`message`** — informa o valor registrado do pedido antes de travar.
2. **`lockOpportunityCart`** — bloqueia o carrinho da oportunidade: itens e frete ficam somente leitura e os precos ficam congelados no valor do momento do bloqueio.
3. **`varCondition`** — consulta opportunity_cart_locked para confirmar que o bloqueio valeu.
4. **`question`** — espera o atendente digitar 1 quando a conferencia e o pagamento terminarem.
5. **`unlockOpportunityCart`** — desfaz o bloqueio e descongela os precos, devolvendo a edicao ao cliente e ao agente.
6. **`terminate`** — encerra a cadeia nos dois ramos.

```
registrado: message text="Pedido registrado no valor de {{chat_cart_total}}."
trava: lockOpportunityCart opportunityId="{{opportunity_id}}"
checa: varCondition value="{{opportunity_cart_locked}}" {
  case travado conditionOperator="=" conditionValue="1" {
    avisa: message text="Precos travados enquanto a conferencia e o pagamento acontecem."
    espera: question varName="pagamento_confirmado" text="Digite 1 quando o pagamento for confirmado"
    libera: unlockOpportunityCart opportunityId="{{opportunity_id}}"
    fim: message text="Conferencia concluida. Carrinho liberado para ajuste."
    fimf: terminate
  }
  else {
    sem_trava: message text="Nao consegui travar o carrinho agora; siga a conferencia manualmente."
    sem_travaf: terminate
  }
}
```

> **Resultado:** Enquanto a conferencia dura, ninguem edita o carrinho; ao terminar, o carrinho volta editavel e o pedido pode ser ajustado. Em fila WebChat V2 com carrinho sincronizado, bloqueie sempre depois do fechamento do pedido.

### Fechar a venda como ganha e reabrir em caso de arrependimento

Recupera a oportunidade do cliente no CRM e, conforme o desfecho, marca ganha, marca perdida ou reabre o negocio.

1. **`searchOpportunity`** — localiza a oportunidade pelo e-mail do contato e guarda os dados em opp_negocio.
2. **`options`** — oferece tres desfechos: ganho, perdido e arrependimento com reabertura.
3. **`winOpportunity`** — encerra a oportunidade como ganha, gravando o valor informado no fechamento.
4. **`loseOpportunity`** — encerra a oportunidade como perdida, registrando o motivo da perda.
5. **`reopenOpportunity`** — reabre a oportunidade que tinha sido fechada, devolvendo-a ao funil.
6. **`terminate`** — encerra a cadeia de cada opcao.

```
busca: searchOpportunity resultVariableName="opp_negocio" searchField="mainmail" searchValue="{{contact_email}}"
menu: options text="Como esta o negocio {{opportunity_title}}?" type=0 {
  case ganho text="Ganho - cliente fechou" {
    marca: winOpportunity opportunityId="{{opportunity_id}}" value="{{opportunity_value}}"
    avisa: message text="Oportunidade marcada como ganha. Bom trabalho!"
    fim: terminate
  }
  case perdido text="Perdido - cliente desistiu" {
    perde: loseOpportunity opportunityId="{{opportunity_id}}" reason="Cliente desistiu no fechamento"
    avisa2: message text="Oportunidade marcada como perdida."
    fim2: terminate
  }
  case arrependeu text="Cliente se arrependeu - reabrir" {
    reabre: reopenOpportunity opportunityId="{{opportunity_id}}"
    avisa3: message text="Oportunidade reaberta e de volta ao funil."
    fim3: terminate
  }
  else {
    nao: message text="Opcao invalida."
    fim4: terminate
  }
}
```

> **Resultado:** O desfecho do negocio fica refletido no CRM: ganho, perdido ou de volta ao funil quando o cliente se arrepende. Nao aponte winOpportunity nem loseOpportunity para a oportunidade que serve de carrinho do atendimento em fila com carrinho sincronizado.

### Sincronizar o carrinho inteiro a partir de um JSON de ERP

Le a resposta de um ERP e reescreve de uma vez toda a lista de itens do carrinho, ajustando total e frete.

1. **`request`** — chama o ERP em JSON e guarda a resposta com o prefixo erp (erp_status, erp_data, erp_total, erp_frete).
2. **`varCondition`** — segue o caminho bom somente quando erp_status == 200.
3. **`replaceOpportunityCart`** — substitui o carrinho INTEIRO pelo objeto JSON do ERP, inclusive removendo o que nao veio na resposta.
4. **`editOpportunity`** — acerta o valor e o frete da oportunidade com os numeros do ERP.
5. **`message`** — confirma que o carrinho foi sincronizado e mostra o total atual.
6. **`terminate`** — encerra a cadeia nos dois ramos.

```
consulta: request dataType="json" method="get" url="https://erp.exemplo.com/carrinho?pedido={{chat_id}}" varPrefix="erp"
checa: varCondition {
  case ok conditionOperator="expression" conditionValue="erp_status == 200" {
    troca: replaceOpportunityCart opportunityId="{{opportunity_id}}" cartData="{{erp_data}}"
    ajusta: editOpportunity pipelineId=1 opportunityId="{{opportunity_id}}" opportunity.title.enabled=1 opportunity.title.content="{{opportunity_title}}" opportunity.value.enabled=1 opportunity.value.content="{{erp_total}}" opportunity.freight.enabled=1 opportunity.freight.content="{{erp_frete}}"
    avisa: message text="Carrinho sincronizado com o ERP. Total atual: {{chat_cart_total}}."
    fim: terminate
  }
  else {
    erro: message text="Nao consegui ler o ERP agora. Sigo com o carrinho atual."
    errof: terminate
  }
}
```

> **Resultado:** O carrinho passa a refletir exatamente o pedido do ERP; se a consulta falha, o cliente segue com o carrinho que ja tinha.

### Baixa e devolucao de estoque ligadas ao pedido

Da baixa de estoque no ERP quando o pedido e confirmado e trata devolucao parcial ou total ajustando o carrinho.

1. **`request`** — envia a baixa de estoque do pedido ao ERP e guarda a resposta com o prefixo baixa.
2. **`varCondition`** — confirma a baixa somente quando baixa_status == 200.
3. **`options`** — pergunta se houve devolucao, separando parcial de total.
4. **`removeProductFromOpportunity`** — remove do pedido o produto devolvido (SKU-204).
5. **`addOrEditProductToOpportunity`** — lanca o item de troca no lugar do devolvido.
6. **`clearProductListOfOpportunity`** — zera a lista de produtos quando a devolucao e total.
7. **`message`** — informa o que foi feito com o pedido.
8. **`terminate`** — encerra a cadeia de cada opcao.

```
baixa: request dataType="json" method="post" url="https://erp.exemplo.com/estoque/baixa?pedido={{chat_id}}" varPrefix="baixa"
checa: varCondition {
  case ok conditionOperator="expression" conditionValue="baixa_status == 200" {
    confirma: message text="Baixa de estoque enviada para o pedido {{chat_id}}."
    menu: options text="O cliente devolveu algum item?" type=0 {
      case parcial text="Devolucao parcial" {
        tira: removeProductFromOpportunity opportunityId="{{opportunity_id}}" searchType="code" productId="SKU-204"
        troca: addOrEditProductToOpportunity opportunityId="{{opportunity_id}}" searchType="id" productId="102" quantity="1" conflictStrategy="sum"
        avisa: message text="O item devolvido saiu do pedido e o item de troca foi lancado."
        fim: terminate
      }
      case total text="Devolucao total" {
        zera: clearProductListOfOpportunity opportunityId="{{opportunity_id}}"
        avisa2: message text="Pedido zerado e itens recolocados em estoque."
        fim2: terminate
      }
      else {
        nada: message text="Sem devolucao. O pedido segue normal."
        fim3: terminate
      }
    }
  }
  else {
    falha: message text="Falha ao dar baixa no estoque; chamando o time de logistica."
    transfere: terminate
  }
}
```

> **Resultado:** O estoque e baixado no ERP junto do pedido e cada devolucao ajusta o carrinho: parcial troca o item, total esvazia o pedido.

### Congelar, anexar contrato, limpar tarefas e transferir a oportunidade

Faz a manutencao de uma oportunidade parada: esconde do time, clona para renovacao, limpa tarefas, anexa o contrato e troca o responsavel.

1. **`freezeOpportunity`** — congela a oportunidade ate a data informada, ocultando-a da lista dos agentes.
2. **`cloneOpportunity`** — clona a oportunidade para abrir uma copia de renovacao no mesmo funil e etapa.
3. **`clearOpportunityTasks`** — apaga as tarefas antigas ligadas a oportunidade.
4. **`insertFileOpportunity`** — associa o arquivo do contrato (fileId informado) a oportunidade.
5. **`transferOpportunity`** — transfere a oportunidade para outro responsavel, escolhendo um agente online.
6. **`unfreezeOpportunity`** — descongela a oportunidade, devolvendo-a a visao do time.
7. **`terminate`** — encerra a cadeia.

```
pausa: freezeOpportunity opportunityId="{{opportunity_id}}" freezeUntil="2026-11-30"
avisa: message text="Oportunidade congelada: ela some da lista do time ate a data informada."
copia: cloneOpportunity pipelineId=1 stageId=1 opportunityId="{{opportunity_id}}" resultVariableName="opp_renovacao"
limpa: clearOpportunityTasks opportunityId="{{opportunity_id}}"
anexa: insertFileOpportunity opportunityId="{{opportunity_id}}" fileId="99001"
passa: transferOpportunity opportunityId="{{opportunity_id}}" transferType=1 autoTransferStrategy=1 preferOnlineAgents=true
volta: unfreezeOpportunity opportunityId="{{opportunity_id}}"
fim: message text="Oportunidade de volta ao funil, com novo responsavel e sem as tarefas antigas."
fimf: terminate
```

> **Resultado:** A oportunidade volta ao funil com novo responsavel, contrato anexado e sem as tarefas antigas; a copia de renovacao fica criada.

### Guardas do funil: cancelar movimentacao e ganho indevidos

Em automacoes disparadas por mudanca de etapa ou por ganho, cancela o movimento ou o ganho quando a regra de negocio nao e atendida.

1. **`varCondition`** — avalia o nome da etapa atual da oportunidade para decidir se o movimento pode seguir.
2. **`cancelOpportunityMove`** — cancela a movimentacao de etapa em andamento quando a etapa nao esta liberada (so vale em automacao disparada por movimento).
3. **`cancelOpportunityWin`** — cancela o processo de ganho em andamento (so vale em automacao disparada por ganho).
4. **`message`** — avisa o time sobre o cancelamento.
5. **`terminate`** — encerra a cadeia nos dois ramos.

```
guarda: varCondition value="{{opportunity_stage_name}}" {
  case sem_pagamento conditionOperator="=" conditionValue="Revisao de credito" {
    cancela_move: cancelOpportunityMove
    avisa: message text="Etapa nao liberada sem pagamento confirmado. Movimentacao cancelada."
    fim: terminate
  }
  else {
    cancela_ganho: cancelOpportunityWin
    ok: message text="Ganho automatico cancelado: a negociacao continua no funil."
    okf: terminate
  }
}
```

> **Resultado:** O time recebe o aviso de que a movimentacao ou o ganho foram cancelados e a oportunidade continua onde estava. Na pratica, cada cancelador fica na automacao do seu proprio gatilho.

---

# Catálogo, pedidos e estoque

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-catalogo-pedidos.html*

**Resumo.** Vitrine, pedido enviado ao cliente e baixa de estoque. (7 elementos)

Vitrine, pedido enviado ao cliente e baixa de estoque.

| Elemento | O que faz |
|---|---|
| sendProductMessage | Envia uma mensagem de catálogo de produtos para o cliente. Permite enviar um ou mais produtos do catálogo da empresa; com vários, pode-se ap |
| getProductDetails | Busca um produto no catálogo do sistema, pelo ID ou pelo código interno, e disponibiliza seus detalhes em variáveis. |
| sendOrder | Envia uma mensagem de pedido (order) para o cliente. Funciona em filas WhatsApp Cloud API (cartão de pedido nativo) e também em filas de Web |
| updateOrderStatus | Atualiza o status de um pedido (order) enviado para o cliente. Funciona em filas WhatsApp Cloud API (status de pedido nativo) e também em fi |
| decrementProductStock | Diminui a "Quantidade em estoque" do CADASTRO de cada produto — não mexe no carrinho. Serve para o chatcommerce: ao fechar o pedido (por exe |
| incrementProductStock | Aumenta a "Quantidade em estoque" do CADASTRO de cada produto — não mexe no carrinho. Serve para devolver ao estoque o que foi baixado por d |
| manageProducts | Gerencia produtos do CADASTRO do catálogo (o mesmo do menu Produtos): cria, atualiza e remove, gravando pelo mesmo caminho do painel (o pain |

### sendProductMessage

Envia uma mensagem de catálogo de produtos para o cliente. Permite enviar um ou mais produtos do catálogo da empresa; com vários, pode-se apresentar como lista ou como carrossel.

> Como a mensagem chega depende da fila: - WebChat V2: vitrine desenhada dentro do próprio chat (lista ou carrossel). - WhatsApp Cloud API com catálogo da Meta: mensagem nativa de produto ou de lista de produtos. - Filas com Catálogo sincronizado local (Facebook, Telegram, WhatsApp não oficial (WAMD 2 e WAMD 3), WhatsApp Cloud API, Instagram e Genérica 2): a mensagem é convertida automaticamente em um BOTÃO DE URL que abre o catálogo da empresa já no produto, ou na vitrine filtrada com exatamente esses itens. Com um único produto que tenha foto, a imagem vai junto onde o canal permite. Nessas filas o Catálogo sincronizado local SUBSTITUI o catálogo da Meta: enquanto estiver ligado, as mensagens de produto deixam de referenciar o catálogo da Meta.

**No editor, escolha:** *Enviar mensagem de produtos* **Disponível em:** Todos **Tipo interno:** `95` **Config padrão:** `{"bodyText":"","headerText":"","footerText":"","sectionTitle":"","searchType":"id","productIds":"","nextElementId":"","presentationFormat":"list"}`

**Como se escreve:** `meu_rotulo: sendProductMessage bodyText="..." searchType="id" productIds="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `bodyText` | `string` | sim | Texto do corpo da mensagem que será enviada junto com os produtos. Pode-se utilizar variáveis no conteúdo, exemplo: "Olá {{chat_client_name}}, confira nossos produtos!" |
| `headerText` | `string` |  | Texto do cabeçalho da mensagem. Opcional. Pode-se utilizar variáveis no conteúdo, exemplo: "{{header_text}}" |
| `footerText` | `string` |  | Texto do rodapé da mensagem. Opcional. Pode-se utilizar variáveis no conteúdo, exemplo: "{{footer_text}}" |
| `sectionTitle` | `string` |  | Título da seção de produtos. Opcional. Esse campo só tem efeito se mais de um produto estiver sendo enviado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{section_title}}" |
| `searchType` | `'id' \| 'code'` | sim | Tipo de busca para localizar os produtos. 'id' para buscar pelo ID do produto no sistema, 'code' para buscar pelo código interno do produto. |
| `productIds` | `string` | sim | ID(s) ou código(s) interno(s) do(s) produto(s) que serão enviados, separados por vírgula quando mais de um. Pode-se utilizar variáveis no conteúdo, exemplo: "{{product_id}}" ou "123,456,789" |

### getProductDetails

Busca um produto no catálogo do sistema, pelo ID ou pelo código interno, e disponibiliza seus detalhes em variáveis.

> As seguintes variáveis são criadas automaticamente (o prefixo é o nome definido em resultVariableName, padrão "product"): resultVariableName: objeto com os detalhes do produto, ou null se o produto não for encontrado. Os campos podem ser acessados com notação de ponto, exemplo: "{{product_details.product_name}}". resultVariableName + "_found": 1 se o produto foi encontrado, 0 caso contrário. Exemplo de nome final: "product_details_found". Campos disponíveis no objeto do produto: product_id, product_name, product_description, product_url, product_internal_code, product_gtin, product_measurement_unit, product_value (preço que VALE para o item, em reais: o promocional em vigor quando houver, senão o de tabela — é o mesmo preço que o carrinho e o cartão de pedido cobram), product_value_cents (preço de TABELA em centavos, sem o promocional), product_recurrent_value, product_recurrent_value_cents, product_quantity, product_discount, product_recurrent_discount, product_total_value, product_total_recurrent_value, product_max_discount, product_max_recurrent_discount, product_commission, product_available, product_currency, product_condition, product_brand, product_sale_price, product_sale_price_cents, product_status, product_gender, product_size, product_age_group, product_mpn, product_qty, product_category, product_color, product_material, product_item_group_id, product_observations (observações internas do cadastro do produto, texto livre de até 500 caracteres), product_external, product_hidden_from_clients, product_add_to_queues, product_queues, product_groups, product_photos, product_files, product_associated_forms, product_photo_id, product_photo_auth e product_photo_url.

**No editor, escolha:** *Buscar detalhes do produto* **Disponível em:** Todos **Tipo interno:** `107` **Config padrão:** `{"searchType":"id","searchValue":"","resultVariableName":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: getProductDetails searchType="id" searchValue="..." resultVariableName="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `searchType` | `'id' \| 'code'` | sim | Tipo de busca para localizar o produto. 'id' - busca pelo ID do produto no sistema (padrão), 'code' - busca pelo código interno do produto |
| `searchValue` | `string` | sim | Valor da busca, ID ou código interno do produto conforme o searchType. Pode-se utilizar variáveis no conteúdo, exemplo: "{{product_id}}" |
| `resultVariableName` | `string` | sim | Nome da variável que receberá os detalhes do produto. Adicionar somente o nome da variável, sem chaves. Exemplo: "product_details". Se vazio, será utilizado o nome "product" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### sendOrder

Envia uma mensagem de pedido (order) para o cliente. Funciona em filas WhatsApp Cloud API (cartão de pedido nativo) e também em filas de WebChat V2, que renderizam o mesmo cartão — as formas de pagamento "none" e "both" são exclusivas do WebChat V2. Em fila Telegram — o tipo atual, com conta e bot, e não as filas antigas TG e TG Bot — o pedido chega como uma mensagem organizada com os itens e os totais, com o código Pix num botão de copiar e o link de pagamento como botão; e só pode ser enviado dentro da janela de 24 horas do bot (ver a variável de atendimento chatRichMessageAllowed). Em fila de WebChat V2 com CARRINHO SINCRONIZADO, este elemento apenas ENVIA um cartão de pedido ao cliente: ele não fecha o pedido do carrinho, não move a oportunidade de etapa e não trava o carrinho. Para fechar de verdade, deixe que o cliente, o agente ou o assistente de IA finalize o carrinho — a fila pode ser configurada para enviar essa mensagem sozinha na conversão.

**No editor, escolha:** *Enviar pedido* **Disponível em:** WA Cloud API,WebChat V2,Telegram **Tipo interno:** `99` **Config padrão:** `{"phoneNumber":"","orderId":"","searchType":"id","productId":"","quantity":"","names":"","prices":"","expiration":"","taxes":"","discount":"","shipping":"","paymentType":"payment_link","paymentData":"","pixCode":"","pixMerchantName":"","pixKey":"","pixKeyType":"CPF","headerImageChooseType":0,"headerImageId":"","bodyText":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: sendOrder orderId="..." searchType="id" productId="..." quantity="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `phoneNumber` | `string` |  | Número de telefone para onde o pedido será enviado. Obrigatório se o fluxo está sendo executado sem atendimento associado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{chat_client_number}}" |
| `orderId` | `string` | sim | ID do pedido. Pode-se utilizar variáveis no conteúdo, exemplo: "{{order_id}}" |
| `searchType` | `'id' \| 'code'` | sim | Tipo de busca para localizar o produto. 'id' para buscar pelo ID do produto no sistema, 'code' para buscar pelo código interno do produto. |
| `productId` | `string` | sim | Lista de códigos internos dos produtos que compõem o pedido, separados por vírgula quando mais de um. Pode-se utilizar variáveis no conteúdo, exemplo: "{{product_ids}}" ou "123,456,789" |
| `quantity` | `string` | sim | Lista de quantidades dos produtos que compõem o pedido, separados por vírgula quando mais de um. Deve estar na mesma ordem dos productId. Pode-se utilizar variáveis no conteúdo, exemplo: "{{quantities}}" ou "2,1,5" |
| `names` | `string` |  | Lista de nomes dos produtos que compõem o pedido, separados por vírgula e encapsulados por "". Pode-se utilizar variáveis no conteúdo, exemplo: "{{product_names}}" ou '"Produto 1","Produto 2","Produto 3"'. Obrigatório se os produtos não estiverem cadastrados no sistema. |
| `prices` | `string` |  | Lista de preços unitários dos produtos que compõem o pedido, separados por vírgula quando mais de um. Se não informado os preços base dos produtos será utilizado. Deve estar na mesma ordem dos productId. Pode-se utilizar variáveis no conteúdo, exemplo: "{{prices}}" ou "2.5,1.2,5". Obrigatório se os produtos não estiverem cadastrados no sistema. |
| `expiration` | `string` |  | Prazo em segundos para que expire o pedido. Pode-se utilizar variáveis no conteúdo, exemplo: "{{expiration_time}}" |
| `taxes` | `string` |  | Valor total de impostos aplicados ao pedido. Pode-se utilizar variáveis no conteúdo, exemplo: "{{taxes}}" ou "3.5" |
| `discount` | `string` |  | Valor total de desconto aplicado ao pedido. Pode-se utilizar variáveis no conteúdo, exemplo: "{{discount}}" ou "3.5" |
| `shipping` | `string` |  | Custo total de envio aplicado ao pedido. Pode-se utilizar variáveis no conteúdo, exemplo: "{{shipping_cost}}" ou "3.5" |
| `paymentType` | `'none' \| 'payment_link' \| 'pix' \| 'both'` | sim | Tipo de pagamento. 'payment_link' para link de pagamento, 'pix' para código Pix. 'none' (sem pagamento) e 'both' (link E Pix) só funcionam em filas WebChat V2 (tipo 26). |
| `paymentData` | `string` |  | Link de pagamento se paymentType === 'payment_link' ou 'both'. Pode-se utilizar variáveis, exemplo: "{{payment_link}}" |
| `pixCode` | `string` |  | Código Pix copia-e-cola (BR Code). No WebChat V2 gera o QR e é o texto copiado. Obrigatório se paymentType === 'pix' ou 'both'. Pode-se utilizar variáveis, exemplo: "{{pix_code}}" |
| `pixMerchantName` | `string` |  | Nome do recebedor do Pix. Obrigatório se paymentType === 'pix' ou 'both'. Pode-se utilizar variáveis, exemplo: "{{merchant_name}}" |
| `pixKey` | `string` |  | Chave Pix. Obrigatório se paymentType === 'pix' ou 'both'. Pode-se utilizar variáveis, exemplo: "{{pix_key}}" |
| `pixKeyType` | `'CPF' \| 'CNPJ' \| 'EMAIL' \| 'PHONE' \| 'EVP'` |  | Tipo da chave Pix. Obrigatório se paymentType === 'pix' ou 'both'. |
| `headerImageChooseType` | `0 \| 1` |  | Tipo de escolha da imagem do cabeçalho. 0 - Selecionar da galeria, 1 - Informar ID ou variável. |
| `headerImageId` | `string` |  | ID da imagem do cabeçalho. Pode-se utilizar variáveis, exemplo: "{{image_id}}" |
| `bodyText` | `string` | sim | Texto do corpo da mensagem. Pode-se utilizar variáveis no conteúdo, exemplo: "Olá {{chat_client_name}}, segue seu pedido!" |

### updateOrderStatus

Atualiza o status de um pedido (order) enviado para o cliente. Funciona em filas WhatsApp Cloud API (status de pedido nativo) e também em filas de WebChat V2, que renderizam a mesma atualização. Em fila Telegram — o tipo atual, com conta e bot, e não as filas antigas TG e TG Bot — a atualização chega como mensagem de texto, porque o canal não tem cartão de pedido nativo. Atualiza apenas a mensagem de pedido já enviada: não altera a oportunidade nem a etapa dela no funil.

**No editor, escolha:** *Atualizar status do pedido* **Disponível em:** WA Cloud API,WebChat V2,Telegram **Tipo interno:** `100` **Config padrão:** `{"phoneNumber":"","orderId":"","status":"pending","statusDescription":"","newPaymentStatus":"","headerImageChooseType":0,"headerImageId":"","bodyText":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: updateOrderStatus orderId="..." status="pending" bodyText="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `phoneNumber` | `string` |  | Número de telefone para onde a atualização será enviada. Obrigatório se o fluxo está sendo executado sem atendimento associado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{chat_client_number}}" |
| `orderId` | `string` | sim | ID do pedido que está sendo atualizado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{order_id}}" |
| `status` | `'pending' \| 'processing' \| 'partially-shipped' \| 'shipped' \| 'completed' \| 'canceled'` | sim | Novo status do pedido. |
| `statusDescription` | `string` |  | Descrição do novo estado com informações adicionais úteis ao cliente. Preenchimento opcional. Pode-se utilizar variáveis no conteúdo, exemplo: "{{status_description}}" |
| `newPaymentStatus` | `'' \| 'pending' \| 'captured' \| 'failed'` |  | Novo estado do pagamento. Deixar vazio para não atualizar o status do pagamento. |
| `headerImageChooseType` | `0 \| 1` |  | Tipo de escolha da imagem do cabeçalho. 0 - Selecionar da galeria, 1 - Informar ID ou variável. |
| `headerImageId` | `string` |  | ID da imagem do cabeçalho. Pode-se utilizar variáveis, exemplo: "{{image_id}}" |
| `bodyText` | `string` | sim | Texto do corpo da mensagem. Pode-se utilizar variáveis no conteúdo, exemplo: "Seu pedido foi atualizado!" |

### decrementProductStock

Diminui a "Quantidade em estoque" do CADASTRO de cada produto — não mexe no carrinho. Serve para o chatcommerce: ao fechar o pedido (por exemplo, na automação da etapa de pedido), baixe do estoque o que foi vendido. O estoque PARA EM ZERO: se o carrinho pedir mais do que há, o estoque fica em 0 e a diferença é informada em <nome>_shortfall; um produto que já estava com estoque 0 ou negativo não é alterado. Com setUnavailableAtZero (padrão true), o produto cujo estoque ESTE elemento levou a zero é marcado como INDISPONÍVEL — sai do catálogo do cliente e deixa de poder ser incluído pelo cliente, pelo atendente ou pelo assistente no carrinho sincronizado (os elementos de produto do fluxo e a tela da oportunidade continuam podendo incluí-lo); a linha dele que já estiver num carrinho sincronizado só pode ser removida. ALVO (stockTarget): "opportunity" (padrão) = os itens do carrinho da oportunidade em opportunityId — vale também para oportunidade já GANHA ou PERDIDA, o uso típico é a automação de etapa/ganho com opportunityId "{{opportunity_id}}"; "chat" = os itens do carrinho sincronizado de um atendimento (chatId vazio = o do fluxo; preenchido = outro atendimento aberto; nunca cria carrinho, e depois que o carrinho vira pedido use "opportunity"); "product" = um produto avulso (productId por id ou, com searchType "code", pelo código interno; quantity, padrão 1). Linhas repetidas do mesmo produto são somadas; quantidade fracionária (0,5 kg) sobe para o próximo inteiro, porque o estoque é inteiro. NÃO há proteção contra repetição: cada execução aplica de novo — se a automação de etapa puder rodar mais de uma vez para o mesmo carrinho, controle isso no fluxo. Nada interrompe o fluxo: alvo não encontrado, carrinho vazio ou produto inexistente só ficam registrados na depuração. RESULTADO (resultVariableName, opcional): a variável recebe a lista por produto ({productId, name, units, before, after, shortfall, available}), <nome>_error o código da falha (vazio em sucesso; OPPORTUNITY_NOT_FOUND, CART_NOT_FOUND, PRODUCT_NOT_FOUND, INVALID_QUANTITY, EMPTY_CART, VIRTUAL_CHAT — na aba "Testar" o estoque real nunca é alterado) e <nome>_shortfall as unidades que faltaram. Uma importação/sincronização de catálogo que traga a quantidade em estoque (a coluna quantity_to_sell_on_facebook, do formato Meta) sobrescreve o estoque com o valor do arquivo (e a disponibilidade também é reescrita pela importação); o formato Google não traz estoque. EXEMPLOS: carrinho da oportunidade → stockTarget "opportunity" + opportunityId "{{opportunity_id}}"; carrinho do atendimento do fluxo → stockTarget "chat" (chatId vazio); produto avulso → stockTarget "product" + productId "123" + quantity "2". Campos de um modo preenchidos em outro são recusados na gravação.

**No editor, escolha:** *Baixar estoque* **Disponível em:** Todos **Tipo interno:** `148` **Config padrão:** `{"stockTarget":"opportunity","nextElementId":"","opportunityId":"","setUnavailableAtZero":true}`

**Como se escreve:** `meu_rotulo: decrementProductStock stockTarget="opportunity" opportunityId="{{opportunity_id}}"`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `stockTarget` | `'opportunity' \| 'chat' \| 'product'` | sim | De onde vêm os produtos. 'opportunity' (padrão): os itens do carrinho da oportunidade em opportunityId (também oportunidade ganha ou perdida). 'chat': os itens do carrinho sincronizado do atendimento em chatId. 'product': um produto avulso, em productId + quantity. |

### incrementProductStock

Aumenta a "Quantidade em estoque" do CADASTRO de cada produto — não mexe no carrinho. Serve para devolver ao estoque o que foi baixado por decrementProductStock, por exemplo quando o pedido é cancelado ou perdido. Atenção: se o decremento parou em zero por falta de estoque, devolver a quantidade inteira do carrinho devolve mais do que foi baixado — para desfazer exatamente, use a lista da variável de resultado do decremento (before − after de cada produto) no modo "product". Com setAvailableWhenRestocked (padrão true), o produto volta a ficar DISPONÍVEL apenas se a indisponibilidade era por falta de estoque — o estoque estava em 0 ou menos e passou a ficar acima de zero; um produto desativado à mão com estoque positivo continua indisponível. ALVO (stockTarget): "opportunity" (padrão) = os itens do carrinho da oportunidade em opportunityId — vale também para oportunidade já GANHA ou PERDIDA, o uso típico é a automação de etapa/ganho com opportunityId "{{opportunity_id}}"; "chat" = os itens do carrinho sincronizado de um atendimento (chatId vazio = o do fluxo; preenchido = outro atendimento aberto; nunca cria carrinho, e depois que o carrinho vira pedido use "opportunity"); "product" = um produto avulso (productId por id ou, com searchType "code", pelo código interno; quantity, padrão 1). Linhas repetidas do mesmo produto são somadas; quantidade fracionária (0,5 kg) sobe para o próximo inteiro, porque o estoque é inteiro. NÃO há proteção contra repetição: cada execução aplica de novo — se a automação de etapa puder rodar mais de uma vez para o mesmo carrinho, controle isso no fluxo. Nada interrompe o fluxo: alvo não encontrado, carrinho vazio ou produto inexistente só ficam registrados na depuração. RESULTADO (resultVariableName, opcional): a variável recebe a lista por produto ({productId, name, units, before, after, shortfall, available}), <nome>_error o código da falha (vazio em sucesso; OPPORTUNITY_NOT_FOUND, CART_NOT_FOUND, PRODUCT_NOT_FOUND, INVALID_QUANTITY, EMPTY_CART, VIRTUAL_CHAT — na aba "Testar" o estoque real nunca é alterado) e <nome>_shortfall as unidades que faltaram. Uma importação/sincronização de catálogo que traga a quantidade em estoque (a coluna quantity_to_sell_on_facebook, do formato Meta) sobrescreve o estoque com o valor do arquivo (e a disponibilidade também é reescrita pela importação); o formato Google não traz estoque. EXEMPLOS: carrinho da oportunidade → stockTarget "opportunity" + opportunityId "{{opportunity_id}}"; carrinho do atendimento do fluxo → stockTarget "chat" (chatId vazio); produto avulso → stockTarget "product" + productId "123" + quantity "2". Campos de um modo preenchidos em outro são recusados na gravação.

**No editor, escolha:** *Devolver ao estoque* **Disponível em:** Todos **Tipo interno:** `149` **Config padrão:** `{"stockTarget":"opportunity","nextElementId":"","opportunityId":"","setAvailableWhenRestocked":true}`

**Como se escreve:** `meu_rotulo: incrementProductStock stockTarget="opportunity" opportunityId="{{opportunity_id}}"`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `stockTarget` | `'opportunity' \| 'chat' \| 'product'` | sim | De onde vêm os produtos. 'opportunity' (padrão): os itens do carrinho da oportunidade em opportunityId (também oportunidade ganha ou perdida). 'chat': os itens do carrinho sincronizado do atendimento em chatId. 'product': um produto avulso, em productId + quantity. |

### manageProducts

Gerencia produtos do CADASTRO do catálogo (o mesmo do menu Produtos): cria, atualiza e remove, gravando pelo mesmo caminho do painel (o painel é avisado na hora, o histórico registra a alteração como "[FLUXO]" e o catálogo do WebChat e o feed são reprocessados). Saída única; o fluxo SEMPRE segue — o desfecho fica nas variáveis.

> OPERAÇÃO (operation): "upsert" (padrão: atualiza se achar, cria se não achar), "create" (só cria; código interno já existente = DUPLICATE_CODE — também quando o código vem do campo internalcode, e ao trocar o código de um produto para um que outro produto já usa), "update" (só atualiza; não achou = NOT_FOUND) ou "remove" (conforme removeMode). MODO SINGLE (inputMode "single", padrão): um produto. productKey identifica o produto conforme matchBy ("internalcode", padrão, ou "id"); obrigatório em update/remove; em upsert, VAZIO = criar. productFields liga cada campo do cadastro com {enabled: 1, content: "..."} (name, description, value, saleprice, available, qty, brand, gtin, mpn, category, color, size, material, url, status, hiddenfromclients, measurementunit, observations, internalcode); campo desligado não é enviado. extraFields faz o mesmo com os campos adicionais do cadastro, pela key ({cor: {enabled: 1, content: "Azul"}}; as keys estão em automations_get_system_data ["product_extra_fields"]). images: URLs separadas por quebra de linha ou vírgula (a vírgula só separa quando vem antes de outra URL, então vírgula dentro da URL, como em "w_500,h_500", é preservada; vazio = não mexe nas fotos). groups: ids de grupo de produtos separados por vírgula (vazio = não mexe; preenchido = substitui os grupos do produto). Na criação por código, productKey vira o código interno do produto novo. MODO JSON (inputMode "json"): lote a partir de uma variável, ex.: itemsJson="{{api_produtos}}" — a variável pode guardar a resposta de um request (objeto) ou o texto JSON. Aceita o array de itens ou {items: [...]}; no máximo 200 itens por execução (acima: TOO_MANY_ITEMS e nada é processado — pagine com o elemento de laço). Cada item: {id?, internalcode?, op?: "upsert"|"create"|"update"|"remove", name?, description?, value?, saleprice?, available?, qty?, brand?, gtin?, mpn?, category?, color?, size?, material?, url?, status?: "active"|"archived", hiddenfromclients?, measurementunit?, observations?, images?: [urls] ou texto, groups?: [ids], extra?: {key: valor|null}}. Chave ausente = não mexe; null = limpa (onde limpar é permitido). O op do item sobrepõe a operation do elemento. Campo adicional desconhecido ou inválido falha o item inteiro (cada item é atômico). IDENTIFICAÇÃO: com id, o id vence; sem id, vale o código interno. Mais de um produto com o mesmo código = AMBIGUOUS_CODE (o item falha; use o id). Produto importado de feed (external) pode ser atualizado, mas o código interno dele não muda (EXTERNAL_KEY_LOCKED); a próxima carga do feed pode sobrescrever os campos que vierem nela. VALORES: dinheiro (value, saleprice) em REAIS, aceita "12,90"; ligado e vazio em número/dinheiro/sim-não/status = INVALID_VALUE (o preço nunca é zerado em silêncio); texto ligado e vazio LIMPA o campo; o nome não pode ser vazio (na criação: MISSING_NAME). Um campo preenchido com {{variavel}} que resolve vazio conta como valor vazio, nunca como "padrão". available e hiddenfromclients aceitam 1/0/sim/não. Sem available, o produto criado nasce disponível. Campos adicionais: multisseleção separada por "|", data AAAA-MM-DD ou DD/MM/AAAA, sim/não; vazio remove o valor. REMOÇÃO (removeMode, do ELEMENTO): "archive" (padrão, status=archived), "unavailable" (available=0) ou "delete" — EXCLUSÃO DEFINITIVA do produto, sem volta. Um item com op "remove" usa SEMPRE o removeMode do elemento (o dado nunca pede exclusão definitiva). Remover produto inexistente vira "skipped", não erro (uma sincronização reexecutada não falha). FOTOS: só por URL, baixadas pelo servidor (nunca por id de arquivo); até 10 por item e 50 downloads por execução, com prazo total de 120 s (o excedente não é baixado: aviso IMAGE_LIMIT, o produto é gravado mesmo assim). O conjunto de fotos é atômico: todas baixadas = substitui TODAS as fotos do produto (inclusive as anexadas à mão); alguma falhou = mantém as antigas (aviso IMAGE_DOWNLOAD_FAILED ou IMAGE_AUTH_INVALID). URLs iguais às da última vez não são baixadas de novo. CREDENCIAL da URL (usuario:senha@host, #omni-bearer=<token>, #omni-header=Nome:valor) SÓ POR VARIÁVEL, ex.: "https://host/foto.jpg#omni-bearer={{token}}" — credencial literal no campo images (ou no texto do itemsJson) é recusada na gravação. RESULTADO (resultVariableName, padrão "catalog_result"): {ok, total, created, updated, removed, unchanged, skipped, failed, items: [{index, id, internalcode, action, error?, warnings?}] (até 50), errors: [{index, internalcode, code, message}] (até 20)} — nunca URLs nem valores de campo. resultVariableName + "_error": "" em sucesso total ou VIRTUAL_CHAT (na aba "Testar" o catálogo real nunca é alterado), INVALID_JSON, TOO_MANY_ITEMS, PARTIAL (algum item falhou), ALL_FAILED, NOT_FOUND (single) ou INVALID_CONFIG. resultVariableName + "_id": id do produto (single). Códigos de item: NOT_FOUND, AMBIGUOUS_CODE, DUPLICATE_CODE, MISSING_NAME, MISSING_KEY, INVALID_VALUE:<campo>, UNKNOWN_EXTRA_FIELD:<key>, INVALID_EXTRA_VALUE:<key>, INVALID_GROUP, EXTERNAL_KEY_LOCKED, SAVE_FAILED. Item sem mudança = "unchanged" (nada é gravado). RAMO DE ERRO: em seguida, um varCondition sobre "{{catalog_result_error}}" (diferente de vazio = falha). A busca do assistente de IA é atualizada sozinha: só os produtos cujo texto indexado mudou são reindexados, de forma espaçada (não precisa de outro elemento). Sem coordenação com a importação de catálogo: se o produto criado pelo fluxo for colocado num grupo que recebe importação com ação para ausentes (marcar indisponível ou excluir), a próxima importação que não o listar aplica essa ação a ele; use grupos que não recebem importação. Não vale em URA telefônica.

**No editor, escolha:** *Gerenciar produtos do catálogo* **Disponível em:** Todos **Tipo interno:** `156` **Config padrão:** `{"operation":"upsert","inputMode":"single","itemsJson":"","matchBy":"internalcode","productKey":"","productFields":{},"extraFields":{},"images":"","groups":"","removeMode":"archive","resultVariableName":"catalog_result","nextElementId":""}`

**Como se escreve:** `meu_rotulo: manageProducts operation="upsert" inputMode="json" itemsJson="{{api_produtos}}"`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `operation` | `string` | sim | 'upsert' (padrão: atualiza se achar, cria se não achar) \| 'create' \| 'update' \| 'remove' |
| `inputMode` | `string` |  | 'single' (padrão: um produto a partir dos campos abaixo) \| 'json' (lote a partir de variável) |
| `itemsJson` | `string` |  | Modo json [OBRIGATÓRIO no modo json]: "{{variavel}}" com o array de itens ou {items:[...]}; aceita objeto ou texto JSON; máx. 200 itens. No modo single deixe vazio. |
| `matchBy` | `string` |  | Modo single: 'internalcode' (padrão) \| 'id' — como productKey identifica o produto |
| `productKey` | `string` |  | Modo single: código interno ou id (obrigatório em update/remove; em upsert, vazio = criar). Pode-se utilizar variáveis. |
| `productFields` | `object` |  | Modo single: {name\|description\|value\|saleprice\|available\|qty\|brand\|gtin\|mpn\|category\|color\|size\|material\|url\|status\|hiddenfromclients\|measurementunit\|observations\|internalcode: {enabled: 0\|1, content: string}}. Desligado = não envia; ligado e vazio = limpa texto (número/dinheiro vazio é inválido). Dinheiro em reais ("12,90"). |
| `extraFields` | `object` |  | Modo single: campos adicionais do cadastro pela key: {<key>: {enabled: 0\|1, content: string}} (keys em automations_get_system_data ["product_extra_fields"]); ligado e vazio remove o valor |
| `images` | `string` |  | Modo single: URLs das fotos separadas por quebra de linha ou vírgula; vazio = não mexe nas fotos; credencial na URL só por variável (ex.: "https://host/f.jpg#omni-bearer={{token}}") |
| `groups` | `string` |  | Modo single: ids de grupo de produtos separados por vírgula; vazio = não mexe; preenchido = substitui |
| `removeMode` | `string` |  | 'archive' (padrão: status=archived) \| 'unavailable' (available=0) \| 'delete' (EXCLUSÃO DEFINITIVA) |
| `resultVariableName` | `string` |  | Nome (sem chaves) da variável de resultado, padrão 'catalog_result'; também <nome>_error e <nome>_id |

## Exemplos de uso

Fluxos completos que usam os elementos deste grupo. Cada exemplo foi compilado pelo próprio sistema antes de entrar aqui.

### Vitrine em carrossel e consulta de produto por codigo interno

Apresentar a vitrine de produtos e responder preco e estoque de um item quando o cliente informa o codigo interno.

1. **`options`** — oferece ao cliente as opcoes ver vitrine ou consultar produto
2. **`sendProductMessage`** — envia a vitrine com tres produtos em carrossel, com cabecalho, titulo de secao e rodape
3. **`question`** — pede o codigo interno do produto e guarda em codigo_produto
4. **`getProductDetails`** — busca o produto pelo codigo interno (searchType=code) e grava os detalhes em produto
5. **`varCondition`** — usa produto_found para saber se o produto existe antes de responder
6. **`message`** — responde com nome, preco que vale para o item e quantidade disponivel
7. **`terminate`** — encerra cada ramo do fluxo

```
menu: options text="O que voce deseja fazer?" type=0 {
  case ver_vitrine text="Ver os produtos em destaque" {
    vitrine: sendProductMessage headerText="Ofertas da semana" bodyText="Ola {{chat_client_name}}, confira nossos produtos em destaque!" footerText="Toque em um produto para ver mais detalhes" sectionTitle="Destaques" searchType="id" productIds="101,102,103" presentationFormat="carousel"
    depois: message text="Quando escolher, me diga o codigo interno do produto para eu consultar preco e estoque."
    fim1: terminate
  }
  case consultar_produto text="Consultar preco e estoque" {
    pede_codigo: question varName="codigo_produto" text="Informe o codigo interno do produto"
    consulta: getProductDetails searchType="code" searchValue="{{codigo_produto}}" resultVariableName="produto"
    checa: varCondition value="{{produto_found}}" {
      case achou conditionOperator="=" conditionValue="1" {
        responde: message text="{{produto.product_name}}: R$ {{produto.product_value}}. Estoque disponivel: {{produto.product_qty}} unidades."
        fim_ok: terminate
      }
      else {
        nao_achou: message text="Nao encontrei esse codigo no catalogo. Confira o codigo e tente novamente."
        fim_nok: terminate
      }
    }
  }
  else {
    nao_entendi: message text="Nao entendi a opcao. Vou transferir para um atendente."
    fim3: terminate
  }
}
```

> **Resultado:** O cliente ve a vitrine no chat e, informando o codigo, recebe na hora nome, preco e estoque do produto.

### Enviar pedido com Pix e atualizar o status

Montar o pedido a partir do codigo e da quantidade, enviar com pagamento Pix e comunicar o processamento.

1. **`question`** — pergunta o codigo interno do produto desejado
2. **`question`** — pergunta quantas unidades o cliente quer
3. **`sendOrder`** — envia o cartao de pedido com ordem derivada do protocolo, produto por codigo e pagamento Pix (codigo, recebedor e chave)
4. **`updateOrderStatus`** — atualiza a mensagem de pedido para Em processamento (status=processing)
5. **`message`** — avisa que um novo aviso virara quando o pagamento for confirmado
6. **`terminate`** — encerra o fluxo

```
pede_codigo: question varName="codigo_produto" text="Qual o codigo interno do produto que voce quer pedir?"
pede_quantidade: question varName="quantidade" text="Quantas unidades voce deseja?"
envia_pedido: sendOrder orderId="PEDIDO-{{chat_protocol}}" searchType="code" productId="{{codigo_produto}}" quantity="{{quantidade}}" paymentType="pix" pixCode="{{pix_code}}" pixMerchantName="AtenderBem" pixKey="{{pix_key}}" pixKeyType="CNPJ" bodyText="Confira seu pedido e pague com o Pix copia e cola."
em_processamento: updateOrderStatus orderId="PEDIDO-{{chat_protocol}}" status="processing" bodyText="Recebemos seu pedido e ele ja esta em processamento."
avisa: message text="Assim que o pagamento for confirmado, enviaremos a confirmacao de envio."
fim: terminate
```

> **Resultado:** O cliente recebe o cartao de pedido com o Pix, e a mesma mensagem passa a mostrar o pedido em processamento.

### Baixa de estoque ao fechar o pedido da oportunidade

Ao converter, baixar do cadastro os itens vendidos no carrinho da oportunidade e tratar a falta de estoque.

1. **`message`** — avisa que o pedido sera fechado e o estoque atualizado
2. **`decrementProductStock`** — baixa do cadastro os itens do carrinho da oportunidade e grava a lista em baixa_estoque
3. **`varCondition`** — verifica baixa_estoque_shortfall para saber se faltou estoque
4. **`updateOrderStatus`** — no caminho normal, marca a mensagem de pedido como Concluido (status=completed)
5. **`message`** — avisa o cliente do resultado, com ou sem falta de estoque
6. **`terminate`** — encerra cada ramo do fluxo

```
fecha_pedido: message text="Vou fechar o pedido da oportunidade e dar baixa no estoque dos itens vendidos."
baixa_oportunidade: decrementProductStock stockTarget="opportunity" opportunityId="{{opportunity_id}}" setUnavailableAtZero=true resultVariableName="baixa_estoque"
checa_falta: varCondition value="{{baixa_estoque_shortfall}}" {
  case faltou conditionOperator=">" conditionValue="0" {
    avisa_falta: message text="Parte do pedido ficou sem estoque suficiente e sera combinada com o atendente."
    fim1: terminate
  }
  else {
    conclui_pedido: updateOrderStatus orderId="{{order_id}}" status="completed" bodyText="Pedido concluido e estoque dos itens atualizado."
    avisa_ok: message text="Tudo certo! Seu pedido foi concluido e o estoque foi baixado."
    fim2: terminate
  }
}
```

> **Resultado:** O estoque do cadastro cai conforme o que foi vendido, o pedido vira Concluido e a falta de estoque (se houver) e sinalizada.

### Devolucao ao estoque em cancelamento de item avulso

Devolver ao cadastro as unidades canceladas de um produto avulso e atualizar o pedido para Cancelado.

1. **`question`** — pede o codigo interno do produto cancelado
2. **`question`** — pede quantas unidades foram canceladas
3. **`getProductDetails`** — busca o produto pelo codigo interno e grava os detalhes em produto_cancelado
4. **`incrementProductStock`** — devolve ao cadastro as unidades do produto avulso (searchType=code) e reabilita a disponibilidade quando era por estoque zerado
5. **`updateOrderStatus`** — atualiza a mensagem de pedido para Cancelado (status=canceled)
6. **`message`** — confirma ao cliente o cancelamento e o retorno do produto ao catalogo
7. **`terminate`** — encerra o fluxo

```
pede_codigo: question varName="codigo_produto" text="Informe o codigo interno do produto cancelado"
pede_quantidade: question varName="quantidade" text="Quantas unidades foram canceladas?"
consulta_item: getProductDetails searchType="code" searchValue="{{codigo_produto}}" resultVariableName="produto_cancelado"
devolve_estoque: incrementProductStock stockTarget="product" productId="{{codigo_produto}}" searchType="code" quantity="{{quantidade}}" setAvailableWhenRestocked=true resultVariableName="devolucao_estoque"
atualiza_pedido: updateOrderStatus orderId="{{order_id}}" status="canceled" bodyText="Seu pedido foi cancelado e os itens voltaram ao estoque."
avisa_cliente: message text="Cancelamento registrado. {{produto_cancelado.product_name}} voltou a ficar disponivel no catalogo."
fim: terminate
```

> **Resultado:** As unidades canceladas voltam ao estoque do cadastro, o produto pode ficar disponivel de novo e o pedido aparece como Cancelado.

---

# Tickets (mesa de ajuda)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-tickets.html*

**Resumo.** Abrir, classificar, escalar e resolver tickets por fluxo. (14 elementos)

Abrir, classificar, escalar e resolver tickets por fluxo.

| Elemento | O que faz |
|---|---|
| addTicket | Cria um novo ticket no sistema de tickets, com status Aberto. |
| editTicket | Edita os campos de um ticket existente a partir do seu ID. Podem ser alterados o assunto, a prioridade e o sub-motivo, além de adicionar eti |
| searchTicket | Busca tickets no sistema de tickets. A busca pode ser feita por ID ou número do ticket (busca direta), ou por telefone ou e-mail (busca os c |
| resolveTicket | Marca um ticket como resolvido a partir do seu ID. O ticket tem seu status alterado para Resolvido, a data de resolução registrada e o cumpr |
| reopenTicket | Reabre um ticket resolvido a partir do seu ID. O ticket volta ao status Aberto e o prazo de SLA é recalculado com base no tempo que restava |
| assignTicket | Atribui um ticket a um responsável a partir do seu ID. A atribuição pode ser direta para um agente específico (assignType 1) ou por distribu |
| escalateTicket | Escala um ticket para o próximo nível de atendimento a partir do seu ID. O ticket é movido para uma fila ativa do próximo nível de escalonam |
| contactClientTicket | Move um ticket para o status "Aguardando cliente" (3), a partir do ID do ticket. Opcionalmente registra um comentário público no ticket info |
| addCommentTicket | Adiciona um comentário a um ticket, a partir do ID do ticket. O comentário pode ser externo (público, dispara o evento "commented", que pode |
| linkContactTicket | Vincula um contato a um ticket existente, a partir do ID do ticket. O contato pode ser o contato associado ao atendimento atual ou um contat |
| unlinkContactTicket | Remove a vinculação entre um contato e um ticket, a partir do ID do ticket. O contato pode ser o contato associado ao atendimento atual ou u |
| changeStatusTicket | Altera o status de um ticket, a partir do ID do ticket. Aceita apenas os status 1 (Aberto), 2 (Em andamento), 4 (Resolvido) e 6 (Aguardando |
| addTagTicket | Adiciona uma tag previamente cadastrada no sistema a um ticket existente, a partir do ID do ticket e do ID da tag. |
| changeStageTicket | Altera o estágio de um ticket, a partir do ID do ticket e do ID do novo estágio. A transição do estágio atual para o novo precisa estar perm |

### addTicket

Cria um novo ticket no sistema de tickets, com status Aberto.

> A fila do ticket é resolvida automaticamente a partir do motivo (reasonId), percorrendo a cadeia de escalonamento de níveis de atendimento (N1 → N2 → N3...). Se a classificação (classificationId) não for informada, ela é obtida automaticamente a partir do motivo configurado no sistema. Os prazos de SLA são calculados automaticamente conforme o motivo e a fila. Opcionalmente o ticket pode ser vinculado ao contato do atendimento atual e/ou associado ao atendimento (chat) atual, além de receber etiquetas (tags). Se resultVariableName for informado, é criada uma variável com esse nome contendo um objeto com os dados do ticket criado, com as propriedades: ticket_id, ticket_number, ticket_subject, ticket_description, ticket_status, ticket_priority, ticket_channel, ticket_classification, ticket_classification_id, ticket_reason, ticket_sub_reason, ticket_queue_code, ticket_agent_id, ticket_agent_name, ticket_created_at, ticket_sla_deadline, ticket_queue_sla_deadline, ticket_is_sla_met, ticket_first_response_at, ticket_resolved_at, ticket_tracking_url, ticket_contacts, ticket_contacts_count, ticket_supervisors, ticket_supervisors_count, ticket_stage_id, ticket_stage_name, ticket_stage_color, ticket_stage_flow_id, ticket_stage_is_initial e ticket_stage_is_final. Em caso de erro (ex: motivo inválido, sem fila correspondente), o ticket não é criado e o fluxo segue normalmente para o próximo elemento.

**No editor, escolha:** *Criar ticket* **Disponível em:** Todos **Tipo interno:** `111` **Config padrão:** `{"ticket":{"subject":{"content":""},"description":{"content":""},"associateToCurrentContact":{"content":false},"associateToCurrentChat":{"content":false}},"classificationId":"","reasonId":"","resultVariableName":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: addTicket ticket={...} reasonId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ticket` | `AddTicketTicketConfig` | sim | Dados do ticket que será criado |
| `classificationId` | `string` |  | ID da classificação do ticket. Se vazio, a classificação será obtida automaticamente a partir do motivo configurado no sistema. Pode-se utilizar variáveis no conteúdo, exemplo: "{{classification_id}}" |
| `reasonId` | `string` | sim | ID do motivo do ticket. A fila do ticket é resolvida automaticamente a partir do motivo, percorrendo a cadeia de escalonamento de níveis. Se o motivo não resolver uma fila válida, o ticket não será criado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{reason_id}}" |
| `resultVariableName` | `string` |  | Nome da variável que receberá um objeto com os dados do ticket criado. Adicionar somente o nome da variável, sem chaves. Exemplo: "novo_ticket" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |
| `subject` | `{ content: string }` | sim | Assunto do ticket. Pode-se utilizar variáveis no conteúdo, exemplo: "Solicitação de {{chat_client_name}}" |
| `description` | `{ content: string }` |  | Descrição do ticket. Pode-se utilizar variáveis no conteúdo, exemplo: "{{descricao_problema}}" |
| `associateToCurrentContact` | `{ content: boolean }` |  | Se true, o contato do atendimento atual será vinculado ao ticket criado. Só tem efeito se houver um atendimento com contato associado ao fluxo. |
| `associateToCurrentChat` | `{ content: boolean }` |  | Se true, o ticket criado será associado ao atendimento (chat) atual. Só tem efeito se houver um atendimento associado ao fluxo. |

### editTicket

Edita os campos de um ticket existente a partir do seu ID. Podem ser alterados o assunto, a prioridade e o sub-motivo, além de adicionar etiquetas (tags) ao ticket.

> Campos vazios são ignorados e não alteram o ticket. As tags informadas são adicionadas às já existentes, sem remover as anteriores. Se o ticket não for encontrado, nenhuma alteração é feita e o fluxo segue normalmente para o próximo elemento.

**No editor, escolha:** *Editar ticket* **Disponível em:** Todos **Tipo interno:** `112` **Config padrão:** `{"ticketId":"","ticket":{"priority":{"content":""},"subReasonId":{"content":""},"tags":{"content":""}},"nextElementId":""}`

**Como se escreve:** `meu_rotulo: editTicket ticketId="..." ticket={...}`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ticketId` | `string` | sim | ID do ticket que será editado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{ticket_id}}" |
| `ticket` | `EditTicketTicketConfig` | sim | Campos do ticket que serão editados. Campos vazios serão ignorados e não alterarão o ticket. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |
| `content` | `string }` |  | Novo assunto do ticket. Campo opcional (o editor visual ainda não o expõe). Pode-se utilizar variáveis no conteúdo, exemplo: "{{novo_assunto}}". Vazio = não alterar. |
| `priority` | `{ content: string }` |  | Nova prioridade do ticket. 1 - Baixa, 2 - Média, 3 - Alta, 4 - Urgente. Pode-se utilizar variáveis no conteúdo, exemplo: "{{prioridade}}". Vazio = não alterar. |
| `subReasonId` | `{ content: string }` |  | ID do novo sub-motivo do ticket. Pode-se utilizar variáveis no conteúdo, exemplo: "{{sub_reason_id}}". Vazio = não alterar. |

### searchTicket

Busca tickets no sistema de tickets. A busca pode ser feita por ID ou número do ticket (busca direta), ou por telefone ou e-mail (busca os contatos correspondentes e retorna os tickets vinculados a eles).

> Opcionalmente o resultado pode ser filtrado por classificação e os tickets encontrados podem ser associados ao atendimento (chat) atual. As seguintes variáveis são criadas automaticamente: resultVariableName + _list: Lista com os tickets encontrados. Cada item é um objeto com os dados do ticket (ticket_id, ticket_number, ticket_subject, ticket_description, ticket_status, ticket_priority, ticket_classification, ticket_classification_id, ticket_reason, ticket_sub_reason, ticket_queue_code, ticket_agent_id, ticket_agent_name, ticket_tracking_url, ticket_contacts, ticket_supervisors, entre outras). Exemplo de nome final da variável: "tickets_result_list" resultVariableName + _count: Quantidade de tickets encontrados. Exemplo de nome final da variável: "tickets_result_count" Se a configuração da busca for inválida ou nenhum ticket for encontrado, o fluxo segue normalmente para o próximo elemento (com a lista vazia quando aplicável).

**No editor, escolha:** *Buscar ticket* **Disponível em:** Todos **Tipo interno:** `113` **Config padrão:** `{"searchField":"id","searchValue":"","classificationId":"","associateToCurrentChat":false,"resultVariableName":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: searchTicket searchField="id" searchValue="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `searchField` | `"id" \| "number" \| "phone" \| "email"` | sim | Campo que será utilizado para buscar os tickets. "id" e "number" buscam o ticket diretamente; "phone" e "email" buscam os contatos correspondentes e retornam os tickets vinculados a eles. |
| `searchValue` | `string` | sim | Valor que será utilizado na busca. Pode-se utilizar variáveis no conteúdo, exemplo: "{{ticket_id}}" ou "{{chat_client_number}}" |
| `classificationId` | `string` |  | ID de classificação para filtrar os resultados. Se preenchido, somente tickets dessa classificação serão retornados. Não se pode utilizar variáveis. |
| `associateToCurrentChat` | `boolean` |  | Se true, os tickets encontrados serão associados ao atendimento (chat) atual |
| `resultVariableName` | `string` |  | Prefixo das variáveis que receberão o resultado da busca. Adicionar somente o nome da variável, sem chaves. Exemplo: "tickets_result" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### resolveTicket

Marca um ticket como resolvido a partir do seu ID. O ticket tem seu status alterado para Resolvido, a data de resolução registrada e o cumprimento do SLA calculado.

> Opcionalmente um comentário (externo ou interno) pode ser adicionado ao ticket antes da resolução. Se o ticket não for encontrado, nada acontece e o fluxo segue normalmente para o próximo elemento.

**No editor, escolha:** *Resolver ticket* **Disponível em:** Todos **Tipo interno:** `114` **Config padrão:** `{"ticketId":"","comment":"","commentType":0,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: resolveTicket ticketId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ticketId` | `string` | sim | ID do ticket que será resolvido. Pode-se utilizar variáveis no conteúdo, exemplo: "{{ticket_id}}" |
| `comment` | `string` |  | Comentário que será adicionado ao ticket antes de resolvê-lo. Pode ser obrigatório caso a configuração do sistema de tickets exija comentário ao finalizar. Pode-se utilizar variáveis no conteúdo, exemplo: "Resolvido automaticamente: {{motivo}}" |
| `commentType` | `0 \| 1` |  | Tipo do comentário. 0 - Externo (visível para o cliente), 1 - Interno (visível somente para a equipe) |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### reopenTicket

Reabre um ticket resolvido a partir do seu ID. O ticket volta ao status Aberto e o prazo de SLA é recalculado com base no tempo que restava no momento da resolução.

> Opcionalmente um comentário externo com o motivo da reabertura pode ser adicionado ao ticket antes da reabertura. Se o ticket não for encontrado, nada acontece e o fluxo segue normalmente para o próximo elemento.

**No editor, escolha:** *Reabrir ticket* **Disponível em:** Todos **Tipo interno:** `115` **Config padrão:** `{"ticketId":"","comment":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: reopenTicket ticketId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ticketId` | `string` | sim | ID do ticket que será reaberto. Pode-se utilizar variáveis no conteúdo, exemplo: "{{ticket_id}}" |
| `comment` | `string` |  | Comentário externo com o motivo da reabertura, adicionado ao ticket antes de reabri-lo. Pode-se utilizar variáveis no conteúdo, exemplo: "Reaberto a pedido de {{chat_client_name}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### assignTicket

Atribui um ticket a um responsável a partir do seu ID. A atribuição pode ser direta para um agente específico (assignType 1) ou por distribuição automática (assignType 0), que segue o método de distribuição configurado na fila do ticket.

> Se o ticket não for encontrado, ou se o agente informado não existir, nenhuma atribuição é feita e o fluxo segue normalmente para o próximo elemento.

**No editor, escolha:** *Atribuir ticket* **Disponível em:** Todos **Tipo interno:** `116` **Config padrão:** `{"ticketId":"","assignType":0,"userId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: assignTicket ticketId="..." assignType=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ticketId` | `string` | sim | ID do ticket que será atribuído. Pode-se utilizar variáveis no conteúdo, exemplo: "{{ticket_id}}" |
| `assignType` | `0 \| 1` | sim | Tipo de atribuição. 0 - Distribuição automática conforme o método de distribuição configurado na fila do ticket, 1 - Atribuição direta a um agente específico |
| `userId` | `string` |  | ID do agente que receberá o ticket. Só é utilizado caso o assignType seja 1. Se o agente não for encontrado, nenhuma atribuição será feita. Pode-se utilizar variáveis no conteúdo, exemplo: "{{user_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### escalateTicket

Escala um ticket para o próximo nível de atendimento a partir do seu ID. O ticket é movido para uma fila ativa do próximo nível de escalonamento com o mesmo motivo, perde o agente responsável atual, volta ao status Aberto, tem o SLA da fila recalculado e é distribuído automaticamente na nova fila.

> Opcionalmente um comentário externo pode ser adicionado ao ticket antes da escalação. Se não houver próximo nível de escalonamento configurado, se não existir fila ativa no próximo nível para o motivo do ticket, ou se o ticket não for encontrado, nada acontece e o fluxo segue normalmente para o próximo elemento.

**No editor, escolha:** *Escalar ticket* **Disponível em:** Todos **Tipo interno:** `117` **Config padrão:** `{"ticketId":"","comment":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: escalateTicket ticketId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ticketId` | `string` | sim | ID do ticket que será escalado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{ticket_id}}" |
| `comment` | `string` |  | Comentário externo que será adicionado ao ticket antes de escalá-lo. Pode-se utilizar variáveis no conteúdo, exemplo: "Escalado automaticamente para o próximo nível" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### contactClientTicket

Move um ticket para o status "Aguardando cliente" (3), a partir do ID do ticket. Opcionalmente registra um comentário público no ticket informando o que está sendo solicitado ao cliente. Enquanto o ticket permanece aguardando cliente, a contagem de SLA fica pausada (o tempo pausado é descontado quando o ticket sai desse status).

**No editor, escolha:** *Aguardar cliente (ticket)* **Disponível em:** Todos **Tipo interno:** `118` **Config padrão:** `{"ticketId":"","comment":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: contactClientTicket ticketId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ticketId` | `string` | sim | ID do ticket que será movido para "Aguardando cliente". Pode-se utilizar variáveis no conteúdo, exemplo: "{{ticket_id}}" |
| `comment` | `string` |  | Comentário público registrado no ticket ao movê-lo para aguardando cliente, informando ao cliente o que está sendo solicitado. Recomendado preencher; se vazio, apenas o status é alterado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{mensagem}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### addCommentTicket

Adiciona um comentário a um ticket, a partir do ID do ticket. O comentário pode ser externo (público, dispara o evento "commented", que pode acionar automações) ou interno (visível somente para a equipe, não dispara eventos).

**No editor, escolha:** *Adicionar comentário ao ticket* **Disponível em:** Todos **Tipo interno:** `119` **Config padrão:** `{"ticketId":"","content":"","type":0,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: addCommentTicket ticketId="..." content="..." type=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ticketId` | `string` | sim | ID do ticket que receberá o comentário. Pode-se utilizar variáveis no conteúdo, exemplo: "{{ticket_id}}" |
| `content` | `string` | sim | Conteúdo do comentário. Pode-se utilizar variáveis no conteúdo, exemplo: "{{comentario}}" |
| `type` | `0 \| 1` | sim | Tipo do comentário. 0 - Externo (público, dispara o evento "commented" para automações), 1 - Interno (visível somente para a equipe). Não se pode utilizar variáveis. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### linkContactTicket

Vincula um contato a um ticket existente, a partir do ID do ticket. O contato pode ser o contato associado ao atendimento atual ou um contato específico informado por ID.

**No editor, escolha:** *Vincular contato ao ticket* **Disponível em:** Todos **Tipo interno:** `120` **Config padrão:** `{"ticketId":"","associateToCurrentContact":true,"contactId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: linkContactTicket ticketId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ticketId` | `string` | sim | ID do ticket ao qual o contato será vinculado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{ticket_id}}" |
| `associateToCurrentContact` | `boolean` |  | Se true, vincula o contato associado ao atendimento (chat) atual, ignorando o campo contactId. |
| `contactId` | `string` |  | ID do contato que será vinculado ao ticket. Obrigatório quando associateToCurrentContact for false. Pode-se utilizar variáveis no conteúdo, exemplo: "{{contact_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### unlinkContactTicket

Remove a vinculação entre um contato e um ticket, a partir do ID do ticket. O contato pode ser o contato associado ao atendimento atual ou um contato específico informado por ID.

**No editor, escolha:** *Desvincular contato do ticket* **Disponível em:** Todos **Tipo interno:** `121` **Config padrão:** `{"ticketId":"","associateToCurrentContact":false,"contactId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: unlinkContactTicket ticketId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ticketId` | `string` | sim | ID do ticket do qual o contato será desvinculado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{ticket_id}}" |
| `associateToCurrentContact` | `boolean` |  | Se true, desvincula o contato associado ao atendimento (chat) atual, ignorando o campo contactId. |
| `contactId` | `string` |  | ID do contato que será desvinculado do ticket. Obrigatório quando associateToCurrentContact for false. Pode-se utilizar variáveis no conteúdo, exemplo: "{{contact_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### changeStatusTicket

Altera o status de um ticket, a partir do ID do ticket. Aceita apenas os status 1 (Aberto), 2 (Em andamento), 4 (Resolvido) e 6 (Aguardando recurso); outros valores são ignorados. Para mover o ticket para "Aguardando cliente" (status 3) deve-se utilizar o elemento contactClientTicket, que registra comentário. A alteração dispara o evento "statusChanged", que pode acionar automações.

**No editor, escolha:** *Alterar status do ticket* **Disponível em:** Todos **Tipo interno:** `122` **Config padrão:** `{"ticketId":"","newStatus":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: changeStatusTicket ticketId="..." newStatus="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ticketId` | `string` | sim | ID do ticket que terá o status alterado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{ticket_id}}" |
| `newStatus` | `string` | sim | Novo status do ticket. Valores aceitos: "1" (Aberto), "2" (Em andamento), "4" (Resolvido) ou "6" (Aguardando recurso); outros valores são ignorados. Para "Aguardando cliente" (3) utilize o elemento contactClientTicket. Pode-se utilizar variáveis no conteúdo, exemplo: "{{novo_status}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### addTagTicket

Adiciona uma tag previamente cadastrada no sistema a um ticket existente, a partir do ID do ticket e do ID da tag.

**No editor, escolha:** *Adicionar tag ao ticket* **Disponível em:** Todos **Tipo interno:** `123` **Config padrão:** `{"ticketId":"","tagId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: addTagTicket ticketId="..." tagId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ticketId` | `string` | sim | ID do ticket que receberá a tag. Pode-se utilizar variáveis no conteúdo, exemplo: "{{ticket_id}}" |
| `tagId` | `string` | sim | ID da tag, previamente cadastrada no sistema, que será adicionada ao ticket. Pode-se utilizar variáveis no conteúdo, exemplo: "{{tag_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### changeStageTicket

Altera o estágio de um ticket, a partir do ID do ticket e do ID do novo estágio. A transição do estágio atual para o novo precisa estar permitida no fluxo de estágios configurado no sistema; caso contrário a alteração falha e o fluxo apenas segue para o próximo elemento. A alteração dispara o evento "stageChanged" (ou "stageFinal", quando o novo estágio é final), que pode acionar automações.

**No editor, escolha:** *Alterar estágio do ticket* **Disponível em:** Todos **Tipo interno:** `124` **Config padrão:** `{"ticketId":"","newStageId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: changeStageTicket ticketId="..." newStageId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `ticketId` | `string` | sim | ID do ticket que terá o estágio alterado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{ticket_id}}" |
| `newStageId` | `string` | sim | ID do novo estágio do ticket. O ID pode ser encontrado na tela de configuração de estágios. A transição do estágio atual para o novo deve ser permitida no fluxo de estágios. Pode-se utilizar variáveis no conteúdo, exemplo: "{{stage_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

## Exemplos de uso

Fluxos completos que usam os elementos deste grupo. Cada exemplo foi compilado pelo próprio sistema antes de entrar aqui.

### Abertura automatica de ticket pelo chat com vinculo do contato

Registrar um ticket a partir da conversa, vincular o contato do atendimento e distribuir automaticamente.

1. **`message`** — da boas-vindas ao cliente pelo nome do atendimento
2. **`question`** — pergunta o que esta acontecendo e guarda o relato em descricao_problema
3. **`addTicket`** — cria o ticket com assunto e descricao, vincula ao contato e ao atendimento atuais e devolve o objeto em ticket_novo
4. **`linkContactTicket`** — confirma o vinculo do contato do atendimento ao ticket criado
5. **`addTagTicket`** — marca o ticket com a etiqueta de origem (atendimento no chat)
6. **`assignTicket`** — distribui o ticket pela regra automatica da fila (assignType=0)
7. **`message`** — informa ao cliente o numero do ticket aberto
8. **`terminate`** — encerra a cadeia do fluxo

```
boas_vindas: message text="Ola {{chat_client_name}}! Vou registrar seu atendimento."
pergunta: question varName="descricao_problema" text="Descreva rapidamente o que esta acontecendo"
abre_ticket: addTicket ticket.subject.content="Solicitacao de {{chat_client_name}}" ticket.description.content="{{descricao_problema}}" ticket.associateToCurrentContact.content=true ticket.associateToCurrentChat.content=true reasonId="{{reason_id}}" resultVariableName="ticket_novo"
vincula: linkContactTicket ticketId="{{ticket_novo.ticket_id}}" associateToCurrentContact=true
etiqueta: addTagTicket ticketId="{{ticket_novo.ticket_id}}" tagId="12"
distribui: assignTicket ticketId="{{ticket_novo.ticket_id}}" assignType=0
confirma: message text="Pronto! Seu ticket {{ticket_novo.ticket_number}} foi aberto e ja esta na fila de atendimento."
fim: terminate
```

> **Resultado:** O cliente sai do chat com um numero de ticket e a equipe recebe o ticket na fila correta, ligado ao contato.

### Escalonamento por SLA com prioridade, status e comentario interno

Buscar o ticket do atendimento; se existir e houver risco de estouro de SLA, prioriza, comenta internamente e escala; se nao existir, abre um.

1. **`searchTicket`** — busca o ticket pelo numero do protocolo do atendimento e grava a lista e a contagem em ticket_buscado
2. **`varCondition`** — decide pelos ramos conforme a quantidade de tickets encontrados (ticket_buscado_count)
3. **`editTicket`** — sobe a prioridade para 4 (Urgente) e adiciona as etiquetas do caso
4. **`changeStatusTicket`** — move o ticket para Em andamento (newStatus=2)
5. **`addCommentTicket`** — registra um comentario interno (type=1) explicando o escalonamento
6. **`escalateTicket`** — escala o ticket ao proximo nivel com o mesmo motivo, recalculando o SLA da nova fila
7. **`assignTicket`** — no ramo alternativo, distribui o ticket novo pela regra da fila
8. **`message`** — avisa o cliente do encaminhamento e o numero do ticket
9. **`terminate`** — encerra cada ramo do fluxo

```
busca_ticket: searchTicket searchField="number" searchValue="{{chat_protocol}}" associateToCurrentChat=true resultVariableName="ticket_buscado"
checa: varCondition value="{{ticket_buscado_count}}" {
  case existe conditionOperator=">" conditionValue="0" {
    prioriza: editTicket ticketId="{{ticket_buscado_list[0].ticket_id}}" ticket.priority.content="4" ticket.tags.content="12,15"
    em_andamento: changeStatusTicket ticketId="{{ticket_buscado_list[0].ticket_id}}" newStatus="2"
    nota_interna: addCommentTicket ticketId="{{ticket_buscado_list[0].ticket_id}}" content="Ticket escalado automaticamente pelo fluxo de acompanhamento de SLA." type=1
    escalona: escalateTicket ticketId="{{ticket_buscado_list[0].ticket_id}}" comment="Encaminhado ao proximo nivel por risco de estouro de SLA."
    avisa: message text="Seu ticket {{ticket_buscado_list[0].ticket_number}} foi encaminhado ao proximo nivel de atendimento."
    fim1: terminate
  }
  else {
    cria: addTicket ticket.subject.content="Atendimento sem ticket associado" ticket.description.content="Abertura automatica pelo fluxo de SLA do protocolo {{chat_protocol}}." ticket.associateToCurrentContact.content=true reasonId="{{reason_id}}" resultVariableName="ticket_novo"
    distribui: assignTicket ticketId="{{ticket_novo.ticket_id}}" assignType=0
    sem_ticket: message text="Nao localizei um ticket para este protocolo, entao abri um novo: {{ticket_novo.ticket_number}}."
    fim2: terminate
  }
}
```

> **Resultado:** Tickets em risco de SLA sobem de nivel automaticamente; quando nao ha ticket para o protocolo, um novo e aberto e distribuido.

### Resolucao com comentario externo disparando evento

Resolve o ticket do contato com um comentario publico que dispara o evento commented para outras automacoes.

1. **`searchTicket`** — busca tickets pelo telefone do contato e grava a lista e a contagem em tickets_contato
2. **`varCondition`** — ramifica conforme existirem tickets vinculados ao contato (tickets_contato_count)
3. **`addCommentTicket`** — adiciona um comentario externo (type=0), que dispara o evento commented
4. **`resolveTicket`** — marca o ticket como Resolvido com comentario externo (commentType=0), registrando data e SLA
5. **`message`** — confirma ao cliente que o ticket foi resolvido
6. **`terminate`** — encerra o fluxo

```
busca_contato: searchTicket searchField="phone" searchValue="{{contact_number}}" associateToCurrentChat=true resultVariableName="tickets_contato"
trata: varCondition value="{{tickets_contato_count}}" {
  case tem_ticket conditionOperator=">" conditionValue="0" {
    comenta: addCommentTicket ticketId="{{tickets_contato_list[0].ticket_id}}" content="Atualizacao registrada pelo atendimento no chat." type=0
    resolve: resolveTicket ticketId="{{tickets_contato_list[0].ticket_id}}" comment="Problema resolvido durante o atendimento. Obrigado pelo contato!" commentType=0
    avisa: message text="Seu ticket {{tickets_contato_list[0].ticket_number}} foi marcado como resolvido."
    fim1: terminate
  }
  else {
    nada: message text="Nao encontrei tickets vinculados ao seu contato."
    fim2: terminate
  }
}
```

> **Resultado:** O ticket fica Resolvido com o comentario publico registrado, e o evento commented pode acionar a automacao configurada.

### Aguardar cliente, reabrir e corrigir vinculo do ticket

Pergunta algo ao cliente (SLA pausado), reabre o ticket quando ele responde, corrige estagio/status e ajusta o vinculo do contato.

1. **`contactClientTicket`** — move o ticket para Aguardando cliente (status 3) com comentario publico, pausando o SLA
2. **`reopenTicket`** — reabre o ticket resolvido, recalculando o prazo com o tempo que restava
3. **`changeStageTicket`** — move o ticket para o estagio informado em stage_id (dispara stageChanged)
4. **`changeStatusTicket`** — coloca o ticket de volta em Em andamento (newStatus=2)
5. **`unlinkContactTicket`** — remove o vinculo do contato atual quando ele estava incorreto
6. **`message`** — avisa o cliente que o ticket voltou a andar
7. **`terminate`** — encerra o fluxo

```
abre_espera: contactClientTicket ticketId="{{ticket_id}}" comment="Precisamos de uma foto do comprovante para dar sequencia."
avisa_cliente: message text="Seu ticket ficou aguardando retorno do cliente. Envie o comprovante por aqui."
reabre: reopenTicket ticketId="{{ticket_id}}" comment="Cliente retornou com a informacao solicitada."
volta_estagio: changeStageTicket ticketId="{{ticket_id}}" newStageId="{{stage_id}}"
volta_status: changeStatusTicket ticketId="{{ticket_id}}" newStatus="2"
corrige_vinculo: unlinkContactTicket ticketId="{{ticket_id}}" associateToCurrentContact=true
resumo: message text="Seu ticket voltou para atendimento e esta em andamento de novo."
fim: terminate
```

> **Resultado:** O ticket sai de aguardando cliente, volta a Em andamento no estagio correto e sem vinculo indevido de contato.

---

# IA e assistentes

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-ia-assistentes.html*

**Resumo.** Entregar o atendimento à IA, processar arquivos, gerar áudio e documentos. (13 elementos)

Entregar o atendimento à IA, processar arquivos, gerar áudio e documentos.

| Elemento | O que faz |
|---|---|
| aiAssistant | Entrega o controle do atendimento para o assistente de IA. |
| aiAssistantSingleRequest | Envia uma solicitação única direta a um assistente virtual por IA e aguarda a resposta. Diferente do aiAssistant, esse elemento não guarda c |
| aiAddContextToAssistant | Esse elemento adiciona informação ao contexto do assistente de IA. |
| aiProvokeAssistant | Esse elemento adiciona um contexto ao assistente de IA associado ao atendimento e dispara o processamento do assistente, fazendo-o reagir at |
| aiProcessFile | Processa um arquivo ou uma informação de texto utilizando uma Inteligência Artificial (LLM, como gpt4o ou similar). |
| aiStopAssistant | Interrompe a execução do assistente de IA, mesmo que esse não tenha concluído o atendimento nem solicitado o encerramento ou transferência. |
| aiStopMessage | Interrompe o envio de uma mensagem gerada pelo assistente de IA. |
| aiDefineAssistantResult | Define o resultado de um atendimento por assistente virtual por IA (sucesso ou falha), para fins de estatística. Sem assistantId, aplica ao |
| aiTts | Converte um texto em um arquivo de áudio utilizando um modelo de Inteligência Artificial (TTS) da OpenAI, do Google ou da OpenRouter. |
| generateDocumentFromTemplate | Gera um documento a partir de um modelo pré cadastrado no sistema. O modelo é um documento com variáveis posicionadas ao longo do conteúdo, |
| pmScreenshot | Envia um comando para o aplicativo desktop do usuário alvo capturar uma screenshot da tela. Elemento do módulo de monitoramento de produtivi |
| pmVideoCapture | Envia um comando para o aplicativo desktop do usuário alvo gravar um vídeo da tela, com a duração configurada. Elemento do módulo de monitor |
| aiDecision | Classifica um texto com um MODELO DE DECISÃO (Jev, da TypeSafe, ou Microsoft Decision-1, pelo OpenRouter). Esses modelos não geram texto: re |

### aiAssistant

Entrega o controle do atendimento para o assistente de IA.

> O assistente de IA é um sistema de inteligência artificial, que pode realizar diversas operações, como responder perguntas, realizar buscas, executar automações no sistema, entre outros. O fluxo permanecerá pausado até que o assistente de IA finalize o atendimento ou solicite a transferência. O assistente de IA pode ser configurado para transferir o atendimento para um agente humano em caso de dúvidas ou solicitação do cliente. Caso o assistente de IA transfira o atendimento para um agente humano, o fluxo será retomado. A variável assistant_transfer_reason conterá o motivo da transferência.

**No editor, escolha:** *Assistente de IA* **Disponível em:** Todos **Tipo interno:** `77` **Config padrão:** `{"assistantId":"","nextElementId":"","transferNextElementId":""}`

**Como se escreve:** `meu_rotulo: aiAssistant assistantId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo); transferNextElementId → o bloco `{ transfer -> destino }`

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `assistantId` | `string` | sim | ID do assistente de IA que será utilizado para o atendimento. Pode-se utilizar variáveis no conteúdo, exemplo: "{{assistant_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado caso o assistente solicite que o atendimento seja encerrado |

### aiAssistantSingleRequest

Envia uma solicitação única direta a um assistente virtual por IA e aguarda a resposta. Diferente do aiAssistant, esse elemento não guarda contexto e não mantém uma conversa. É útil para operações pontuais onde se deseja obter uma resposta do assistente para uma mensagem específica ou para interações entre diferentes assistentes.

**No editor, escolha:** *Solicitação única ao assistente* **Disponível em:** Todos **Tipo interno:** `92` **Config padrão:** `{"assistantId":"","message":"","resultVariableName":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: aiAssistantSingleRequest assistantId="..." message="..." resultVariableName="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `assistantId` | `string` | sim | ID do assistente de IA que será utilizado para processar a solicitação. Pode-se utilizar variáveis no conteúdo, exemplo: "{{assistant_id}}" |
| `message` | `string` | sim | Mensagem que será enviada ao assistente. Pode-se utilizar variáveis no conteúdo, exemplo: "{{user_message}}" |
| `resultVariableName` | `string` | sim | Nome da variável que receberá a resposta do assistente. Adicionar somente o nome da variável, sem chaves. Exemplo: "assistant_response" |

### aiAddContextToAssistant

Esse elemento adiciona informação ao contexto do assistente de IA.

> Pode ser utilizado para informar ao assistente de IA informações importantes sobre o atendimento, como por exemplo, o ID de uma oportunidade, o ID de um cliente, ou qualquer outra informação relevante. Também pode ser utilizado para informar ao assistente sobre o retorno de uma operação realizada no fluxo, como por exemplo, o resultado de uma busca, o resultado de uma operação de banco de dados, requisições HTTP ou qualquer outro resultado relevante. Será tipicamente utilizado para retornar para o assistente o resultado de uma operação quando este solicitar a execução de uma automação, sendo usado no final dessa automação para retornar o resultado ao contexto do assistente. Exemplo: O assistente executa uma automação que realiza uma requisição HTTP a um serviço interno que informa se o cliente possui débito em aberto, o resultado dessa requisição é informado ao assistente para que ele possa tomar decisões baseadas nesse resultado. Esse elemento só terá efeito se for usado em uma automação sendo executada por um assistente. Caso seja utilizado em um fluxo normal, será ignorado.

**No editor, escolha:** *Adicionar contexto ao assistente de IA* **Disponível em:** Todos **Tipo interno:** `78` **Config padrão:** `{"context":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: aiAddContextToAssistant context="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `context` | `string` | sim | Contexto que será adicionado ao assistente de IA. Pode-se utilizar variáveis no conteúdo, exemplo: "{{request_result}}" |

### aiProvokeAssistant

Esse elemento adiciona um contexto ao assistente de IA associado ao atendimento e dispara o processamento do assistente, fazendo-o reagir ativamente, do mesmo modo que reagiria a uma nova mensagem do cliente.

> Diferente do elemento aiAddContextToAssistant, que apenas alimenta o contexto e é tipicamente utilizado dentro de automações chamadas pelo próprio assistente, o aiProvokeAssistant é projetado para ser usado em automações externas (capturas de webhook, gatilhos de evento, automações agendadas) que precisam fazer o assistente enviar ativamente uma mensagem ao cliente em resposta a um evento ocorrido fora da conversa. Exemplos de uso: - O assistente envia um link de pagamento, o cliente paga e um webhook executa essa automação que informa ao assistente "Pagamento confirmado" e o provoca a enviar a próxima mensagem; - Um sistema externo confirma um agendamento e a automação informa ao assistente para dar sequência ao atendimento; - Uma alteração de status de oportunidade dispara a automação que informa o assistente sobre a mudança. Esse elemento só funciona quando a automação está associada a um atendimento e esse atendimento possui um assistente de IA ativo (vinculado por uma URA com o elemento aiAssistant). Caso contrário, é ignorado. A execução do assistente é assíncrona: a automação prossegue imediatamente após disparar a provocação.

**No editor, escolha:** *Provocar assistente de IA* **Disponível em:** Todos **Tipo interno:** `125` **Config padrão:** `{"context":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: aiProvokeAssistant context="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `context` | `string` | sim | Contexto que será adicionado ao assistente de IA antes de provocar sua reação. Pode-se utilizar variáveis no conteúdo, exemplo: "Pagamento da oportunidade {{opportunity_id}} confirmado em {{general_now_date}}" |

### aiProcessFile

Processa um arquivo ou uma informação de texto utilizando uma Inteligência Artificial (LLM, como gpt4o ou similar).

> Pode-se ou não anexar um arquivo como parte do processamento.

**No editor, escolha:** *Processar arquivo por IA* **Disponível em:** Todos **Tipo interno:** `79` **Config padrão:** `{"model":0,"fileId":"","instruction":"","includeAllMessages":false,"resultVariableName":"","disableSecurity":false,"outputAsJson":false,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: aiProcessFile model=0 instruction="..." resultVariableName="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `model` | `AiModels` | sim | Modelo de IA que será utilizado para processar o arquivo ou texto |
| `fileId` | `string` |  | ID do arquivo que será processado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{file_id}}". Não é obrigatório que haja um arquivo. |
| `instruction` | `string` | sim | Instrução que está sendo enviada para a IA. Pode-se utilizar variáveis no conteúdo, exemplo: "{{instruction}}" |
| `includeAllMessages` | `boolean` |  | Indica se todas as mensagens do atendimento devem ser enviadas para a IA junto com a instrução. Caso seja false, somente a instrução será enviada, junto com o arquivo, se este existir. |
| `resultVariableName` | `string` | sim | Nome da variável que receberá o resultado do processamento. Adicionar somente o nome da variável, sem chaves. Exemplo: "ai_result" |
| `disableSecurity` | `boolean` |  | Se true, desabilita a segurança do modelo de IA. Pode ser utilizado para modelos que necessitam de permissões especiais. |
| `outputAsJson` | `boolean` |  | Se true, o resultado será retornado como um objeto JSON. Caso contrário, será retornado como texto. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### aiStopAssistant

Interrompe a execução do assistente de IA, mesmo que esse não tenha concluído o atendimento nem solicitado o encerramento ou transferência.

> Esse elemento só pode ser utilizado em automações executadas por assistentes de IA. Caso esse elemento seja utilizado, o fluxo original que atribuiu o atendimento ao assistente continuará a execução normalmente, saindo como se o atendimento tivesse sido transferido pelo assitente. Neste caso, a variável assistant_transfer_reason conterá "execution_stopped".

**No editor, escolha:** *Parar assistente de IA* **Disponível em:** Todos **Tipo interno:** `80` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: aiStopAssistant`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### aiStopMessage

Interrompe o envio de uma mensagem gerada pelo assistente de IA.

> Esse elemento só tem efeito em automações sendo executadas pela etapa de pós processamento de uma mensagem gerada por um assistente de IA. Ela é útil caso por algum motivo não se deseja permitir o envio da mensagem original gerada por assistente. Um exemplo de uso é caso se vá converter as respostas do assistente, geradas como texto, em áudio, enviando o áudio e impedindo o envio da mensagem original em texto.

**No editor, escolha:** *Parar mensagem do assistente de IA* **Disponível em:** Todos **Tipo interno:** `81` **Config padrão:** `{"nextElementId":""}`

**Como se escreve:** `meu_rotulo: aiStopMessage`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### aiDefineAssistantResult

Define o resultado de um atendimento por assistente virtual por IA (sucesso ou falha), para fins de estatística. Sem assistantId, aplica ao assistente que está no controle do atendimento naquele instante — o que só acontece dentro de uma automação do próprio assistente. Com assistantId, aplica ao vínculo entre aquele assistente e este atendimento mesmo que o assistente já tenha saído, o que permite usar o elemento na URA (inclusive telefônica) depois da saída do assistente para decidir sucesso/falha por lógica do fluxo, em vez das saídas fixas configuradas no assistente. Exige que o assistente indicado tenha realmente atendido este chat/chamada; somente o primeiro resultado aplicado é considerado.

**No editor, escolha:** *Definir resultado do assistente* **Disponível em:** Todos **Tipo interno:** `94` **Config padrão:** `{"result":1,"nextElementId":"","assistantId":"","assistantChooseType":0}`

**Como se escreve:** `meu_rotulo: aiDefineAssistantResult result=1`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `result` | `number` | sim | Resultado do atendimento. 1 = Sucesso, 2 = Falha |

### aiTts

Converte um texto em um arquivo de áudio utilizando um modelo de Inteligência Artificial (TTS) da OpenAI, do Google ou da OpenRouter.

> O provedor é escolhido no campo provider. Vazio ou ausente = OpenAI — é o que todo elemento criado antes da expansão multi-provedor tem, e elementos legados continuam gerando normalmente sem o campo. Cada provedor exige a respectiva chave de IA configurada na instância (OpenAI, Google AI Studio ou OpenRouter) e o recurso de IA Premium habilitado. Na falta da chave do provedor escolhido, o elemento executa sem gerar áudio, registra na depuração e o fluxo segue. Modelos por provedor (a voz informada deve pertencer ao modelo escolhido): - OpenAI: tts-1, tts-1-hd e gpt-4o-mini-tts. Vozes alloy, ash, coral, echo, fable, onyx, nova, sage e shimmer; o gpt-4o-mini-tts acrescenta ballad, verse, marin e cedar, e é o único modelo que aceita o campo instructions (estilo da fala: tom, emoção, entoação). - Google: gemini-3.8-flash-tts e gemini-3.8-flash-lite-tts, com as 30 vozes prebuilt da família Gemini (de Zephyr a Sulafat). - OpenRouter: minimax/speech-2.8-turbo (vozes English_*) e deepgram/aura-2 (vozes aura-2-{nome}-{idioma}; idiomas en, es, de, fr, nl, it e ja). Nenhum dos dois tem voz em português: para texto em pt-BR, prefira OpenAI ou Google. speed (0.25 a 4.0) só tem efeito nos modelos da OpenAI; Google e OpenRouter não possuem controle de velocidade e o valor é ignorado. Formato do arquivo (codec): Opus para envio em filas de WhatsApp e Telegram; MP3 para Instagram (IG), Facebook e WebChat. Os três provedores entregam os três formatos — quando o formato não é nativo do provedor (Google gera WAV e OpenRouter gera MP3), o sistema converte automaticamente. O ID do arquivo gerado vai para a variável de resultVariableName. O fluxo segue sempre para nextElementId, mesmo quando a geração falha — o elemento não interrompe o fluxo.

**No editor, escolha:** *Gerar áudio com IA* **Disponível em:** Todos **Tipo interno:** `82` **Config padrão:** `{"text":"","model":"tts-1","voice":"alloy","codec":"opus","speed":1,"resultVariableName":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: aiTts text="..." model="tts-1" voice="alloy" codec="opus"`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `text` | `string` | sim | Texto que será convertido em áudio. Pode-se utilizar variáveis no conteúdo, exemplo: "{{tts_text}}" |
| `model` | `'tts-1' \| 'tts-1-hd' \| 'gpt-4o-mini-tts' \| 'gemini-3.8-flash-tts' \| 'gemini-3.8-flash-lite-tts' \| 'minimax/speech-2.8-turbo' \| 'deepgram/aura-2'` | sim | Modelo de TTS que será utilizado para a conversão do texto em áudio. Deve pertencer ao provedor escolhido em provider (provider vazio/ausente = modelos OpenAI: tts-1, tts-1-hd e gpt-4o-mini-tts). |
| `voice` | `'alloy' \| 'ash' \| 'coral' \| 'echo' \| 'fable' \| 'onyx' \| 'nova' \| 'sage' \| 'shimmer' \| 'ballad' \| 'verse' \| 'marin' \| 'cedar' \| 'Zephyr' \| 'Puck' \| 'Charon' \| 'Kore' \| 'Fenrir' \| 'Leda' \| 'Orus' \| 'Aoede' \| 'Callirrhoe' \| 'Autonoe' \| 'Enceladus' \| 'Iapetus' \| 'Umbriel' \| 'Algieba' \| 'Despina' \| 'Erinome' \| 'Algenib' \| 'Rasalgethi' \| 'Laomedeia' \| 'Achernar' \| 'Alnilam' \| 'Schedar' \| 'Gacrux' \| 'Pulcherrima' \| 'Achird' \| 'Zubenelgenubi' \| 'Vindemiatrix' \| 'Sadachbia' \| 'Sadaltager' \| 'Sulafat' \| 'English_expressive_narrator' \| 'English_radiant_girl' \| 'English_magnetic_voiced_man' \| 'English_compelling_lady1' \| 'English_Aussie_Bloke' \| 'English_captivating_female1' \| 'English_Upbeat_Woman' \| 'English_Trustworth_Man' \| 'English_CalmWoman' \| 'English_UpsetGirl' \| 'English_Gentle-voiced_man' \| 'English_Whispering_girl' \| 'English_Diligent_Man' \| 'English_Graceful_Lady' \| 'English_ReservedYoungMan' \| 'English_PlayfulGirl' \| 'English_ManWithDeepVoice' \| 'English_MaturePartner' \| 'English_FriendlyPerson' \| 'English_MatureBoss' \| 'English_Debator' \| 'English_LovelyGirl' \| 'English_Steadymentor' \| 'English_Deep-VoicedGentleman' \| 'English_Wiselady' \| 'English_CaptivatingStoryteller' \| 'English_DecentYoungMan' \| 'English_SentimentalLady' \| 'English_ImposingManner' \| 'English_SadTeen' \| 'English_PassionateWarrior' \| 'English_WiseScholar' \| 'English_Soft-spokenGirl' \| 'English_SereneWoman' \| 'English_ConfidentWoman' \| 'English_PatientMan' \| 'English_Comedian' \| 'English_BossyLeader' \| 'English_Strong-WilledBoy' \| 'English_StressedLady' \| 'English_AssertiveQueen' \| 'English_AnimeCharacter' \| 'English_Jovialman' \| 'English_WhimsicalGirl' \| 'English_Kind-heartedGirl' \| 'aura-2-thalia-en' \| 'aura-2-agathe-fr' \| 'aura-2-agustina-es' \| 'aura-2-alvaro-es' \| 'aura-2-ama-ja' \| 'aura-2-amalthea-en' \| 'aura-2-andromeda-en' \| 'aura-2-antonia-es' \| 'aura-2-apollo-en' \| 'aura-2-aquila-es' \| 'aura-2-arcas-en' \| 'aura-2-aries-en' \| 'aura-2-asteria-en' \| 'aura-2-athena-en' \| 'aura-2-atlas-en' \| 'aura-2-aurelia-de' \| 'aura-2-aurora-en' \| 'aura-2-beatrix-nl' \| 'aura-2-callista-en' \| 'aura-2-carina-es' \| 'aura-2-celeste-es' \| 'aura-2-cesare-it' \| 'aura-2-cinzia-it' \| 'aura-2-cora-en' \| 'aura-2-cordelia-en' \| 'aura-2-cornelia-nl' \| 'aura-2-daphne-nl' \| 'aura-2-delia-en' \| 'aura-2-demetra-it' \| 'aura-2-diana-es' \| 'aura-2-dionisio-it' \| 'aura-2-draco-en' \| 'aura-2-ebisu-ja' \| 'aura-2-elara-de' \| 'aura-2-electra-en' \| 'aura-2-elio-it' \| 'aura-2-estrella-es' \| 'aura-2-fabian-de' \| 'aura-2-flavio-it' \| 'aura-2-fujin-ja' \| 'aura-2-gloria-es' \| 'aura-2-harmonia-en' \| 'aura-2-hector-fr' \| 'aura-2-helena-en' \| 'aura-2-hera-en' \| 'aura-2-hermes-en' \| 'aura-2-hestia-nl' \| 'aura-2-hyperion-en' \| 'aura-2-iris-en' \| 'aura-2-izanami-ja' \| 'aura-2-janus-en' \| 'aura-2-javier-es' \| 'aura-2-julius-de' \| 'aura-2-kara-de' \| 'aura-2-lara-de' \| 'aura-2-lars-nl' \| 'aura-2-leda-nl' \| 'aura-2-livia-it' \| 'aura-2-luciano-es' \| 'aura-2-luna-en' \| 'aura-2-maia-it' \| 'aura-2-mars-en' \| 'aura-2-melia-it' \| 'aura-2-minerva-en' \| 'aura-2-neptune-en' \| 'aura-2-nestor-es' \| 'aura-2-odysseus-en' \| 'aura-2-olivia-es' \| 'aura-2-ophelia-en' \| 'aura-2-orion-en' \| 'aura-2-orpheus-en' \| 'aura-2-pandora-en' \| 'aura-2-phoebe-en' \| 'aura-2-pluto-en' \| 'aura-2-rhea-nl' \| 'aura-2-roman-nl' \| 'aura-2-sander-nl' \| 'aura-2-saturn-en' \| 'aura-2-selena-es' \| 'aura-2-selene-en' \| 'aura-2-silvia-es' \| 'aura-2-sirio-es' \| 'aura-2-theia-en' \| 'aura-2-uzume-ja' \| 'aura-2-valerio-es' \| 'aura-2-vesta-en' \| 'aura-2-viktoria-de' \| 'aura-2-zeus-en'` | sim | Voz que será utilizada para a conversão do texto em áudio. Deve ser uma voz do catálogo do MODELO escolhido: OpenAI tts-1/tts-1-hd e vozes alloy/ash/coral/echo/fable/onyx/nova/sage/shimmer (o gpt-4o-mini-tts acrescenta ballad/verse/marin/cedar); Google e OpenRouter têm catálogos próprios. |
| `codec` | `'mp3' \| 'opus' \| 'wav'` | sim | Formato do arquivo de áudio gerado. Utilizar Opus para enviar áudios para o Whatsapp e Telegram e MP3 para enviar áudios para filas Instagram (IG), Facebook, WebChat. Válido nos três provedores: quando o formato não é nativo do provedor (Google gera WAV; OpenRouter gera MP3), o sistema converte automaticamente. |
| `speed` | `number` |  | Velocidade da fala. Valores entre 0.25 e 4.0. 1.0 é a velocidade padrão. Não permite variáveis. Aplicado SOMENTE pelos modelos da OpenAI; Google e OpenRouter não possuem controle de velocidade e ignoram o valor. |
| `resultVariableName` | `string` | sim | Nome da variável que receberá o ID do arquivo de áudio gerado. Adicionar somente o nome da variável, sem chaves. Exemplo: "tts_audio" |

### generateDocumentFromTemplate

Gera um documento a partir de um modelo pré cadastrado no sistema. O modelo é um documento com variáveis posicionadas ao longo do conteúdo, que serão substituídas pelas variáveis do fluxo formando o documento final. O ID do arquivo gerado é salvo em uma variável e pode ser utilizado em outras partes do fluxo de execução.

**No editor, escolha:** *Gerar documento a partir de um modelo* **Disponível em:** Todos **Tipo interno:** `83` **Config padrão:** `{"resultVariableName":"","templateId":0,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: generateDocumentFromTemplate resultVariableName="..." templateId=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `resultVariableName` | `string` | sim | Nome da variável que receberá o id do arquivo gerado. Adicionar somente o nome da variável. Exemplo: "document_id" |
| `templateId` | `number` | sim | Id do modelo que será utilizado para gerar o documento. As variáveis disponíveis para o modelo serão as variáveis do fluxo. |

### pmScreenshot

Envia um comando para o aplicativo desktop do usuário alvo capturar uma screenshot da tela. Elemento do módulo de monitoramento de produtividade (PM).

> A captura é assíncrona: o comando é enviado ao aplicativo desktop do usuário e o fluxo segue imediatamente para o próximo elemento, sem aguardar o resultado da captura. Nenhuma variável é criada por esse elemento. Se o usuário alvo não for encontrado ou não estiver conectado ao sistema, o elemento é ignorado e o fluxo segue normalmente. Projetado para uso em automações disparadas pelo monitoramento de produtividade, que disponibilizam automaticamente as variáveis de contexto pm_user_id, pm_user_name, pm_current_score, pm_current_state, pm_focused_app_name, pm_focused_app_id, pm_idle_count, pm_trigger_reason, pm_trigger_app_id e pm_trigger_titlematch_id. Utilize "{{pm_user_id}}" no campo fk_target_user para capturar o desktop do usuário que disparou a automação.

**No editor, escolha:** *Captura de tela (PM)* **Disponível em:** Todos **Tipo interno:** `108` **Config padrão:** `{"fk_target_user":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: pmScreenshot fk_target_user="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `fk_target_user` | `string` | sim | ID do usuário (agente) cujo desktop será capturado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{pm_user_id}}" (usuário do contexto da automação de monitoramento). Se vazio, ou se o usuário não for encontrado ou não estiver conectado, a captura não é realizada e o fluxo segue normalmente |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### pmVideoCapture

Envia um comando para o aplicativo desktop do usuário alvo gravar um vídeo da tela, com a duração configurada. Elemento do módulo de monitoramento de produtividade (PM).

> A captura é assíncrona: o comando é enviado ao aplicativo desktop do usuário e o fluxo segue imediatamente para o próximo elemento, sem aguardar o resultado da gravação. Nenhuma variável é criada por esse elemento. Se o usuário alvo não for encontrado ou não estiver conectado ao sistema, o elemento é ignorado e o fluxo segue normalmente. Projetado para uso em automações disparadas pelo monitoramento de produtividade, que disponibilizam automaticamente as variáveis de contexto pm_user_id, pm_user_name, pm_current_score, pm_current_state, pm_focused_app_name, pm_focused_app_id, pm_idle_count, pm_trigger_reason, pm_trigger_app_id e pm_trigger_titlematch_id. Utilize "{{pm_user_id}}" no campo fk_target_user para gravar o desktop do usuário que disparou a automação.

**No editor, escolha:** *Captura de vídeo (PM)* **Disponível em:** Todos **Tipo interno:** `109` **Config padrão:** `{"fk_target_user":"","duration":30,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: pmVideoCapture fk_target_user="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `fk_target_user` | `string` | sim | ID do usuário (agente) cujo desktop será gravado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{pm_user_id}}" (usuário do contexto da automação de monitoramento). Se vazio, ou se o usuário não for encontrado ou não estiver conectado, a gravação não é realizada e o fluxo segue normalmente |
| `duration` | `number` |  | Duração da gravação em segundos. Padrão 30 se não informado, máximo 120 (valores maiores são limitados a 120) |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### aiDecision

Classifica um texto com um MODELO DE DECISÃO (Jev, da TypeSafe, ou Microsoft Decision-1, pelo OpenRouter). Esses modelos não geram texto: respondem UMA pergunta tipada com a probabilidade de cada resposta. Use para triagem de intenção, assunto, sentimento, urgência ou para verificar uma condição, sem escrever prompt nem interpretar a resposta de um LLM. Para gerar texto, use aiProcessFile.

> PERGUNTA (instructions, obrigatória) sobre o CONTEÚDO (state, aceita variáveis, ex.: "{{message_text}}"). Com includeAllMessages = true, o histórico de mensagens do atendimento também é enviado (as mensagens mais antigas são cortadas quando passam do limite); nesse caso state pode ficar vazio. TIPOS (questionType): - "choice": escolhe UMA das opções de choices (de 2 a 30; value é o que fica gravado na variável, fixo e único, até 100 caracteres; description, opcional, diz ao modelo quando escolher a opção — quanto mais concreta, melhor). Inclua uma opção para "nenhuma das anteriores" quando o texto puder não se encaixar. - "noul": sim ou não. A variável recebe 1 quando a probabilidade do sim é maior ou igual a threshold (padrão 0.5) e 0 caso contrário. trueCriteria e falseCriteria (opcionais) descrevem o que conta como sim e como não. - "score": posiciona o conteúdo numa escala ORDENADA, levels (de 2 a 20 níveis, do primeiro ao último). A variável recebe o ÍNDICE do nível mais provável, começando em 0 (o primeiro nível da lista). Campos de outro tipo de pergunta precisam ficar vazios (choices fora de "choice", levels fora de "score", trueCriteria/falseCriteria fora de "noul"). VARIÁVEIS (resultVariableName = nome escolhido; todas são sempre gravadas, vazias quando não se aplicam): nome = a resposta (valor da opção, 1/0 ou índice do nível); nome + "_probability" = probabilidade da resposta gravada (0 a 1); nome + "_probabilities" = objeto resposta → probabilidade (na escolha, os valores das opções; no sim/não, as chaves "sim" e "nao", ex.: {{nome_probabilities.sim}}; na escala, os índices como texto, lidos com colchetes: {{nome_probabilities["2"]}}); nome + "_confidence" = concentração da distribuição, de 0 a 1 (só escolha e escala; vazia no sim/não); nome + "_score" = posição ponderada na escala, número decimal entre 0 e o último índice (só escala); nome + "_error" = "" ou o código da falha. ROTEAMENTO: o elemento tem saída única. Para seguir caminhos diferentes, ligue a saída a um varCondition sobre {{nome}} (ex.: conditionArray ["financeiro"]); para exigir segurança mínima, teste também {{nome_confidence}} ou {{nome_probability}} num ramo "expression" e mande os casos duvidosos para um atendente. FALHAS (o fluxo segue sempre por nextElementId, com nome vazio): NO_KEY (a instância não tem a chave OpenRouter nas configurações gerais, ou a IA Premium está desligada), EMPTY_STATE (conteúdo vazio e sem histórico), STATE_TOO_LARGE (conteúdo acima de 60000 caracteres), INVALID_CONFIG, REQUEST_FAILED (erro do provedor, rede ou mais de 20 s sem resposta) e INVALID_RESPONSE. MODELO (model): "typesafe/jev-1.13" (padrão) ou "microsoft/microsoft-decision-1". Limiares escolhidos para um modelo não valem automaticamente para o outro. Custo: só os tokens de entrada, cobrados na conta OpenRouter do cliente; a saída é gratuita. Na aba "Testar" a consulta é real.

**No editor, escolha:** *Decisão com IA* **Disponível em:** Todos **Tipo interno:** `152` **Config padrão:** `{"model":"typesafe/jev-1.13","questionType":"choice","instructions":"","state":"","resultVariableName":"","nextElementId":"","includeAllMessages":false,"choices":[],"levels":[],"trueCriteria":"","falseCriteria":"","threshold":0.5}`

**Como se escreve:** `meu_rotulo: aiDecision questionType="choice" instructions="Qual o assunto da mensagem do cliente?" state="{{message_text}}" choices=[{value: "financeiro", description: "Boletos, pagamentos e segunda via"}, {value: "suporte", description: "Problemas técnicos"}] resultVariableName="assunto"`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `model` | `'typesafe/jev-1.13' \| 'microsoft/microsoft-decision-1'` | sim | Modelo de decisão. Padrão 'typesafe/jev-1.13'. Limiares escolhidos para um modelo não valem automaticamente para o outro |
| `questionType` | `'choice' \| 'noul' \| 'score'` | sim | Tipo da pergunta. 'choice' - escolhe uma das opções de choices; 'noul' - sim ou não (1/0 pelo threshold); 'score' - nível de uma escala ordenada (levels) |
| `instructions` | `string` | sim | A pergunta, em linguagem natural, até 4000 caracteres. Pode-se utilizar variáveis. Exemplo: "Qual o assunto da mensagem do cliente?" |
| `state` | `string` |  | Conteúdo avaliado, até 60000 caracteres. Pode-se utilizar variáveis, exemplo: "{{message_text}}". Obrigatório, salvo quando includeAllMessages = true (aí pode ficar "") |
| `includeAllMessages` | `boolean` |  | Envia também o histórico de mensagens do atendimento (as mais antigas são cortadas além do limite). Padrão false. Sem efeito em ligação e em automação sem atendimento |
| `choices` | `AiDecisionChoice[]` |  | Só para questionType 'choice' (e obrigatório nele): de 2 a 30 opções. Vazio nos outros tipos |
| `levels` | `string[]` |  | Só para questionType 'score' (e obrigatório nele): de 2 a 20 descrições de nível, do primeiro (índice 0) ao último. Pode-se utilizar variáveis. Vazio nos outros tipos |
| `trueCriteria` | `string` |  | Só para questionType 'noul': o que conta como SIM. Opcional. Pode-se utilizar variáveis |
| `falseCriteria` | `string` |  | Só para questionType 'noul': o que conta como NÃO. Opcional. Pode-se utilizar variáveis |
| `threshold` | `number` |  | Só para questionType 'noul': probabilidade mínima do sim para gravar 1, maior que 0 e menor que 1. Padrão 0.5 |
| `resultVariableName` | `string` | sim | Nome da variável (sem chaves) que recebe a resposta. Também são gravadas resultVariableName + "_probability", "_probabilities", "_confidence", "_score" e "_error" ("" ou NO_KEY, EMPTY_STATE, STATE_TOO_LARGE, INVALID_CONFIG, REQUEST_FAILED, INVALID_RESPONSE). Só letras sem acento, números e _, começando por letra ou _, até 80 caracteres |

## Exemplos de uso

Fluxos completos que usam os elementos deste grupo. Cada exemplo foi compilado pelo próprio sistema antes de entrar aqui.

### Entregar o atendimento ao assistente de IA

Passar a conversa para o assistente de IA assim que a triagem inicial termina.

1. **`message`** — avisa o cliente que a IA vai assumir o atendimento a partir dali.
2. **`aiAssistant`** — entrega o controle do atendimento ao assistente indicado em assistantId.
3. **`terminate`** — caminho padrao caso o assistente conclua sem pedir transferencia.

```
boas_vindas: message text="Ola {{chat_client_name}}! Voce esta na fila {{chat_fila}} e agora vou te ajudar por aqui."
entrega_ia: aiAssistant assistantId="12"
encerra: terminate reason="Atendimento conduzido pela IA"
```

> **Resultado:** Quem responde ao cliente passa a ser o assistente de IA; se ele concluir sozinho, o atendimento e encerrado com o motivo registrado.

### Assistente de IA devolve o atendimento ao humano

Deixar a IA atender e, quando ela pedir ajuda, interromper e mandar a conversa para um atendente humano.

1. **`aiAssistant`** — entrega o atendimento ao assistente e usa a porta transfer para devolver ao humano.
2. **`aiStopAssistant`** — interrompe a execucao do assistente quando ele mesmo conclui o atendimento.
3. **`aiStopMessage`** — cancela a mensagem que a IA estava prestes a enviar antes de passar para o humano.
4. **`message`** — avisa o cliente que um atendente humano vai continuar a conversa.
5. **`transfer`** — encaminha o atendimento para a fila humana.

```
entrega_ia: aiAssistant assistantId="12" { transfer -> volta_humano }
ia_concluiu: aiStopAssistant
fim_ia: terminate reason="Assistente concluiu"
volta_humano: aiStopMessage
avisa_cliente: message text="Um instante, {{chat_client_name}}. Vou te encaminhar para um atendente humano continuar."
vai_para_humano: transfer destinationType=2 destinationId="5"
```

> **Resultado:** Se a IA resolver, o atendimento termina registrado; se ela pedir transferencia, a mensagem pendente e cancelada e o cliente cai na fila humana com aviso.

### Solicitacao unica a um assistente especialista

Pedir uma unica resposta a um assistente de IA, sem manter conversa, e usar o texto devolvido no fluxo.

1. **`aiAssistantSingleRequest`** — envia uma solicitacao pontual a um assistente e guarda a resposta em categoria_atendimento.
2. **`message`** — devolve ao cliente a classificacao recebida, mostrando que a resposta da IA foi usada.
3. **`terminate`** — encerra a automacao com o motivo registrado.

```
classifica: aiAssistantSingleRequest assistantId="7" message="Classifique a ultima mensagem do cliente em apenas uma palavra: duvida, reclamacao ou elogio." resultVariableName="categoria_atendimento"
confirma: message text="Registrei sua solicitacao na categoria {{categoria_atendimento}}. Obrigado!"
encerra: terminate reason="Classificacao concluida pela IA"
```

> **Resultado:** O cliente ve a classificacao gerada na hora e a variavel categoria_atendimento fica disponivel para o resto do fluxo.

### Adicionar contexto e provocar o assistente

Enriquecer o contexto do assistente e faze-lo reagir como se o cliente tivesse mandado uma nova mensagem.

1. **`aiAddContextToAssistant`** — coloca dados do atendimento e do carrinho dentro do contexto do assistente.
2. **`aiProvokeAssistant`** — acrescenta uma instrucao ao contexto e dispara o processamento do assistente, como se fosse uma mensagem nova.

```
contexto: aiAddContextToAssistant context="Cliente {{chat_client_name}}, protocolo {{chat_protocol}}, carrinho de {{chat_cart_total}} em {{chat_cart_items_count}} itens."
provoca: aiProvokeAssistant context="Responda ao cliente confirmando os dados do carrinho e pergunte se pode fechar o pedido." -> end
```

> **Resultado:** A automacao termina aqui e o assistente, ja com o contexto enriquecido, responde ao cliente sozinho.

### Ler o documento ou a imagem do cliente com IA

Interpretar um arquivo enviado pelo cliente com IA e usar o resultado para decidir o que responder.

1. **`aiProcessFile`** — manda o arquivo (ou o texto) para a IA com uma instrucao e guarda o retorno em dados_documento.
2. **`varCondition`** — testa se a IA devolveu algum dado, comparando a variavel com vazio.
3. **`message`** — confirma ao cliente o dado extraido ou pede um novo envio.
4. **`terminate`** — encerra o atendimento em cada um dos ramos.

```
le_documento: aiProcessFile model=0 instruction="Leia o documento enviado pelo cliente e responda em uma unica linha com o valor total e a data de vencimento." resultVariableName="dados_documento"
avalia: varCondition value="{{dados_documento}}" {
  case leu conditionOperator="!=" conditionValue="" {
    confirma: message text="Recebi seu documento. Identifiquei: {{dados_documento}}"
    encerra_ok: terminate reason="Documento processado pela IA"
  }
  else {
    pede_novo: message text="Nao consegui ler o documento. Pode enviar de novo em uma foto mais nitida?"
    encerra_falha: terminate reason="Documento nao legivel"
  }
}
```

> **Resultado:** Com documento legivel o cliente recebe os dados extraidos pela IA; caso contrario e convidado a reenviar. A variavel dados_documento pode ser reutilizada depois.

### Fechamento: audio com IA, documento e auditoria

No fim do atendimento, gerar a despedida em audio, montar o resumo em documento, gravar o resultado para relatorios e pedir captura de tela e video do agente.

1. **`aiTts`** — converte o texto de despedida em audio e guarda o ID do arquivo em audio_despedida.
2. **`message`** — envia a mensagem com o audio gerado anexado, usando a variavel do arquivo.
3. **`generateDocumentFromTemplate`** — gera o documento do atendimento a partir de um modelo e guarda o ID em comprovante_id.
4. **`aiDefineAssistantResult`** — grava o resultado do atendimento da IA para estatistica (1 = sucesso).
5. **`pmScreenshot`** — pede ao app do agente uma captura da tela.
6. **`pmVideoCapture`** — pede ao app do agente uma gravacao de 30 segundos da tela.
7. **`terminate`** — encerra o atendimento com o motivo registrado.

```
despedida_audio: aiTts text="Obrigado por falar com a gente, {{chat_client_name}}. Seu protocolo e {{chat_protocol}}. Ate a proxima!" model="tts-1" voice="alloy" codec="opus" resultVariableName="audio_despedida"
envia_audio: message text="Segue em audio o resumo do seu atendimento:" fileChooseType=1 fileId="{{audio_despedida}}"
gera_doc: generateDocumentFromTemplate resultVariableName="comprovante_id" templateId=3
marca_resultado: aiDefineAssistantResult result=1
captura_tela: pmScreenshot fk_target_user="10"
grava_video: pmVideoCapture fk_target_user="10" duration=30
encerra: terminate reason="Atendimento concluido pela IA"
```

> **Resultado:** O cliente recebe a despedida em audio, o comprovante fica salvo, o atendimento ganha resultado "sucesso" nos relatorios e o app do agente registra captura e video de 30 segundos.

---

# Telefonia (URA telefônica)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-telefonia.html*

**Resumo.** Elementos que só existem na telefonia: áudio, DTMF e desvio de chamada. (4 elementos)

Elementos que só existem na telefonia: áudio, DTMF e desvio de chamada.

| Elemento | O que faz |
|---|---|
| callPlayAudio | Toca um áudio na chamada, que pode ou não ser interrompido se o cliente digitar algo, conforme a configuração. |
| callWaitClientReply | Interrompe o fluxo de automação aguardando uma entrada do usuário pelo teclado numérico. |
| callTransfer | Transfere a chamada para o destino numérico especificado. |
| callTerminate | Encerra a chamada com um hangup. |

### callPlayAudio

Toca um áudio na chamada, que pode ou não ser interrompido se o cliente digitar algo, conforme a configuração.

**No editor, escolha:** *Tocar áudio na chamada* **Disponível em:** Todos **Tipo interno:** `86` **Config padrão:** `{"nextElementId":"","fileChooseType":0,"fileId":"","stopOnUserInput":false}`

**Como se escreve:** `meu_rotulo: callPlayAudio`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma |
| `fileChooseType` | `0 \| 1` |  | Tipo de processo de escolha do arquivo pelo usuário durante a configuração do elemento. 0 - Será apresentada uma lista de seleção de arquivos com os arquivos da galeria, 1 - Caixa de texto, para que digite o ID ou variável contendo o ID. |
| `fileId` | `string` |  | ID do arquivo de áudio. Pode-se utilizar variáveis contendo o ID do arquivo, exemplo: "{{file_id}}" |

### callWaitClientReply

Interrompe o fluxo de automação aguardando uma entrada do usuário pelo teclado numérico.

**No editor, escolha:** *Aguardar que o cliente digite algo* **Disponível em:** Todos **Tipo interno:** `87` **Config padrão:** `{"nextElementId":"","timeout":5}`

**Como se escreve:** `meu_rotulo: callWaitClientReply`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma quando a resposta do usuário não corresponder a nenhuma opção |

### sentDTMF

Envia dígitos DTMF para a chamada — o equivalente a "teclar" no destino, usado para navegar em URAs externas ou autenticar em um provedor. O elemento é aceito pelo compilador de fluxos, mas **não aparece na lista de elementos do catálogo da API** desta versão: na prática ele pertence ao repertório da URA telefônica. Escreva-o sem campos, como os outros elementos sem campo obrigatório, ou complete a configuração pela interface.

**Como se escreve:** `meu_rotulo: sentDTMF`

> Ao usar, valide o fluxo antes de salvar: a compilação confirma que o elemento é aceito nesta instância.

### callTransfer

Transfere a chamada para o destino numérico especificado.

**No editor, escolha:** *Transfere a chamada* **Disponível em:** Todos **Tipo interno:** `89` **Config padrão:** `{"destinationNumber":""}`

**Como se escreve:** `meu_rotulo: callTransfer`

### callTerminate

Encerra a chamada com um hangup.

**No editor, escolha:** *Encerra a chamada* **Disponível em:** Todos **Tipo interno:** `90` **Config padrão:** `{"reason":""}`

**Como se escreve:** `meu_rotulo: callTerminate`

## Exemplos de uso

Fluxos completos que usam os elementos deste grupo. Cada exemplo foi compilado pelo próprio sistema antes de entrar aqui.

### Menu de voz com audio e leitura do teclado (URA telefonica)

Na URA telefonica, tocar um menu em audio, esperar a tecla do cliente e desviar a chamada conforme a escolha.

1. **`callPlayAudio`** — toca o audio do menu de opcoes e pode ser interrompido pela digitacao do cliente.
2. **`callWaitClientReply`** — para a automacao e aguarda a tecla digitada no telefone.
3. **`varCondition`** — avalia os digitos recebidos em call_digits e cria um ramo por opcao.
4. **`callTransfer`** — desvia a chamada para o numero correspondente a tecla pressionada.
5. **`callTerminate`** — derruba a chamada com hangup quando a opcao nao existe.

```
toca_menu: callPlayAudio fileChooseType=1 fileId="{{audio_menu_principal}}" stopOnUserInput=true
espera_tecla: callWaitClientReply
le_tecla: varCondition value="{{call_digits}}" {
  case vendas conditionOperator="=" conditionValue="1" {
    desvia_vendas: callTransfer destinationNumber="2001"
  }
  case suporte conditionOperator="=" conditionValue="2" {
    desvia_suporte: callTransfer destinationNumber="2002"
  }
  else {
    opcao_invalida: callPlayAudio fileChooseType=1 fileId="{{audio_opcao_invalida}}"
    derruba: callTerminate reason="Opcao invalida"
  }
}
```

> **Resultado:** Digitando 1 ou 2 o cliente e desviado para o ramal certo; qualquer outra tecla toca um aviso e a chamada e encerrada com hangup.

### Desviar conforme a tecla e enviar DTMF ao PABX de destino (URA telefonica)

Na URA telefonica, ler a tecla, repassar um DTMF para o PABX de destino e so depois completar a chamada.

1. **`callPlayAudio`** — toca o audio do menu e (por nao ser interrompivel) deixa a mensagem terminar.
2. **`callWaitClientReply`** — aguarda a tecla digitada pelo cliente.
3. **`sentDTMF`** — envia o DTMF configurado no elemento, guiando o menu do PABX de destino antes de completar a chamada.
4. **`callTransfer`** — desvia a chamada para o destino conforme a tecla.
5. **`callTerminate`** — encerra a chamada com hangup no ramo de opcao invalida.

```
toca_menu: callPlayAudio fileChooseType=1 fileId="{{audio_menu_principal}}" stopOnUserInput=false
espera: callWaitClientReply
decide: varCondition value="{{call_digits}}" {
  case comercial conditionOperator="=" conditionValue="1" {
    desvia_comercial: callTransfer destinationNumber="2100"
  }
  case financeiro conditionOperator="=" conditionValue="2" {
    envia_dtmf: sentDTMF
    desvia_financeiro: callTransfer destinationNumber="2200"
  }
  else {
    despedida: callPlayAudio fileChooseType=1 fileId="{{audio_despedida}}"
    derruba: callTerminate reason="Opcao invalida"
  }
}
```

> **Resultado:** A tecla 1 desvia direto para o comercial; a tecla 2 envia o DTMF e desvia para o financeiro; sem escolha valida a chamada e derrubada.

### Encerrar a chamada com hangup (URA telefonica)

Na URA telefonica, tocar um aviso e encerrar a ligacao com hangup.

1. **`callPlayAudio`** — toca o audio de fora do horario na chamada.
2. **`callTerminate`** — encerra a chamada com hangup e registra o motivo.

```
avisa_fechado: callPlayAudio fileChooseType=1 fileId="{{audio_fora_horario}}" stopOnUserInput=true
encerra_chamada: callTerminate reason="Fora do horario de atendimento"
```

> **Resultado:** O cliente ouve o aviso e a ligacao e encerrada imediatamente com hangup.

---

# Pesquisas, formulários e WebChat

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-pesquisas-webchat.html*

**Resumo.** Formulários, pesquisas de satisfação e recursos do WebChat 2.0. (17 elementos)

Formulários, pesquisas de satisfação e recursos do WebChat 2.0.

| Elemento | O que faz |
|---|---|
| sendForm | Envia um formulário personalizado (pré cadastrado no sistema) para o visitante do WebChat (V2). |
| sendFormFlow | Envia um fluxo de formulários (multi-etapas, pré cadastrado no sistema) para o visitante do WebChat (V2). |
| showForm | Exibe um formulário pré cadastrado para que o agente possa preencher. |
| showFormSync | Exibe um formulário para o atendente preencher e aguarda o preenchimento antes de continuar o fluxo. Diferente do showForm, esse elemento in |
| showConfirmationDialogSync | Exibe uma caixa de diálogo de confirmação para o atendente e aguarda a resposta antes de continuar o fluxo. O resultado (positivo ou negativ |
| showInformationDialog | Exibe uma caixa de diálogo de informação para o atendente. Esse elemento não aguarda resposta, apenas exibe a informação. |
| generateSurveyFormLink | Gera um link público de pesquisa do módulo Pesquisas e grava a URL gerada em variáveis do fluxo. A pesquisa precisa estar publicada. O link |
| submitSurveyFormResponse | Submete uma resposta de pesquisa do módulo Pesquisas diretamente, sem que o cliente precise acessar o link público. A pesquisa precisa estar |
| editSurveyFormResponse | Preenche perguntas ocultas (marcadas como is_hidden na pesquisa) de uma resposta de pesquisa já submetida, com valores vindos de variáveis d |
| sendSurveyFormMessage | Envia ao cliente do atendimento atual uma MENSAGEM DE PESQUISA do módulo Pesquisas. A pesquisa precisa estar publicada. |
| sendInformationCard | Envia uma MENSAGEM de cartão de informação para o visitante do WebChat V2 (type 26). A própria mensagem é o cartão, renderizado no design do |
| addInformationCard | Adiciona um cartão de informações ao atendimento associado ao fluxo. |
| removeInformationCard | Remove um cartão de informações do atendimento associado ao fluxo. |
| addInformationCardToMessage | Adiciona um cartão de informações a uma mensagem. |
| removeInformationCardFromMessage | Remove um cartão de informações associado a uma mensagem. |
| requestPushPermission | Envia ao visitante do WebChat V2 (type 26) uma MENSAGEM com um botão que abre o diálogo de notificações do cliente, onde ele pode ativar (su |
| generateWebchatMigrationLink | Gera um link EFÊMERO DE USO ÚNICO para MIGRAR o atendimento atual para uma fila WebChat V2 (type 26), e grava a URL gerada numa variável do |

### sendForm

Envia um formulário personalizado (pré cadastrado no sistema) para o visitante do WebChat (V2).

> É assíncrono: envia o formulário e segue o fluxo, sem aguardar a resposta. A resposta do visitante retorna depois como uma nova mensagem e dispara os gatilhos de resposta de flow (tipo 6), exatamente como um Whatsapp Flow. Cada campo preenchido fica disponível como a variável message_flow_<idDoCampo>. Só funciona em filas de WebChat (V2).

**No editor, escolha:** *Enviar formulário* **Disponível em:** Webchat **Tipo interno:** `132` **Config padrão:** `{"formId":0,"bodyText":"","buttonText":"","headerText":"","footerText":"","preFilledData":{},"nextElementId":""}`

**Como se escreve:** `meu_rotulo: sendForm formId=0 bodyText="..." buttonText="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `formId` | `number` | sim | ID do formulário personalizado (pré cadastrado no sistema) que será enviado ao visitante do WebChat. |
| `bodyText` | `string` | sim | Texto exibido no corpo da mensagem, junto ao botão que abre o formulário. Pode-se utilizar variáveis no conteúdo, exemplo: "{{body_text}}" |
| `buttonText` | `string` | sim | Texto do botão que abre o formulário no WebChat. Pode-se utilizar variáveis no conteúdo, exemplo: "{{button_text}}" |
| `headerText` | `string` |  | Texto opcional exibido no cabeçalho do cartão do formulário. Pode-se utilizar variáveis no conteúdo. |
| `footerText` | `string` |  | Texto opcional exibido no rodapé do cartão do formulário. Pode-se utilizar variáveis no conteúdo. |
| `preFilledData` | `{ [fieldId: string]: string }` |  | Dados pré-preenchidos por id de campo. A chave é o ID do campo e o valor o que será preenchido. Pode-se utilizar variáveis nos valores, exemplo: {"field_id": "{{field_value}}"} |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### sendFormFlow

Envia um fluxo de formulários (multi-etapas, pré cadastrado no sistema) para o visitante do WebChat (V2).

> É assíncrono: envia o fluxo e segue, sem aguardar a resposta. A resposta do visitante retorna depois como uma nova mensagem e dispara os gatilhos de resposta de flow (tipo 6), exatamente como um Whatsapp Flow. Cada campo preenchido fica disponível como a variável message_flow_<idDoCampo>. Só funciona em filas de WebChat (V2).

**No editor, escolha:** *Enviar fluxo de formulário* **Disponível em:** Webchat **Tipo interno:** `133` **Config padrão:** `{"flowId":0,"bodyText":"","buttonText":"","headerText":"","footerText":"","preFilledData":{},"nextElementId":""}`

**Como se escreve:** `meu_rotulo: sendFormFlow flowId=0 bodyText="..." buttonText="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `flowId` | `number` | sim | ID do fluxo de formulários (multi-etapas, pré cadastrado no sistema) que será enviado ao visitante do WebChat. |
| `bodyText` | `string` | sim | Texto exibido no corpo da mensagem, junto ao botão que abre o formulário. Pode-se utilizar variáveis no conteúdo, exemplo: "{{body_text}}" |
| `buttonText` | `string` | sim | Texto do botão que abre o formulário no WebChat. Pode-se utilizar variáveis no conteúdo, exemplo: "{{button_text}}" |
| `headerText` | `string` |  | Texto opcional exibido no cabeçalho do cartão do formulário. Pode-se utilizar variáveis no conteúdo. |
| `footerText` | `string` |  | Texto opcional exibido no rodapé do cartão do formulário. Pode-se utilizar variáveis no conteúdo. |
| `preFilledData` | `{ [fieldId: string]: string }` |  | Dados pré-preenchidos por id de campo. A chave é o ID do campo e o valor o que será preenchido. Pode-se utilizar variáveis nos valores, exemplo: {"field_id": "{{field_value}}"} |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### showForm

Exibe um formulário pré cadastrado para que o agente possa preencher.

> O formulário é exibido para o agente responsável pelo atendimento associado ao fluxo no momento e por isso esse elemento só pode ser utilizado em automações. Se o fluxo não possuir um atendimento associado ou o atendimento não possuir agente responsável esse elemento é ignorado. Após preenchido esse formulário inicia a execução da automação configurada, tendo os valores preenchidos disponíveis como variáveis. Também é possível selecionar uma automação para ser executada caso o agente cancele o preenchimento do formulário.

**No editor, escolha:** *Exibir formulário* **Disponível em:** Todos **Tipo interno:** `44` **Config padrão:** `{"type":0,"formId":0,"flowId":0,"dynamicFlowVarName":"","preFilledData":{},"dynamicFormVarName":"","successAutomationId":0,"cancelAutomationId":0,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: showForm type=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `type` | `0 \| 1 \| 2 \| 3` | sim | O que será exibido. 0 - Formulário pré cadastrado, 1 - Formulário dinâmico, 2 - Fluxo de formulários pré cadastrado, 3 - Fluxo de formulários por variável (ID) |
| `formId` | `number` |  | [OBRIGATÓRIO se type 0] ID do formulário pré cadastrado que será exibido. Só é utilizado caso o type seja 0. Não se pode utilizar variáveis. |
| `flowId` | `number` |  | [OBRIGATÓRIO se type 2] ID do fluxo de formulários pré cadastrado que será exibido. Só é utilizado caso o type seja 2. Não se pode utilizar variáveis. |
| `dynamicFlowVarName` | `string` |  | [OBRIGATÓRIO se type 3] Nome da variável que contém o ID do fluxo de formulários a ser exibido. Só é utilizado caso o type seja 3. Exemplo: "{{flow_id}}". |
| `preFilledData` | `{ [key: string]: string }` |  | Dados que serão preenchidos automaticamente no formulário. A chave é o ID do campo do formulário e o valor é o valor que será preenchido. Pode-se utilizar variáveis no conteúdo, exemplo: {"field_id": "{{field_value}}"} |
| `dynamicFormVarName` | `string` |  | Nome da variável que contém o objeto com as configurações do formulário dinâmico. Só é utilizado caso o type seja 1. Exemplo: "{{dynamic_form_var_name}}". A variável deve conter um objeto JSON com uma estrutura válida de formulário. |
| `successAutomationId` | `number` |  | ID da automação que será executada após o preenchimento do formulário. Não se pode utilizar variáveis. |
| `cancelAutomationId` | `number` |  | ID da automação que será executada caso o agente cancele o preenchimento do formulário. Não se pode utilizar variáveis. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### showFormSync

Exibe um formulário para o atendente preencher e aguarda o preenchimento antes de continuar o fluxo. Diferente do showForm, esse elemento interrompe o fluxo até que o formulário seja preenchido ou o timeout seja atingido. O resultado do preenchimento é salvo em uma variável.

**No editor, escolha:** *Exibir formulário (síncrono)* **Disponível em:** Todos **Tipo interno:** `101` **Config padrão:** `{"type":0,"formId":0,"flowId":0,"dynamicFlowVarName":"","dynamicFormVarName":"","preFilledData":{},"resultVariableName":"","timeout":300,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: showFormSync type=0 resultVariableName="..." timeout=300`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `type` | `0 \| 1 \| 2 \| 3` | sim | O que será exibido. 0 - Formulário pré cadastrado, 1 - Formulário dinâmico, 2 - Fluxo de formulários pré cadastrado, 3 - Fluxo de formulários por variável (ID) |
| `formId` | `number` |  | ID do formulário pré cadastrado. Só é utilizado caso o type seja 0. Não se pode utilizar variáveis. |
| `flowId` | `number` |  | ID do fluxo de formulários pré cadastrado. Só é utilizado caso o type seja 2. Não se pode utilizar variáveis. |
| `dynamicFlowVarName` | `string` |  | [OBRIGATÓRIO se type 3] Nome da variável que contém o ID do fluxo de formulários. Só é utilizado caso o type seja 3. |
| `dynamicFormVarName` | `string` |  | Nome da variável que contém o objeto com as configurações do formulário dinâmico. Só é utilizado caso o type seja 1. |
| `preFilledData` | `{ [key: string]: string }` |  | Dados que serão preenchidos automaticamente no formulário. |
| `resultVariableName` | `string` | sim | Nome da variável que receberá os dados preenchidos do formulário. Adicionar somente o nome da variável, sem chaves. Exemplo: "form_result" |
| `timeout` | `number` | sim | Tempo em segundos para timeout do preenchimento. Após esse tempo, o fluxo seguirá sem os dados do formulário. |

### showConfirmationDialogSync

Exibe uma caixa de diálogo de confirmação para o atendente e aguarda a resposta antes de continuar o fluxo. O resultado (positivo ou negativo) é salvo em uma variável.

**No editor, escolha:** *Exibir confirmação (síncrono)* **Disponível em:** Todos **Tipo interno:** `102` **Config padrão:** `{"title":"","text":"","cancelButtonText":"","confirmButtonText":"","confirmButtonColor":"success","resultVariableName":"","timeout":0,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: showConfirmationDialogSync title="..." text="..." cancelButtonText="..." confirmButtonText="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `title` | `string` | sim | Título da caixa de diálogo. Pode-se utilizar variáveis no conteúdo, exemplo: "{{dialog_title}}" |
| `text` | `string` | sim | Texto principal da caixa de diálogo. Pode-se utilizar variáveis no conteúdo, exemplo: "{{dialog_text}}" |
| `cancelButtonText` | `string` | sim | Texto do botão de cancelar. Pode-se utilizar variáveis no conteúdo. |
| `confirmButtonText` | `string` | sim | Texto do botão de confirmar. Pode-se utilizar variáveis no conteúdo. |
| `confirmButtonColor` | `'success' \| 'info' \| 'warning' \| 'danger'` | sim | Cor do botão de confirmar. |
| `resultVariableName` | `string` | sim | Nome da variável que receberá o resultado (true/false). Adicionar somente o nome da variável, sem chaves. Exemplo: "confirmation_result" |
| `timeout` | `number` | sim | Tempo em segundos para timeout. Após esse tempo, o fluxo seguirá com resultado negativo. |

### showInformationDialog

Exibe uma caixa de diálogo de informação para o atendente. Esse elemento não aguarda resposta, apenas exibe a informação.

**No editor, escolha:** *Exibir informação* **Disponível em:** Todos **Tipo interno:** `103` **Config padrão:** `{"title":"","text":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: showInformationDialog title="..." text="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `title` | `string` | sim | Título da caixa de diálogo. Pode-se utilizar variáveis no conteúdo, exemplo: "{{dialog_title}}" |
| `text` | `string` | sim | Texto da caixa de diálogo. Pode-se utilizar variáveis no conteúdo, exemplo: "{{dialog_text}}" |

### generateSurveyFormLink

Gera um link público de pesquisa do módulo Pesquisas e grava a URL gerada em variáveis do fluxo. A pesquisa precisa estar publicada. O link recebe uma data de expiração calculada a partir da quantidade de dias configurada e pode carregar vínculos opcionais (chat, chamada, fila, empresa, contato, atendente, assistente de IA, ticket, fila de tickets, oportunidade e funil). Todos os vínculos são informados explicitamente via variáveis do fluxo — nada é preenchido automaticamente a partir do contexto do atendimento; para vincular o atendimento atual, use variáveis como "{{chatId}}" e "{{chatQueueId}}" (ou o elemento sendSurveyFormMessage, que preenche os vínculos do atendimento sozinho e já envia a mensagem). Os vínculos informados são filtrados pelas associações habilitadas na pesquisa.

> As seguintes variáveis são criadas automaticamente (varName = nome configurado no campo varName): varName: URL pública do link gerado varName + _id: ID do link gerado varName + _uuid: UUID do link gerado Em caso de erro na geração, varName recebe string vazia, varName + _id recebe 0, varName + _uuid recebe string vazia e o fluxo segue normalmente para o próximo elemento.

**No editor, escolha:** *Gerar link de pesquisa* **Disponível em:** Todos **Tipo interno:** `126` **Config padrão:** `{"surveyId":0,"varName":"survey_form_link","expirationDays":7,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: generateSurveyFormLink surveyId=0 varName="survey_form_link" expirationDays=7`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `surveyId` | `number` | sim | ID numérico da pesquisa publicada que receberá as respostas via esse link. Utilize o ID literal (o editor visual usa um seletor de pesquisas e não exibe valores com variáveis). |
| `varName` | `string` | sim | Nome da variável onde a URL gerada será armazenada. Também são criadas as variáveis varName + "_id" e varName + "_uuid" |
| `expirationDays` | `number` | sim | Quantidade de dias até o link expirar. Número fixo, não aceita variáveis. Mínimo 1; se inválido, assume 7 |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### submitSurveyFormResponse

Submete uma resposta de pesquisa do módulo Pesquisas diretamente, sem que o cliente precise acessar o link público. A pesquisa precisa estar publicada. Para cada pergunta da pesquisa mapeia-se uma expressão (variável ou literal) com o valor da resposta, conforme o tipo da pergunta: texto curto/longo recebem o texto literal; escala recebe um número; avaliação recebe uma nota inteira de 1 a 5; data e data/hora recebem data em formato ISO (exemplo: "2026-05-19T14:30:00"); escolha única e lista suspensa recebem o "valor" da opção; múltipla escolha recebe os valores das opções separados por vírgula (CSV). Perguntas obrigatórias sem valor mapeado fazem a submissão falhar. O contexto da resposta (chat, chamada, fila, empresa, contato, atendente, assistente de IA, ticket, fila de tickets, oportunidade, funil) é informado explicitamente via variáveis do fluxo — nada é preenchido automaticamente — e é filtrado pelas associações habilitadas na pesquisa.

> Se resultVarName for informado, as seguintes variáveis são criadas automaticamente: resultVarName: "ok" em caso de sucesso ou "error" em caso de falha resultVarName + _response_id: ID da resposta criada (apenas em sucesso) resultVarName + _answers_count: quantidade de respostas gravadas (apenas em sucesso) resultVarName + _error: mensagem de erro (apenas em falha) Em caso de falha o fluxo segue normalmente para o próximo elemento.

**No editor, escolha:** *Submeter resposta de pesquisa* **Disponível em:** Todos **Tipo interno:** `127` **Config padrão:** `{"surveyId":0,"bindings":[],"nextElementId":""}`

**Como se escreve:** `meu_rotulo: submitSurveyFormResponse surveyId=0 bindings=[]`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `surveyId` | `number` | sim | ID numérico da pesquisa publicada. Utilize o ID literal (o editor visual usa um seletor de pesquisas e não exibe valores com variáveis). |
| `bindings` | `SubmitSurveyFormResponseBinding[]` | sim | Mapeamento pergunta -> valor da resposta. Perguntas obrigatórias da pesquisa precisam ter valor mapeado |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |
| `fk_question` | `number` | sim | ID da pergunta da pesquisa |
| `varExpr` | `string` |  | Expressão com o valor da resposta. Pode-se utilizar variáveis no conteúdo, exemplo: "{{nota_atendimento}}". Formato conforme o tipo da pergunta: texto literal (texto curto/longo), número (escala), nota inteira de 1 a 5 (avaliação), data ISO como "2026-05-19T14:30:00" (data/data e hora), "valor" da opção (escolha única/lista suspensa) ou valores separados por vírgula (múltipla escolha) |

### editSurveyFormResponse

Preenche perguntas ocultas (marcadas como is_hidden na pesquisa) de uma resposta de pesquisa já submetida, com valores vindos de variáveis do fluxo. Perguntas visíveis são rejeitadas com erro — o elemento não altera as respostas reais do usuário; serve para complementar a resposta com dados internos ou calculados (score, classificação etc.). Para cada pergunta alvo, os valores existentes são apagados e reinseridos (operação idempotente). Os formatos de valor por tipo de pergunta são os mesmos do elemento submitSurveyFormResponse: texto literal, número para escala, nota inteira de 1 a 5 para avaliação, data ISO, "valor" da opção para escolha única/lista suspensa e CSV de valores para múltipla escolha. Bindings cujo valor resolvido fica vazio são ignorados. Tipicamente usado em automações disparadas após a submissão, onde a variável "{{survey_form_response_id}}" contém o ID da resposta que disparou a automação.

> Se resultVarName for informado, as seguintes variáveis são criadas automaticamente: resultVarName: "ok" em sucesso, "error" em falha ou "skipped" quando não há resposta alvo ou nenhum valor a preencher resultVarName + _updated_count: quantidade de perguntas atualizadas (apenas em sucesso) resultVarName + _error: mensagem de erro (apenas em falha) Em caso de falha o fluxo segue normalmente para o próximo elemento.

**No editor, escolha:** *Completar resposta de pesquisa* **Disponível em:** Todos **Tipo interno:** `128` **Config padrão:** `{"surveyId":0,"responseIdVar":"{{survey_form_response_id}}","bindings":[],"nextElementId":""}`

**Como se escreve:** `meu_rotulo: editSurveyFormResponse responseIdVar="{{survey_form_response_id}}" bindings=[]`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `surveyId` | `number` |  | ID da pesquisa. Usado apenas pelo editor visual para listar as perguntas ocultas; em execução a pesquisa é obtida da própria resposta |
| `responseIdVar` | `string` | sim | Variável (ou ID literal) com o ID da resposta a complementar, exemplo: "{{survey_form_response_id}}" |
| `bindings` | `EditSurveyFormResponseBinding[]` | sim | Valores para as perguntas ocultas. Bindings com valor vazio após a resolução das variáveis são ignorados |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |
| `fk_question` | `number` | sim | ID da pergunta oculta (is_hidden) da pesquisa |
| `valueExpr` | `string` |  | Expressão com o valor a gravar. Pode-se utilizar variáveis no conteúdo, exemplo: "{{score_calculado}}". Formato conforme o tipo da pergunta (mesmos formatos do submitSurveyFormResponse). Vazio = pergunta não é preenchida |

### sendSurveyFormMessage

Envia ao cliente do atendimento atual uma MENSAGEM DE PESQUISA do módulo Pesquisas. A pesquisa precisa estar publicada.

> Gera um link de resposta de uso único, com validade em dias, e preenche AUTOMATICAMENTE os vínculos do próprio atendimento: chat, fila, contato, empresa do contato, atendente (o atual ou, se não houver, o último atendente humano deste atendimento) e assistente de IA (o atual ou o último que atuou neste atendimento). Só ficam gravados os vínculos habilitados nas associações da pesquisa. Ticket, fila de tickets, oportunidade, funil e ligação NUNCA são preenchidos por este elemento — para eles use generateSurveyFormLink. Entrega conforme o canal: - WebChat V2: a mensagem chega com um botão que abre a pesquisa dentro do próprio chat; depois de respondida, o botão passa a indicar "Pesquisa respondida". - Filas que suportam botão de URL (WhatsApp MD, WhatsApp Cloud API, Baileys, WhatsMeow, Telegram, Facebook, Instagram oficial, WebChat V1 e Genérica 2): texto + botão de URL que abre a página da pesquisa. Na fila Telegram híbrida o botão só é usado dentro da janela de 24h do bot; fora dela vai o texto com o link. - Demais filas (ex.: Dialog360, Smarte, Gupshup, Instagram não oficial, e-mail): o texto com o link no fim. Em filas de WhatsApp com número conhecido, a página da pesquisa oferece "Voltar ao WhatsApp" após a resposta. No painel, o atendente vê a mensagem com o estado "Aguardando resposta" ou "Respondida". Se o fluxo não possuir atendimento real associado (ex.: automações de ticket, de CRM ou a automação disparada pela resposta de uma pesquisa), nada é enviado. No chat de teste (aba "Testar") a mensagem é enviada normalmente e a fila vinculada é a fila base do teste. O elemento tem saída única: erros (pesquisa inexistente ou não publicada, atendimento ausente, falha no envio) são apenas registrados no depurador e o fluxo segue para o próximo elemento. A automação de resposta (responseAutomationId) roda quando o cliente envia a resposta pelo link (página pública ou janela do WebChat V2), precisa ser uma automação (não URA) e recebe as variáveis da categoria "survey" (get_vars / automations_get_variables). EXIGE o módulo Pesquisas habilitado na instância; sem ele o elemento não é oferecido. Se varName for informado, as seguintes variáveis são criadas: varName: URL pública do link gerado varName + _id: ID do link gerado varName + _uuid: UUID do link gerado Se o link não puder ser gerado (ou não houver atendimento), varName recebe string vazia, varName + _id recebe 0 e varName + _uuid recebe string vazia.

**No editor, escolha:** *Enviar mensagem de pesquisa* **Disponível em:** Todos **Tipo interno:** `143` **Config padrão:** `{"surveyId":0,"text":"","buttonText":"Responder pesquisa","expirationDays":7,"nextElementId":"","responseAutomationId":0,"varName":""}`

**Como se escreve:** `meu_rotulo: sendSurveyFormMessage surveyId=0 text="..." buttonText="Responder pesquisa" expirationDays=7`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `surveyId` | `number` | sim | ID numérico (maior que 0) de uma pesquisa PUBLICADA — descubra com get_system_data ["surveys"]. Utilize o ID literal (o editor visual usa um seletor de pesquisas) |
| `text` | `string` | sim | Texto da mensagem enviada junto com o botão; não pode ser vazio. Pode-se utilizar variáveis no conteúdo, exemplo: "{{general_salutation}}! Avalie nosso atendimento". Se as variáveis resultarem em texto vazio na execução, é usado o título da pesquisa |
| `buttonText` | `string` | sim | Texto do botão, entre 1 e 20 caracteres. Padrão "Responder pesquisa". Pode-se utilizar variáveis no conteúdo; o texto resolvido é cortado em 20 caracteres |
| `expirationDays` | `number` | sim | Quantidade de dias até o link expirar: número inteiro, mínimo 1. Padrão 7. Número fixo, não aceita variáveis |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### sendInformationCard

Envia uma MENSAGEM de cartão de informação para o visitante do WebChat V2 (type 26). A própria mensagem é o cartão, renderizado no design do cliente de WebChat.

> Só funciona em atendimentos de fila WebChat V2: caso o fluxo não possua atendimento associado ou o atendimento não seja de WebChat V2, o elemento é ignorado e o fluxo segue. Aceita cartões pré cadastrados (type 0, informe cardId) ou cartões dinâmicos (type 1, informe dynamicCardVarName com o JSON do cartão). Somente cartões no formato V2 (structure.version = 1) são enviados. O cartão é enviado com placeholders {{webcard_<nome>}} NÃO resolvidos: o cliente resolve ao vivo contra as variáveis do atendimento prefixadas por webcard_ (subconjunto exclusivo do visitante, separado do cards_ do agente). Ao alterar uma variável webcard_ (ex.: pelo elemento de definir variável), o cartão já exibido no cliente é atualizado automaticamente.

**No editor, escolha:** *Enviar cartão de informação* **Disponível em:** Webchat **Tipo interno:** `134` **Config padrão:** `{"type":0,"cardId":"","dynamicCardVarName":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: sendInformationCard type=0`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `type` | `0 \| 1` | sim | Origem do cartão. 0 - Cartão pré cadastrado (informe cardId), 1 - Cartão dinâmico (informe dynamicCardVarName) |
| `cardId` | `string` |  | ID do cartão de informação pré cadastrado que será enviado ao visitante. Só é utilizado caso type seja 0. Pode-se utilizar variáveis, exemplo: "{{card_id}}" |
| `dynamicCardVarName` | `string` |  | Nome da variável que contém o objeto (JSON) do cartão dinâmico. Só é utilizado caso type seja 1. A variável deve conter um cartão no formato V2 (structure.version = 1). Exemplo: "{{dynamic_card_var_name}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### addInformationCard

Adiciona um cartão de informações ao atendimento associado ao fluxo.

> Cartões de informações são exibidos no painel de atendimento e podem conter informações importantes sobre o atendimento.

**No editor, escolha:** *Adicionar cartão de informação* **Disponível em:** Todos **Tipo interno:** `70` **Config padrão:** `{"type":0,"cardId":"","dynamicCardVarName":"","sessionId":"","sessionName":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: addInformationCard type=0 sessionId="..." sessionName="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `type` | `0 \| 1` | sim | Tipo do cartão de informações. 0 - Cartão de informações pré cadastrado, 1 - Cartão de informações dinâmico |
| `cardId` | `string` |  | ID do cartão de informações pré cadastrado que será exibido. Só é utilizado caso o type seja 0. Pode-se utilizar variáveis no conteúdo, exemplo: "{{card_id}}" |
| `dynamicCardVarName` | `string` |  | Nome da variável que contém o objeto com as configurações do cartão de informações dinâmico. Só é utilizado caso o type seja 1. Exemplo: "{{dynamic_card_var_name}}". A variável deve conter um objeto JSON com uma estrutura válida de cartão de informações. |
| `sessionId` | `string` | sim | ID da sessão onde o cartão será exibido. Pode-se haver várias sessões com cartões. A sessão serve apenas para organização da exibição dos cartões. Pode-se utilizar variáveis no conteúdo, exemplo: "{{session_id}}" |
| `sessionName` | `string` | sim | Nome da sessão onde o cartão será exibido. Pode-se utilizar variáveis no conteúdo, exemplo: "{{session_name}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### removeInformationCard

Remove um cartão de informações do atendimento associado ao fluxo.

**No editor, escolha:** *Remover cartão de informação* **Disponível em:** Todos **Tipo interno:** `71` **Config padrão:** `{"cardId":"","sessionId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: removeInformationCard cardId="..." sessionId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `cardId` | `string` | sim | ID do cartão de informações que será removido. Pode-se utilizar variáveis no conteúdo, exemplo: "{{card_id}}" |
| `sessionId` | `string` | sim | ID da sessão onde o cartão que será removido está. Pode-se utilizar variáveis no conteúdo, exemplo: "{{session_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### addInformationCardToMessage

Adiciona um cartão de informações a uma mensagem.

> Cartões de informações são exibidos no painel de atendimento e podem conter informações importantes sobre o atendimento. Esse elemento associa o cartão de informação a uma mensagem específica, sendo exibido junto a mensagem, ao invés de no painel de cartões. Para cartões de informação associados a mensagens, somente cartões dinâmicos são permitidos. Uma mensagem só pode possuir um único cartão de informação associado, caso um novo cartão seja associado, o anterior é removido.

**No editor, escolha:** *Adicionar cartão de informação à mensagem* **Disponível em:** Todos **Tipo interno:** `73` **Config padrão:** `{"messageId":"","dynamicCardVarName":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: addInformationCardToMessage messageId="..." dynamicCardVarName="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `messageId` | `string` | sim | ID da mensagem que terá o cartão de informações associado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{message_id}}" |
| `dynamicCardVarName` | `string` | sim | Nome da variável que contém o objeto com as configurações do cartão de informações dinâmico. Exemplo: "{{dynamic_card_var_name}}". A variável deve conter um objeto JSON com uma estrutura válida de cartão de informações. |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### removeInformationCardFromMessage

Remove um cartão de informações associado a uma mensagem.

**No editor, escolha:** *Remover cartão de informação da mensagem* **Disponível em:** Todos **Tipo interno:** `74` **Config padrão:** `{"messageId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: removeInformationCardFromMessage messageId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `messageId` | `string` | sim | ID da mensagem que terá o cartão de informações removido. Pode-se utilizar variáveis no conteúdo, exemplo: "{{message_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### requestPushPermission

Envia ao visitante do WebChat V2 (type 26) uma MENSAGEM com um botão que abre o diálogo de notificações do cliente, onde ele pode ativar (subscrever) ou desativar as notificações push e escolher receber comunicações de "Relacionamento" (Utilidade) e/ou "Ofertas" (Marketing).

> Só funciona em atendimentos de fila WebChat V2 QUE POSSUAM um contato associado — pois a subscrição de push e as preferências são salvas NO CONTATO. Se o fluxo não possuir atendimento associado, o atendimento não for WebChat V2 ou não houver contato associado, o elemento é ignorado e o fluxo segue. O estado da subscrição (aceite) é salvo no campo pushreg do contato; as preferências determinam blockutilitiescampaigns (Relacionamento) e blockmarketingcampaigns (Ofertas). Observação: no iPhone, notificações só funcionam quando o WebChat está instalado como app (PWA) na tela de início.

**No editor, escolha:** *Solicitar permissão de notificações* **Disponível em:** Webchat **Tipo interno:** `135` **Config padrão:** `{"bodyText":"","buttonText":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: requestPushPermission bodyText="..." buttonText="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `bodyText` | `string` | sim | Texto exibido no corpo da mensagem, junto ao botão que abre o diálogo de notificações. Pode-se utilizar variáveis no conteúdo, exemplo: "{{body_text}}" |
| `buttonText` | `string` | sim | Texto do botão que abre o diálogo de notificações no WebChat. Pode-se utilizar variáveis no conteúdo, exemplo: "{{button_text}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### generateWebchatMigrationLink

Gera um link EFÊMERO DE USO ÚNICO para MIGRAR o atendimento atual para uma fila WebChat V2 (type 26), e grava a URL gerada numa variável do fluxo. Serve para levar um cliente atendido em outra fila (Cloud API, WAMD, etc.) para o WebChat V2 já reconhecido: quem estiver configurando envia essa URL ao cliente (por mensagem, e-mail, etc.).

> Como funciona: o elemento gera um código curto, aleatório e de uso único, vinculado ao UUID imutável do contato associado ao atendimento e à fila WebChat V2 de destino, e monta a URL no formato https://{dominio}/webchat/getv2?q={fila}&k={codigo}. Ao abrir o WebChat V2 por esse link, o cliente resgata o código pelo websocket (uma única vez) e adota o UUID do contato como sua identidade — assim o atendimento de WebChat V2 já nasce vinculado ao contato correto e, nas próximas aberturas do mesmo navegador, continua reconhecido automaticamente. Só age quando o fluxo POSSUI atendimento associado, o atendimento NÃO é WebChat V2 (senão não há o que migrar) e HÁ um contato associado (chat.fk_contact) — caso contrário o elemento é IGNORADO e o fluxo segue normalmente. A fila de destino informada precisa existir e ser do tipo WebChat V2. O código é de USO ÚNICO: se o link for compartilhado, apenas o PRIMEIRO que abrir realiza o vínculo. A chave também expira conforme a validade configurada (ttlMinutes, padrão 60 minutos). Variáveis criadas automaticamente (varName = nome configurado): varName: a URL de migração gerada (string vazia se o elemento foi ignorado ou houve erro) varName + _key: o código curto gerado (string vazia se não gerado) O fluxo sempre segue para o próximo elemento.

**No editor, escolha:** *Gerar link de migração para WebChat* **Disponível em:** Todos **Tipo interno:** `136` **Config padrão:** `{"queueId":0,"varName":"webchat_migration_link","ttlMinutes":60,"nextElementId":""}`

**Como se escreve:** `meu_rotulo: generateWebchatMigrationLink queueId=0 varName="webchat_migration_link"`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `queueId` | `number` | sim | ID da fila WebChat V2 (type 26) de DESTINO para onde o atendimento será migrado. O editor visual usa um seletor de filas WebChat V2. Aceita variável, exemplo: "{{target_queue_id}}" |
| `varName` | `string` | sim | Nome da variável (sem chaves) onde a URL de migração gerada será armazenada. Também é criada a variável varName + "_key" com o código curto gerado |
| `ttlMinutes` | `number` |  | Validade do link em minutos. Número fixo, não aceita variáveis. Mínimo 1; se inválido, assume 60 |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

## Exemplos de uso

Fluxos completos que usam os elementos deste grupo. Cada exemplo foi compilado pelo próprio sistema antes de entrar aqui.

### Pesquisa de satisfacao na despedida do atendimento

Encerrar o atendimento e enviar ao cliente a pesquisa de satisfacao com um botao de resposta.

1. **`message`** — agradece o contato e informa que o atendimento foi finalizado.
2. **`sendSurveyFormMessage`** — envia a mensagem de pesquisa vinculada ao atendimento atual, com o botao Responder pesquisa e validade de 7 dias.
3. **`terminate`** — encerra o atendimento.

```
despedida: message text="Obrigado pelo contato, {{chat_client_name}}! Seu atendimento {{chat_protocol}} foi finalizado."
convite: sendSurveyFormMessage surveyId=1 text="Sua opiniao e muito importante para melhorarmos. Pode avaliar o atendimento?" buttonText="Responder pesquisa" expirationDays=7
fim: terminate reason="Atendimento finalizado com convite de pesquisa"
```

> **Resultado:** O cliente ve a mensagem de despedida e, logo abaixo, o cartao da pesquisa com o botao Responder pesquisa.

### Link publico de pesquisa, submissao e perguntas ocultas

Gerar o link publico da pesquisa, envia-lo ao cliente e registrar/complementar a resposta com dados internos.

1. **`message`** — avisa que vai gerar o link da pesquisa.
2. **`generateSurveyFormLink`** — gera a URL publica da pesquisa publicada e grava em survey_form_link, vinculando o atendimento ({{chat_id}}) e a fila ({{chat_fila}}).
3. **`message`** — envia o link ao cliente.
4. **`submitSurveyFormResponse`** — registra a resposta direto pelo fluxo, mapeando as perguntas 12 e 13, sem o cliente abrir o link.
5. **`editSurveyFormResponse`** — preenche as perguntas ocultas (nota interna 21 e classificacao 22) da resposta recem-criada.
6. **`terminate`** — encerra o atendimento.

```
inicio: message text="Vou gerar o link da sua pesquisa de satisfacao."
gera: generateSurveyFormLink surveyId=1 varName="survey_form_link" expirationDays=7 chatIdVar="{{chat_id}}" queueIdVar="{{chat_fila}}"
envia: message text="Responda a pesquisa por este link: {{survey_form_link}}"
registra: submitSurveyFormResponse surveyId=1 bindings=[{"fk_question":12,"varExpr":"5"},{"fk_question":13,"varExpr":"Atendimento rapido e resolutivo"}] resultVarName="pesquisa_ok" chatIdVar="{{chat_id}}" queueIdVar="{{chat_fila}}"
ocultas: editSurveyFormResponse responseIdVar="{{pesquisa_ok_response_id}}" bindings=[{"fk_question":21,"valueExpr":"10"},{"fk_question":22,"valueExpr":"Resolvido no primeiro contato"}]
fim: terminate reason="Pesquisa enviada e registrada"
```

> **Resultado:** O cliente recebe o link publico; a resposta e registrada e as perguntas ocultas (nota interna e classificacao) ficam preenchidas para o time.

### Formulario personalizado e fluxo de formularios multi-etapas

Enviar ao visitante do WebChat um formulario personalizado e um fluxo multi-etapas, e apoiar o atendente com formularios.

1. **`message`** — abre a conversa pedindo a atualizacao do cadastro.
2. **`sendForm`** — envia um formulario personalizado ao visitante, com o telefone ja pre-preenchido.
3. **`sendFormFlow`** — envia um fluxo de formularios multi-etapas para completar os dados.
4. **`showFormSync`** — exibe ao atendente o formulario de conferencia e aguarda o preenchimento (ate 300s), gravando o resultado em dados_conferidos.
5. **`showForm`** — mostra ao atendente o fluxo de formularios pre-cadastrado para o ajuste final.
6. **`message`** — agradece e confirma o registro.
7. **`terminate`** — encerra o atendimento.

```
abre: message text="Vamos atualizar seu cadastro, {{chat_client_name}}."
form: sendForm formId=1 bodyText="Toque no botao para preencher seus dados." buttonText="Abrir formulario" headerText="Atualizacao de cadastro" footerText="Leva menos de 1 minuto" preFilledData.telefone="{{chat_client_number}}"
etapas: sendFormFlow flowId=1 bodyText="Agora complete as etapas restantes." buttonText="Continuar"
confere: showFormSync type=0 formId=2 resultVariableName="dados_conferidos" timeout=300
painel: showForm type=2 flowId=1 preFilledData.protocolo="{{chat_protocol}}"
avisa: message text="Obrigado! Registramos suas informacoes."
fim: terminate reason="Cadastro atualizado"
```

> **Resultado:** O visitante preenche o formulario e o fluxo multi-etapas; o atendente confere os dados num formulario antes de finalizar.

### Cartao de informacao exibido e depois removido

Abrir um cartao de informacao para o atendimento, anexa-lo a uma mensagem e remove-lo em seguida.

1. **`addInformationCard`** — adiciona a lateral do atendimento o cartao Resumo do pedido.
2. **`sendInformationCard`** — envia a mensagem de cartao de informacao ao visitante do WebChat V2.
3. **`message`** — orienta o cliente a conferir o cartao.
4. **`showInformationDialog`** — avisa o atendente (sem esperar resposta) de que o cartao foi exibido.
5. **`addInformationCardToMessage`** — anexa um cartao dinamico a mensagem do atendimento.
6. **`removeInformationCardFromMessage`** — remove o cartao anexado aquela mensagem.
7. **`removeInformationCard`** — remove o cartao da lateral do atendimento.
8. **`terminate`** — encerra o atendimento.

```
prepara: addInformationCard type=0 cardId="resumo_pedido" sessionId="{{chat_id}}" sessionName="Resumo do pedido"
mostra: sendInformationCard type=0 cardId="resumo_pedido"
contexto: message text="Confira o resumo do seu pedido no cartao ao lado."
avisaAgente: showInformationDialog title="Cartao exibido" text="O cartao Resumo do pedido foi aberto para o atendimento {{chat_protocol}}."
anexa: addInformationCardToMessage messageId="{{chat_id}}" dynamicCardVarName="{{dynamic_card_data}}"
desanexa: removeInformationCardFromMessage messageId="{{chat_id}}"
remove: removeInformationCard cardId="resumo_pedido" sessionId="{{chat_id}}"
fim: terminate reason="Cartao exibido e removido"
```

> **Resultado:** O cliente ve o cartao ao lado da conversa e o atendente recebe o aviso; ao final o cartao e a anexacao sao removidos.

### WebChat V2: notificacoes push, migracao e confirmacao do atendente

Pedir permissao de notificacao push, gerar o link de migracao para o WebChat V2 e confirmar o encerramento com o atendente.

1. **`requestPushPermission`** — envia ao visitante um botao que abre o dialogo de notificacoes (Relacionamento e Ofertas).
2. **`generateWebchatMigrationLink`** — gera um link efemero de uso unico para migrar o atendimento para a fila WebChat V2 e grava em webchat_migration_link (validade 60 min).
3. **`message`** — envia o link de migracao ao cliente.
4. **`showConfirmationDialogSync`** — pergunta ao atendente se pode encerrar e grava a resposta em migracao_confirmada.
5. **`terminate`** — encerra o atendimento.

```
push: requestPushPermission bodyText="Quer receber o andamento do seu pedido por notificacao?" buttonText="Ativar notificacoes"
gera: generateWebchatMigrationLink queueId=26 varName="webchat_migration_link" ttlMinutes=60
envia: message text="Continue seu atendimento pelo nosso WebChat: {{webchat_migration_link}}"
confirma: showConfirmationDialogSync title="Confirmar migracao" text="O cliente foi convidado a migrar para o WebChat V2. Podemos encerrar este atendimento?" cancelButtonText="Nao" confirmButtonText="Sim" confirmButtonColor="success" resultVariableName="migracao_confirmada" timeout=300
fim: terminate reason="Convidado a migrar para o WebChat V2"
```

> **Resultado:** O visitante ativa (ou nao) as notificacoes, recebe o link de migracao e o atendente confirma o encerramento.

---

# Integrações, webhooks e extensões

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-integracoes.html*

**Resumo.** Conversar com sistemas externos e com extensões instaladas. (5 elementos)

Conversar com sistemas externos e com extensões instaladas.

| Elemento | O que faz |
|---|---|
| request | Envia uma requisição HTTP para um servidor externo. O resultado da requisição é salvo em variáveis e pode ser utilizado em outras partes do |
| webhookReply | Define a resposta que será enviada quando o fluxo estiver sendo executado como resultado de uma captura de webhook. |
| publishToExtension | Publica uma mensagem no CANAL de uma INSTALAÇÃO DE EXTENSÃO, entregue em tempo real às telas dos usuários de destino. Serve para o fluxo avi |
| generateQrCode | Gera um código QR a partir de um texto e salva o ID do arquivo gerado em uma variável. |
| sendWebappMessage | Envia ao cliente do atendimento atual uma MENSAGEM COM O LINK de um webapp instalado nesta instância — uma aplicação web de um parceiro que |

### request

Envia uma requisição HTTP para um servidor externo. O resultado da requisição é salvo em variáveis e pode ser utilizado em outras partes do fluxo de execução.

> É feito um parse no retorno da requisição, se este for do tipo JSON ou multipart/form-data, o resultado é convertido para objeto JavaScript e disponibilizado em uma variável. As seguintes variáveis são criadas automaticamente: varPrefix + _httpStatus: Código de status da resposta da requisição. Exemplo de nome final da varíavel com prefixo: "req_response_httpStatus" varPrefix + _rawBody: Corpo bruto da resposta da requisição. Exemplo de nome final da varíavel com prefixo: "req_response_rawBody" varPrefix + _parsedBody: Corpo da resposta da requisição convertido para objeto JavaScript quando possível. Exemplo de nome final da varíavel com prefixo: "req_response_parsedBody" Adicionalmente, se o tipo de resposta (expectedContentType) estiver configurado para 2 (salvar como arquivo), também é criada a variável varPrefix + _fileId com o ID do arquivo gerado com o resultado da requisição.

**No editor, escolha:** *Requisição HTTP* **Disponível em:** Todos **Tipo interno:** `12` **Config padrão:** `{"varPrefix":"","dataType":"json","method":"get","retrys":0,"url":"","data":{},"testData":{},"numberFields":[],"dataRaw":"","headers":{},"testHeaders":{},"timeout":0,"expectedContentType":0,"textResponseVariable":"","nextElementId":"","textPreProcessor":0,"textPreProcessorSeparator":"","textPostProcessorSeparator":""}`

**Como se escreve:** `meu_rotulo: request dataType="json" method="get" url="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `varPrefix` | `string` |  | Prefixo das variáveis que receberão o resultado da requisição. Exemplo: "req_response". Todas as variáveis criadas por esse elemento durante a requisição terão esse prefixo. |
| `dataType` | `"json" \| "jsonraw" \| "urlencoded"` | sim | Tipo de conteúdo da requisição |
| `method` | `"get" \| "post" \| "put" \| "delete" \| "patch"` | sim | Método HTTP que será utilizado para fazer a requisição, |
| `retrys` | `number` |  | Número de tentativas de requisição antes de considerar que a requisição falhou. Se 0 ou negativo, apenas uma única tentativa será realizada. |
| `url` | `string` | sim | URL completa da requisição. Pode-se utilizar variáveis no conteúdo, exemplo: "{{url}}"} |
| `data` | `{ [key: string]: any }` |  | Dados que serão enviados na requisição. A chave da propriedade será o nome do campo que será enviado na requisição. Pode-se utilizar variáveis no conteúdo, porém não como chave, exemplo: {"name": "{{field_name}}", "document": "{{field_document}}"}. Esse campo só é utilizado caso o contentType seja json ou urlencoded. Os dados aqui serão convertidos para o formato adequado antes do envio. Para requisições GET essa propriedade será ignorada, os parâmetros devem ser passados via query params na URL. |
| `testData` | `{ [key: string]: any }` |  | Dados que serão enviados na requisição de testes, onde variáveis não estão disponíveis e não está em produção. As chaves devem ser as mesmas do sentData porém com dados de teste da requisição, se houverem |
| `numberFields` | `string[]` |  | Lista com as propriedades do sentData e sentDataTestData que devem ser tratadas como campos numéricos e convertidas para número antes de enviar |
| `dataRaw` | `string` |  | Dados brutos que serão enviados na requisição. Pode-se utilizar variáveis no conteúdo, exemplo: '{"name": "{{field_name}}", "value": "{{field_value}}"}'. Esse campo só é utilizado caso o contentType seja jsonraw. |
| `headers` | `{ [key: string]: any }` |  | Headers da requisição: objeto em que a chave é o nome do cabeçalho e o valor é o conteúdo. Pode-se utilizar variáveis no valor, porém não no nome, exemplo: {"Authorization": "Bearer {{token}}", "X-Pedido": "{{pedido_id}}"} |
| `testHeaders` | `{ [key: string]: any }` |  | Cabeçalhos que serão enviados na requisição de testes, onde variáveis não estão disponíveis e não está em produção. As chaves devem ser as mesmas do headersData porém com dados de teste da requisição, se houverem |
| `timeout` | `number` |  | Tempo limite para a requisição. Após esse tempo, a requisição será cancelada e considerada como falha. Se 0 ou negativo, o limite padrão de 10 segundos será utilizado. |
| `expectedContentType` | `0 \| 1 \| 2` |  | Tipo de conteúdo esperado na resposta da requisição. 0 - JSON, 1 - Somente texto, 2 - Binário, salvar como arquivo |
| `textResponseVariable` | `string` |  | Variável onde será salvo o resultado da requisição caso o expectedContentType seja 1 (somente texto). Adicionar somente o nome da variável, sem o prefixo: o texto fica em varPrefix + "_" + textResponseVariable (vazio = varPrefix + "_body"). Exemplo: "response_text" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado após a requisição ser concluída |

### webhookReply

Define a resposta que será enviada quando o fluxo estiver sendo executado como resultado de uma captura de webhook.

**No editor, escolha:** *Resposta do webhook* **Disponível em:** Todos **Tipo interno:** `93` **Config padrão:** `{"httpStatus":200,"contentType":"application/json","content":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: webhookReply httpStatus=200 contentType="application/json" content="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `httpStatus` | `number` | sim | Código de status HTTP da resposta. Exemplos: 200, 301, 302, 400, 401, 403, 404, 500 |
| `contentType` | `string` | sim | Tipo de conteúdo da resposta (Content-Type). Exemplos: "application/json", "text/html", "text/plain" |
| `content` | `string` | sim | Conteúdo da resposta do webhook. Pode-se utilizar variáveis no conteúdo, exemplo: "{{response_body}}" |

### publishToExtension

Publica uma mensagem no CANAL de uma INSTALAÇÃO DE EXTENSÃO, entregue em tempo real às telas dos usuários de destino. Serve para o fluxo avisar a interface de uma extensão de que algo aconteceu no servidor — por exemplo "o título foi pago, busque os dados de novo".

> O canal é de MELHOR ESFORÇO e sem retenção de nenhuma espécie: não há ordenação garantida, não há entrega para quem está desconectado, não há repetição e não há confirmação. Quem só começar a ouvir depois da publicação simplesmente não recebe aquela mensagem — a extensão precisa saber buscar o estado atual por conta própria. O ALVO É OBRIGATÓRIO e nunca assume "todos": publicar sem alvo seria transformar uma mensagem dirigida a um usuário em difusão para a instância inteira. Formatos aceitos: "user:{id}" (um usuário), "users:[1,2,3]" (vários), "type:agent" | "type:supervisor" | "type:admin" (por perfil), "queue:{id}" (quem atende ou supervisiona a fila), "group:{id}" (quem está no grupo) e "all" (todos, escolha explícita). A entrega respeita a permissão: só recebe a mensagem quem já recebe aquela instalação da extensão, conforme os filtros configurados na instalação. O PAYLOAD DEVE LEVAR IDENTIFICADORES, NUNCA DADOS. A mensagem atravessa a fronteira de permissão e o servidor não interpreta o conteúdo para filtrar nada: publique {"pedidoId": 4471} e deixe que cada tela busque o pedido com a permissão de quem está logado. Publicar o pedido inteiro entregaria a usuários diferentes um conteúdo que talvez nenhum deles pudesse ver. O tamanho é limitado a 4 KB, justamente para tornar desconfortável publicar dados. Há limite de taxa por instalação. O estouro repetido desliga o canal daquela instalação (disjuntor), e a extensão deixa de receber até que alguém rearme o canal na tela de administração de extensões. Não publique dentro de laços nem a cada mensagem recebida. O elemento nunca interrompe o fluxo: alvo vazio, instalação inexistente, JSON inválido no payload ou recusa do canal são registrados na depuração da automação e o fluxo segue para o próximo elemento.

**No editor, escolha:** *Publicar no canal da extensão* **Disponível em:** Todos **Tipo interno:** `137` **Config padrão:** `{"installId":"","topic":"","target":"","payload":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: publishToExtension installId="..." topic="..." target="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `installId` | `string` | sim | ID da INSTALAÇÃO da extensão (não o id do manifest) que receberá a publicação. O editor visual lista as extensões instaladas nesta instância. Aceita variável, exemplo: "{{extension_install_id}}". Vazio ou inexistente: nada é publicado e o fluxo segue |
| `topic` | `string` | sim | Nome do tópico, definido pela própria extensão, exemplo: "titulo-pago". O servidor coloca a instalação no espaço de nomes automaticamente. Pode-se utilizar variáveis no conteúdo |
| `target` | `string` | sim | Quem recebe. NUNCA assume "todos" — vazio significa não publicar. Formatos: "user:{id}", "users:[1,2,3]", "type:agent", "type:supervisor", "type:admin", "queue:{id}", "group:{id}" ou "all". Pode-se utilizar variáveis, exemplo: "user:{{chat_agent_id}}". Só recebe quem já recebe a instalação da extensão pelos filtros configurados |
| `payload` | `string` |  | Conteúdo da mensagem, escrito como TEXTO JSON e podendo conter variáveis, exemplo: {"pedidoId": {{order_id}}}. LEVE IDENTIFICADORES, NUNCA DADOS: quem recebe deve buscar o conteúdo com a própria permissão. Máximo de 4 KB. Vazio equivale a um objeto vazio. JSON inválido após a substituição das variáveis não publica e é registrado na depuração |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### generateQrCode

Gera um código QR a partir de um texto e salva o ID do arquivo gerado em uma variável.

**No editor, escolha:** *Gerar QR Code* **Disponível em:** Todos **Tipo interno:** `106` **Config padrão:** `{"content":"","resultVariableName":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: generateQrCode content="..." resultVariableName="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `content` | `string` | sim | Conteúdo que será codificado no QR Code. Pode-se utilizar variáveis no conteúdo, exemplo: "{{qr_content}}" |
| `resultVariableName` | `string` | sim | Nome da variável que receberá o ID do arquivo gerado. Adicionar somente o nome da variável, sem chaves. Exemplo: "qrcode_file_id" |

### sendWebappMessage

Envia ao cliente do atendimento atual uma MENSAGEM COM O LINK de um webapp instalado nesta instância — uma aplicação web de um parceiro que o cliente abre no navegador do celular. Não é o "app web" do catálogo nem uma extensão do painel. O webapp e tudo o que ele pode fazer (ler/gravar contato, oportunidades e carrinho; executar automações) são definidos na INSTALAÇÃO (Configurações > Webapps instalados): o elemento só escolhe QUAL instalação enviar (webappId, ID literal — descubra com get_system_data ["webapps"]).

> A cada execução é gerada uma CHAVE TEMPORÁRIA NOVA, vinculada a ESTE atendimento e ao contato dele, que vai dentro do link. Com ela a página age sempre neste atendimento, nunca em outro. A chave vale pelo tempo definido na instalação (contado da emissão); se o atendimento for encerrado antes, ela segue valendo até esse prazo, mas SOMENTE PARA LEITURA (modo consulta: escrever ou executar automação é recusado; reabrir o atendimento cria outro atendimento e exige um link novo). Se a instalação não concede nenhuma comunicação (o webapp é só uma página), NÃO é gerada chave e o link é o da página no endereço desta instância, sem chave. O link abre NO DOMÍNIO desta instância (o cliente vê o endereço da própria empresa, não o da CDN); a página roda isolada (sandbox) e nada que ela guarda no aparelho persiste. O link e a chave NUNCA são gravados em variável (só o resultado do envio, ver abaixo): isso os mantém fora de requisições HTTP, código, do assistente de IA e da depuração. Atenção: o link fica na mensagem enviada e, portanto, no histórico da conversa; por isso a chave é curta, nova a cada envio e revogável na instalação. Entrega conforme o canal (mesma regra do sendSurveyFormMessage): - Filas que suportam botão de URL (WhatsApp MD, WhatsApp Cloud API, Baileys, WhatsMeow, Telegram, Facebook, Instagram oficial, WebChat V1/V2, Smarte e Genérica 2): texto + botão de URL, com o nome do webapp como título do cartão onde o canal o exige. Na fila Telegram híbrida o botão só é usado dentro da janela do bot; fora dela vai o texto com o link. - Demais filas (ex.: Dialog360, Gupshup, Instagram não oficial, e-mail): o texto com o link no fim. JANELA DE 24 H: nos canais que só aceitam mensagem livre dentro da janela de 24 horas (WhatsApp Cloud API, Facebook, Instagram oficial, Dialog360, Smarte, Gupshup), se a janela estiver FECHADA a mensagem NÃO é enviada e o fluxo segue com varName + "_error" = WINDOW_CLOSED. Este elemento não envia modelo (template) aprovado — quando a janela pode estar fechada, use antes um modelo. Exige atendimento REAL de canal de texto: sem atendimento, em atendimento fictício (automações de CRM, ticket, pesquisa), em ligação ou em URA telefônica o elemento é ignorado (NO_CHAT ou CALL_CHAT). Na aba "Testar" a mensagem é enviada e a chave gerada é SOMENTE LEITURA. VARIÁVEIS (varName é opcional e serve de prefixo; ambas são sempre reinicializadas): varName + "_sent" = 1 se a mensagem foi entregue ao canal (não garante que o cliente a leu) ou 0; varName + "_error" = "" ou um destes códigos: NO_CHAT, CALL_CHAT, CHAT_ENDED, WEBAPPS_DISABLED, WEBAPP_NOT_FOUND, WEBAPP_DISABLED, WEBAPP_MISMATCH, ENTRY_UNAVAILABLE, WINDOW_CLOSED, KEY_UNAVAILABLE, KEY_RATE_LIMITED, LOOP_GUARD, SEND_FAILED. O elemento nunca interrompe o fluxo por erro: segue sempre pelo caminho único de saída. TRAVAS: webappAppId precisa bater com o webapp da instalação (senão WEBAPP_MISMATCH e nada é enviado); se ESTE fluxo foi disparado pelo próprio webapp (variável webapp_install_id igual à instalação), o elemento não reenvia o link (LOOP_GUARD); no máximo 10 links por hora por atendimento e webapp (KEY_RATE_LIMITED). Automações que o webapp pode executar são escolhidas na instalação, não aqui — e recebem as variáveis da categoria "webapp" (automations_get_variables).

**No editor, escolha:** *Enviar webapp* **Disponível em:** Todos **Tipo interno:** `150` **Config padrão:** `{"webappId":0,"webappAppId":"","text":"","buttonText":"Abrir","nextElementId":"","varName":""}`

**Como se escreve:** `meu_rotulo: sendWebappMessage webappId=0 webappAppId="..." text="..." buttonText="Abrir"`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `webappId` | `number` | sim | ID numérico (maior que 0) da INSTALAÇÃO do webapp nesta instância — descubra com get_system_data ["webapps"]. Utilize o ID literal: não aceita variáveis |
| `webappAppId` | `string` | sim | Identificador global do webapp no formato "fornecedor.nome" (ex.: "acme.pedidos"), exatamente como get_system_data ["webapps"] mostra para esse webappId. É uma trava: se o webappId apontar para a instalação de OUTRO webapp (fluxo restaurado de um backup ou copiado de outra instância), a mensagem NÃO é enviada e o fluxo segue com WEBAPP_MISMATCH |
| `text` | `string` | sim | Texto da mensagem enviada junto com o botão; não pode ser vazio. Pode-se utilizar variáveis no conteúdo, exemplo: "{{general_salutation}}! Acompanhe seu pedido". Se as variáveis resultarem em texto vazio na execução, é usado o nome do webapp. Cortado em 1024 caracteres |
| `buttonText` | `string` | sim | Texto do botão, entre 1 e 20 caracteres. Padrão "Abrir". Pode-se utilizar variáveis no conteúdo; o texto resolvido é cortado em 20 caracteres |
| `varName` | `string` |  | Prefixo opcional das variáveis de RESULTADO: varName + "_sent" recebe 1 se a mensagem foi entregue ao canal ou 0, e varName + "_error" recebe "" ou o código do motivo. O link e a chave NUNCA são gravados em variável. Só letras sem acento, números e _, começando por letra ou _, até 80 caracteres; nem o nome nem os derivados podem ser variável de sistema. Exemplo: "webapp_envio" |

## Exemplos de uso

Fluxos completos que usam os elementos deste grupo. Cada exemplo foi compilado pelo próprio sistema antes de entrar aqui.

### Consultar uma API externa, decidir pelo status e avisar a extensao

Consultar o status de um pedido numa API externa, ramificar pelo codigo HTTP e publicar o resultado no canal de uma extensao instalada.

1. **`request`** — faz um GET no endpoint externo e guarda a resposta em variaveis com o prefixo pedido (pedido_status, pedido.*).
2. **`varCondition`** — ramifica por expressao: se pedido_status == 200 segue o caminho de sucesso, senao o de falha.
3. **`message`** — confirma ao cliente que o pedido foi consultado.
4. **`publishToExtension`** — publica no canal da extensao painel-pedidos, no topico pedido_atualizado, avisando os agentes para recarregar os dados.
5. **`terminate`** — encerra o atendimento pelos dois caminhos.

```
consulta: request dataType="json" method="get" url="https://api.exemplo.com/pedidos/{{chat_protocol}}" varPrefix="pedido"
checa: varCondition {
  case ok conditionOperator="expression" conditionValue="pedido_status == 200" {
    bom: message text="Seu pedido foi consultado com sucesso."
    avisa: publishToExtension installId="painel-pedidos" topic="pedido_atualizado" target="type:agent" payload="{\"chatId\": \"{{chat_id}}\"}"
    f1: terminate reason="Pedido consultado"
  }
  else {
    ruim: message text="Nao consegui consultar seu pedido agora. Vou encaminhar para um atendente."
    f2: terminate reason="Falha na consulta"
  }
}
```

> **Resultado:** Se a API responde 200, o cliente ve a confirmacao e a extensao painel-pedidos recebe o aviso; senao o cliente e orientado.

### Responder a um webhook com JSON e gerar QR Code de um link

Responder a uma captura de webhook com um JSON de confirmacao e gerar o QR Code de um link de acompanhamento.

1. **`webhookReply`** — define a resposta HTTP enviada a quem chamou o webhook: status 200 e um JSON de confirmacao com o protocolo.
2. **`generateQrCode`** — gera o QR Code do link de acompanhamento e guarda o ID do arquivo em qrcode_file_id.
3. **`message`** — avisa o cliente que o QR Code foi enviado.
4. **`terminate`** — encerra o atendimento.

```
responde: webhookReply httpStatus=200 contentType="application/json" content="{\"status\":\"ok\",\"protocolo\":\"{{chat_protocol}}\"}"
qrcode: generateQrCode content="https://exemplo.com/acompanhar/{{chat_protocol}}" resultVariableName="qrcode_file_id"
envia: message text="Segue o QR Code para acompanhar seu pedido."
fim: terminate reason="Webhook respondido e QR Code gerado"
```

> **Resultado:** Quem chamou o webhook recebe o JSON {"status":"ok",...} e o cliente recebe o QR Code do link de acompanhamento.

---

# Tarefas, instâncias e administração

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/automacoes-admin.html*

**Resumo.** Tarefas internas e elementos exclusivos de revenda (parceiro). (12 elementos)

Tarefas internas e elementos exclusivos de revenda (parceiro).

| Elemento | O que faz |
|---|---|
| createTask | Criar uma nova tarefa no sistema. |
| markTaskAsDone | Marca uma tarefa como concluída. |
| searchInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. |
| createInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. |
| editInstanceContactDetails | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. |
| markInstanceForExclusion | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. |
| reactivateInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. |
| blockInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. |
| unblockInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. |
| restartInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. |
| restartInstanceContainer | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. |
| updateInstance | Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema. |

### createTask

Criar uma nova tarefa no sistema.

**No editor, escolha:** *Criar tarefa* **Disponível em:** Todos **Tipo interno:** `34` **Config padrão:** `{"dueDate":0,"action":0,"associateToCurrentContact":false,"selectionMode":0,"responsibleId":"","responsiblesIds":[],"opportunityId":"","watchersIds":[],"title":"","description":"","checklist":[],"tags":[],"nextElementId":""}`

**Como se escreve:** `meu_rotulo: createTask action=0 title="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `dueDate` | `dueDateType` |  | Prazo para conclusão da tarefa |
| `action` | `number` | sim | Ação associada a tarefa. 0 - Nenhuma ação, 1 - Ligação, 2 - Chat, 3 - Reunião. Esse campo também pode receber o ID de uma ação personalizada cadastrada no sistema. |
| `associateToCurrentContact` | `boolean` |  | Se true, a tarefa será associada ao contato atual do atendimento. |
| `selectionMode` | `0 \| 1` |  | Usuários selecionados a partir de uma lista, cujos IDs ficam salvos na lista responsiblesIds, 0 - Um único usuário especificado pela variável responsibleId |
| `responsibleId` | `string` |  | ID do responsável. Pode-se utilizar variáveis no conteúdo, exemplo: "{{user_id}}". Só é utilizando caso selectionMode seja 0. |
| `responsiblesIds` | `string[]` |  | Lista de IDs dos responsáveis pela tarefa. Não se pode utilizar variáveis. Só é utilizando caso selectionMode seja 1. Ao menos um responsável deve ser informado. |
| `opportunityId` | `string` |  | ID da oportunidade associada a tarefa, se houver. Pode-se utilizar variáveis no conteúdo, exemplo: "{{opportunity_id}}". Se não houver oportunidade associada, informar 0. |
| `watchersIds` | `string[]` |  | Lista de IDs dos observadores da tarefa. Pode-se utilizar variáveis no conteúdo, exemplo: ["{{user_id}}"] |
| `title` | `string` | sim | Título da tarefa. Pode-se utilizar variáveis no conteúdo, exemplo: "{{task_title}}" |
| `description` | `string` |  | Descrição da tarefa. Pode-se utilizar variáveis no conteúdo, exemplo: "{{task_description}}" |
| `checklist` | `CheckListItem[]` |  | Lista de itens do checklist da tarefa, se houver. |
| `tags` | `string[]` |  | Lista de IDs das etiquetas associadas da tarefa. Pode-se utilizar variáveis no conteúdo, exemplo: ["{{tag_id}}"] |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |
| `id` | `string` | sim | ID do item do checklist |
| `title` | `string` | sim | Título do item do checklist. Pode-se utilizar variáveis no conteúdo, exemplo: "{{checklist_item_title}}" |
| `checked` | `boolean` |  | Se true, o item do checklist está marcado como concluído |

### markTaskAsDone

Marca uma tarefa como concluída.

**No editor, escolha:** *Marcar tarefa como concluída* **Disponível em:** Todos **Tipo interno:** `67` **Config padrão:** `{"taskId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: markTaskAsDone taskId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `taskId` | `string` | sim | ID da tarefa que será marcada como concluída. Pode-se utilizar variáveis no conteúdo, exemplo: "{{task_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### searchInstance

Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema.

> Busca uma instância de cliente na base de dados do sistema e disponibiliza seus dados em duas variáveis. A primeira prefixo_list é uma variável do tipo lista, com os objetos de todas as instâncias encontradas, conforme documentação das variáveis de instância. A segunda prefixo_count é uma variável do tipo número, com a quantidade de instâncias encontradas. Em ambas "prefixo" é um prefixo que deve ser informado na configuração do elemento.

**No editor, escolha:** *Buscar instância* **Disponível em:** Todos **Tipo interno:** `55` **Config padrão:** `{"searchField":"id","searchValue":"","resultVariablePrefix":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: searchInstance searchField="id" searchValue="..." resultVariablePrefix="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `searchField` | `"id" \| "document" \| "name"` | sim | Campo que será utilizado para buscar a instância. id - ID da instância, document - Documento da instância, name - Nome da instância |
| `searchValue` | `string` | sim | Valor que será utilizado para buscar a instância. Esse valor será comparado com o valor do campo especificado em searchField. Pode-se utilizar variáveis no conteúdo, exemplo: "{{search_value}}" |
| `resultVariablePrefix` | `string` | sim | Prefixo que será utilizado para nomear as variáveis que receberão os resultados da busca. Adicionar somente o prefixo, sem chaves. Exemplo: "instance" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### createInstance

Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema.

> Cria uma nova instância de cliente no sistema. ASSOCIAÇÃO A PARCEIRO (partnerId): disponível SOMENTE quando o painel de parceiros opera em modo frota gerida (loadPartnersOnly) — nesse modo, informe o ID do parceiro ao qual a instância será associada (use automations_get_system_data ["partners"] para listar os IDs válidos); o provisionamento (servidor, domínio, DNS) continua no parceiro do painel. Parceiro inexistente falha a criação; fora do modo o campo é ignorado. Ao fim da criação a senha de fábrica do admin da instância nova é trocada por uma aleatória e entregue ao painel, que a exibe uma única vez no diálogo de criação. Quando existe automação de criação configurada no painel, a senha chega também na variável instance_adminpassword do atendimento fictício dessa automação — é o único lugar de onde um fluxo consegue lê-la. Cria as variáveis: - prefixo_result com o resultado da criação, tendo 1 para caso a criação tenha sido criada com sucesso e 0 caso tenha havido falha. - prefixo_message com a mensagem de erro, caso tenha havido falha. - prefixo_instance com o objeto da instância criada, caso tenha sido criada com sucesso. Em todas "prefixo" é um prefixo que deve ser informado na configuração do elemento.

**No editor, escolha:** *Criar instância* **Disponível em:** Todos **Tipo interno:** `56` **Config padrão:** `{"instance":{"name":"","document":"","planId":"","contact":{"clientName":"","contactName1":"","contactPhone1":"","contactMail1":"","contactName2":"","contactPhone2":"","contactMail2":""}},"resultVariablePrefix":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: createInstance instance={...}`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `instance` | `InstanceConfig` | sim | Dados para criação da instância |
| `resultVariablePrefix` | `string` |  | Prefixo que será utilizado para nomear as variáveis que receberão os resultados da criação. Adicionar somente o prefixo, sem chaves. Exemplo: "instance" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |
| `name` | `string` |  | Nome da instância. Essa informação é obrigatória. |
| `document` | `string` |  | Documento da instância. Essa informação é obrigatória. |
| `planId` | `string` |  | ID do plano contratado para a instância. Essa informação é obrigatória. |
| `contact` | `InstanceContactConfig` |  | Dados de contato da instância. Essa informação é opcional |
| `clientName` | `string` |  | Nome do cliente associado à instância. Opcional. |
| `contactName1` | `string` |  | Nome do contato 1 associado à instância. Opcional. |
| `contactPhone1` | `string` |  | Telefone do contato 1 associado à instância. Opcional. |
| `contactMail1` | `string` |  | Email do contato 1 associado à instância. Opcional. |
| `contactName2` | `string` |  | Nome do contato 2 associado à instância. Opcional. |
| `contactPhone2` | `string` |  | Telefone do contato 2 associado à instância. Opcional. |
| `contactMail2` | `string` |  | Email do contato 2 associado à instância. Opcional. |

### editInstanceContactDetails

Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema.

> Edita os dados de contato de uma instância de cliente no sistema.

**No editor, escolha:** *Editar detalhes de contato da instância* **Disponível em:** Todos **Tipo interno:** `57` **Config padrão:** `{"instanceId":"","contact":{"clientName":"","contactName1":"","contactPhone1":"","contactMail1":"","contactName2":"","contactPhone2":"","contactMail2":""},"nextElementId":""}`

**Como se escreve:** `meu_rotulo: editInstanceContactDetails instanceId="..." contact={...}`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `instanceId` | `string` | sim | ID da instância que terá seus dados de contato editados. Pode-se utilizar variáveis no conteúdo, exemplo: "{{instance_id}}" |
| `contact` | `InstanceContactConfig` | sim | Dados de contato da instância. Essa informação é opcional |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### markInstanceForExclusion

Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema.

> Marca uma instância de cliente para exclusão do sistema. Significa que o cliente cancelou o contrato e a instância será excluída do sistema em um prazo determinado. A instância será efetivamente cancelada e excluída conforme o prazo de aviso prévio previsto no plano contratado, nenhum prazo necessita ser informado aqui.

**No editor, escolha:** *Marcar instância para exclusão* **Disponível em:** Todos **Tipo interno:** `58` **Config padrão:** `{"instanceId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: markInstanceForExclusion instanceId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `instanceId` | `string` | sim | ID da instância que será marcada para exclusão. Pode-se utilizar variáveis no conteúdo, exemplo: "{{instance_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### reactivateInstance

Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema.

> Reativa uma instância de cliente que foi marcada para exclusão porém ainda não foi efetivamente cancelada e excluída.

**No editor, escolha:** *Reativar instância* **Disponível em:** Todos **Tipo interno:** `59` **Config padrão:** `{"instanceId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: reactivateInstance instanceId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `instanceId` | `string` | sim | ID da instância que será reativada. Pode-se utilizar variáveis no conteúdo, exemplo: "{{instance_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### blockInstance

Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema.

> Bloqueia uma instância de cliente no sistema. Significa que o cliente não poderá mais acessar o sistema até que a instância seja desbloqueada. Pode ser utilizado por exemplo para bloquear clientes inadimplentes.

**No editor, escolha:** *Bloquear instância* **Disponível em:** Todos **Tipo interno:** `60` **Config padrão:** `{"instanceId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: blockInstance instanceId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `instanceId` | `string` | sim | ID da instância que será bloqueada. Pode-se utilizar variáveis no conteúdo, exemplo: "{{instance_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### unblockInstance

Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema.

> Desbloqueia uma instância de cliente que foi bloqueada anteriormente.

**No editor, escolha:** *Desbloquear instância* **Disponível em:** Todos **Tipo interno:** `61` **Config padrão:** `{"instanceId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: unblockInstance instanceId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `instanceId` | `string` | sim | ID da instância que será desbloqueada. Pode-se utilizar variáveis no conteúdo, exemplo: "{{instance_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### restartInstance

Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema.

> Reinicia o serviço de uma instância de cliente no sistema. Podendo ser utilizado para reiniciar o serviço de um cliente que esteja com problemas de acesso. Esse elemento reinicia o serviço, porém não reinicia o container, sendo um reinício mais rápido e simples.

**No editor, escolha:** *Reiniciar instância* **Disponível em:** Todos **Tipo interno:** `62` **Config padrão:** `{"instanceId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: restartInstance instanceId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `instanceId` | `string` | sim | ID da instância que terá seu serviço reiniciado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{instance_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### restartInstanceContainer

Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema.

> Reinicia o container de uma instância de cliente no sistema. Podendo ser utilizado para reiniciar o container de um cliente que esteja com problemas de acesso. Esse elemento reinicia o container, sendo um mais lento, que reinícia inclusive o sistema operacional associado à instância do cliente.

**No editor, escolha:** *Reiniciar container da instância* **Disponível em:** Todos **Tipo interno:** `63` **Config padrão:** `{"instanceId":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: restartInstanceContainer instanceId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `instanceId` | `string` | sim | ID da instância que terá seu container reiniciado. Pode-se utilizar variáveis no conteúdo, exemplo: "{{instance_id}}" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

### updateInstance

Esse elemento só está disponível em instâncias especiais de parceiros que realizam a revenda do sistema.

> Atualiza o plano e os extras contratados de uma instância de cliente no sistema. SEMÂNTICA DE CAMPOS: só o que for explicitamente configurado é enviado — todo campo deixado em branco (ou que resolva para vazio) NÃO altera a instância, que mantém o valor que já tinha. Isso vale inclusive para o plano: planId vazio atualiza apenas os extras, mantendo o plano atual. Extras numéricos — agentes extras, espaço de armazenamento em GB, filas de WhatsApp extras, supervisores/administradores extras, licenças de suporte remoto, ramais e espaço de gravação da telefonia simplificada: informe um número; valor que não é número é ignorado e registrado na depuração. Alguns extras dependem do plano: extra que o plano não permite fica em 0 e instância em período de avaliação não acumula espaço extra. Recursos liga/desliga (IA, IA premium, relatório personalizado, grupos, gestão do MCP, desabilitar CRM/tickets/pesquisas): informe 1/true/sim para ativar, 0/false/não para desativar, ou deixe vazio para não alterar. IA e IA premium só são aplicadas se o plano da instância permitir — com plano sem permissão, o recurso fica desligado (o valor enviado é descartado); relatório personalizado é um recurso contratado da instância. Telefonia simplificada: pbxExtensions com 2 ou mais ramais ativa (exige plano que permita telefonia simplificada e instância sem PABX dedicado), 0 desativa — e ao desativar zera também o espaço extra de gravação; pbxExtraQuota é o espaço extra de gravação de chamadas, em GB. CONFIGURAÇÕES EXTRAS (extraConfig): disponível SOMENTE com o painel de parceiros em modo frota gerida (loadPartnersOnly) — recebe um objeto JSON gravado por cima de toda a configuração da instância (é a última camada da geração dela, sobrepõe o que plano/parceiro/servidor definirem), permitindo ligar e desligar chaves extras. extraConfigMode define append (mescla raso sobre o atual — chaves de primeiro nível; objetos aninhados são substituídos inteiros; padrão) ou replace (substitui o objeto inteiro). Fora do modo o campo é ignorado com aviso na depuração; JSON inválido, que não seja um objeto ou que contenha chaves de protótipo (__proto__/constructor/prototype) é limpo/preservado com aviso. A atualização pode falhar por regras do plano (ex.: agentes/supervisores/filas abaixo do que já está em uso, mínimo de 2 ramais, plano não permitido); nessas falhas prefixo_result vale 0 e prefixo_message traz o motivo. Falhas na aplicação (regras do plano, erro inesperado da chamada ou do extraConfig) escrevem prefixo_result 0 e juntam os motivos em prefixo_message; erros que impedem o elemento de rodar (instância não encontrada, prefixo de variável ausente) são registrados apenas na depuração e o fluxo segue sem escrever as variáveis. Cria as variáveis: - prefixo_result com o resultado da atualização, tendo 1 para caso a atualização tenha sido aplicada com sucesso (inclusive quando não havia nada a alterar) e 0 caso tenha havido falha. - prefixo_message com a mensagem de erro, caso tenha havido falha.

**No editor, escolha:** *Atualizar instância* **Disponível em:** Todos **Tipo interno:** `64` **Config padrão:** `{"instanceId":"","planId":"","extraAgents":"","extraStorage":"","resultVariablePrefix":"","nextElementId":""}`

**Como se escreve:** `meu_rotulo: updateInstance instanceId="..."`

**Saídas e ramos:** nextElementId → a seta `-> destino` (ou a queda para o elemento escrito logo abaixo)

| Campo | Tipo | Obrig. | Descrição |
|---|---|---|---|
| `instanceId` | `string` | sim | ID da instância que terá seus dados atualizados. Pode-se utilizar variáveis no conteúdo, exemplo: "{{instance_id}}" |
| `planId` | `string` |  | ID do plano a contratar para a instância. Pode-se utilizar variáveis no conteúdo, exemplo: "{{plan_id}}". Deixe vazio para manter o plano atual e atualizar apenas os extras. |
| `extraAgents` | `string` |  | Agentes extras contratados para a instância. Número; pode-se utilizar variáveis, exemplo: "{{extra_agents}}". Vazio mantém o valor atual. |
| `extraStorage` | `string` |  | Espaço de armazenamento extra, em GB. Número; pode-se utilizar variáveis, exemplo: "{{extra_storage}}". Vazio mantém o valor atual. |
| `resultVariablePrefix` | `string` |  | Prefixo que será utilizado para nomear as variáveis que receberão os resultados da atualização. Adicionar somente o prefixo, sem chaves. Exemplo: "instance" |
| `nextElementId` | `string` |  | ID do próximo elemento no fluxograma que será executado |

## Exemplos de uso

Fluxos completos que usam os elementos deste grupo. Cada exemplo foi compilado pelo próprio sistema antes de entrar aqui.

### Tarefa de acompanhamento ao final do atendimento e alerta a supervisao

Ao encerrar o atendimento, criar a tarefa de retorno ao cliente e uma tarefa de monitoria para a supervisao.

1. **`message`** — informa que vai registrar o acompanhamento.
2. **`createTask`** — cria a tarefa de retorno ao cliente, com acao Ligacao, vencimento para amanha e uma pessoa responsavel.
3. **`createTask`** — cria a tarefa de monitoria para a supervisao (responsaveis 15 e 18) com o observador 10 - esse e o alerta a supervisao.
4. **`terminate`** — encerra o atendimento.

```
fecha: message text="Encerrando o atendimento {{chat_protocol}}."
tarefa: createTask action=1 title="Retornar ligacao ao cliente {{chat_client_name}}" description="Acompanhar o atendimento {{chat_protocol}}." dueDate=1 associateToCurrentContact=true selectionMode=1 responsiblesIds=["12"]
monitoria: createTask action=0 title="Monitorar atendimento {{chat_protocol}}" description="Alerta a supervisao: revisar este atendimento." dueDate=0 selectionMode=1 responsiblesIds=["15","18"] watchersIds=["10"] tags=["monitoria"]
fim: terminate reason="Tarefas de acompanhamento e alerta criadas"
```

> **Resultado:** Ficam criadas a tarefa de retorno (para o atendente) e a tarefa de monitoria (para a supervisao).

### Concluir a tarefa de acompanhamento

Marcar como concluida a tarefa de acompanhamento quando o cliente retorna o contato.

1. **`message`** — registra que o cliente retornou.
2. **`markTaskAsDone`** — marca a tarefa 36 como concluida.
3. **`message`** — confirma a conclusao.
4. **`terminate`** — encerra o atendimento.

```
retorno: message text="Registrando o retorno do cliente {{chat_client_name}}."
conclui: markTaskAsDone taskId="36"
avisa: message text="Tarefa de acompanhamento concluida."
fim: terminate reason="Tarefa concluida"
```

> **Resultado:** A tarefa de acompanhamento sai da lista de pendentes.

### Provisionar instancia de um cliente (somente instancia de revenda)

Criar a instancia de um cliente, atualizar o plano e os dados de contato. So existe em instancia de revenda (parceiro).

1. **`createInstance`** — cria a instancia do cliente com nome, documento e plano (so instancia de revenda).
2. **`updateInstance`** — atualiza o plano e os extras (agentes e armazenamento) da instancia (so instancia de revenda).
3. **`editInstanceContactDetails`** — edita os contatos da instancia (so instancia de revenda).
4. **`terminate`** — encerra o atendimento.

```
aviso: message text="Provisionando a instancia do cliente {{chat_client_name}}."
cria: createInstance instance.name="Cliente {{chat_client_name}}" instance.document="{{contact_document}}" instance.planId="profissional" instance.contact.clientName="{{chat_client_name}}" instance.contact.contactPhone1="{{chat_client_number}}" instance.contact.contactMail1="{{chat_client_email}}" resultVariablePrefix="nova"
plano: updateInstance instanceId="4321" planId="enterprise" extraAgents="5" extraStorage="10"
contato: editInstanceContactDetails instanceId="4321" contact.clientName="{{chat_client_name}}" contact.contactPhone1="{{chat_client_number}}" contact.contactMail1="{{chat_client_email}}"
fim: terminate reason="Instancia provisionada"
```

> **Resultado:** A instancia do cliente fica criada, com plano e contatos atualizados. Recurso exclusivo de instancia de revenda.

### Manutencao de instancias (somente instancia de revenda)

Localizar uma instancia e executar as rotinas de bloqueio, reinicio, desbloqueio, exclusao e reativacao. So existe em instancia de revenda (parceiro).

1. **`searchInstance`** — localiza a instancia pelo ID e disponibiliza o resultado no prefixo inst (so instancia de revenda).
2. **`blockInstance`** — bloqueia a instancia (so instancia de revenda).
3. **`restartInstance`** — reinicia a instancia (so instancia de revenda).
4. **`restartInstanceContainer`** — reinicia o container da instancia (so instancia de revenda).
5. **`unblockInstance`** — desbloqueia a instancia (so instancia de revenda).
6. **`markInstanceForExclusion`** — marca a instancia para exclusao (so instancia de revenda).
7. **`reactivateInstance`** — reativa a instancia marcada para exclusao (so instancia de revenda).
8. **`terminate`** — encerra o atendimento.

```
localiza: searchInstance searchField="id" searchValue="4321" resultVariablePrefix="inst"
bloqueia: blockInstance instanceId="4321"
reinicia: restartInstance instanceId="4321"
container: restartInstanceContainer instanceId="4321"
desbloqueia: unblockInstance instanceId="4321"
exclui: markInstanceForExclusion instanceId="4321"
reativa: reactivateInstance instanceId="4321"
fim: terminate reason="Manutencao de instancia concluida"
```

> **Resultado:** A instancia passa pelas rotinas de manutencao e volta ativa. Recurso exclusivo de instancia de revenda.

---
