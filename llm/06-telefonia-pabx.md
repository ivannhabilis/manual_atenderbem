# Manual Omnichannel — Telefonia (PABX)

> Tema 6 de 9 do Manual Omnichannel (AtenderBem / Habilis). Texto extraído das páginas publicadas em https://ivannhabilis.github.io/manual_atenderbem/ (o HTML equivalente traz as capturas de tela; este arquivo traz o conteúdo escrito).
> Capítulos neste arquivo: 12. Cada capítulo é uma página do site com o mesmo nome.

## Capítulos

- Portal de Telefonia VoIP e PABX Fácil — https://ivannhabilis.github.io/manual_atenderbem/pabx.html
- SimplePBX — Telefonia Simplificada — https://ivannhabilis.github.io/manual_atenderbem/pabx-simplepbx.html
- URA telefônica: estudo de caso completo — https://ivannhabilis.github.io/manual_atenderbem/pabx-ura-exemplo-clinica.html
- Guia Completo de Troncos SIP (Trunks) — https://ivannhabilis.github.io/manual_atenderbem/pabx-troncos.html
- Rotas de Entrada (Inbound) e Saída (Outbound) — https://ivannhabilis.github.io/manual_atenderbem/pabx-rotas.html
- Gestão de Ramais (Extensions) e Softphones — https://ivannhabilis.github.io/manual_atenderbem/pabx-ramais.html
- Filas de Atendimento (Queues) — https://ivannhabilis.github.io/manual_atenderbem/pabx-filas.html
- Gravações de Áudio, Anúncios e Menus de URA (IVR) — https://ivannhabilis.github.io/manual_atenderbem/pabx-ura-audios.html
- Condições de Horário (Time Conditions & Time Groups) — https://ivannhabilis.github.io/manual_atenderbem/pabx-horarios.html
- Custom Destinations e Integração ARI Bridge com AtenderBem — https://ivannhabilis.github.io/manual_atenderbem/pabx-custom.html
- Auditoria de Chamadas e Análise Profunda de CDR — https://ivannhabilis.github.io/manual_atenderbem/pabx-cdr-auditoria.html
- Comandos CLI do Asterisk e Resolução de Problemas — https://ivannhabilis.github.io/manual_atenderbem/pabx-cli-troubleshooting.html

---

# Portal de Telefonia VoIP e PABX Fácil

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/pabx.html*

**Resumo.** Guia mestre de arquitetura, operação e parametrização do servidor Asterisk / FreePBX integrado à plataforma AtenderBem.

*Figura: Ambiente de administração do PABX Fácil (Incredible PBX / FreePBX) integrado ao AtenderBem.*

> **Duas modalidades de telefonia.** O **PABX Fácil** é o servidor Asterisk/FreePBX dedicado, com administração no próprio servidor — é o que os capítulos desta aba detalham. O **SimplePBX** é a *telefonia simplificada*, gerenciada inteiramente dentro da plataforma, sem acesso ao servidor. Veja o capítulo SimplePBX — Telefonia Simplificada.

## 1. Visão Geral da Arquitetura

O **PABX Fácil** é o motor de telefonia em nuvem do **AtenderBem**. Ele integra canais telefônicos tradicionais (PSTN / E1 / SIP Trunk) e ligações de voz da **WhatsApp Cloud API Oficial (Meta)** em uma única central inteligente com Webphone integrado no navegador dos atendentes.

> **Regra de Ouro do FreePBX:** Toda alteração feita em qualquer menu exige clicar em **Submit** (no rodapé) e em seguida na barra **Apply Config** (no topo) para recarregar o dialplan no Asterisk em tempo real.

> **Dúvidas frequentes?** Consulte a seção FAQ ao final desta página, com as respostas às dúvidas mais comuns sobre troncos, ramais, filas, URAs, horários, CDR e diagnóstico.

## 2. Capítulos da Documentação de Telefonia

Acesse os guias detalhados de cada módulo nos cards abaixo:

Conectividade 1. Troncos SIP & WhatsApp Cloud API Configuração de troncos de operadoras VoIP e conexão segura com WhatsApp Cloud API Meta (TLS, SRTP e Opus). Acessar capítulo → Roteamento 2. Rotas de Entrada e Saída Controle de DIDs de entrada, regras de encaminhamento e padrões de discagem de saída (Dial Patterns). Acessar capítulo → Equipe 3. Gestão de Ramais & Softphones Criação de ramais PJSIP, configuração no MicroSIP/Telefones IP e vínculo com atendentes no AtenderBem. Acessar capítulo → Atendimento 4. Filas de Atendimento (Queues) Estratégias de distribuição (ringall, rrmemory, leastrecent), agentes estáticos/dinâmicos e transbordo. Acessar capítulo → Autoatendimento 5. URAs, Gravações & Anúncios Upload de áudios WAV, avisos gravados (Announcements) e estruturação de menus de URA (IVR) com DTMF. Acessar capítulo → Automação 6. Condições de Horário (Time Conditions) Horário comercial, atendimento noturno, feriados e códigos de sobreposição manual via ramal. Acessar capítulo → Integração 7. Custom Destinations & ARI Bridge Conexão do Asterisk à inteligência de URA Avançada do sistema AtenderBem através de pontes ARI. Acessar capítulo → Auditoria & BI 8. Auditoria de Chamadas & Análise de CDR Decifre as 25 colunas do CDR, detecte atendentes que recusam chamadas e consulte o banco em SQL. Acessar capítulo → Diagnóstico 9. Comandos CLI & Resolução de Problemas Guia de comandos de console traduzidos e solução definitiva para áudio mudo, NAT e queda de chamadas. Acessar capítulo → 📞 Telefonia gerenciada 10. SimplePBX — Telefonia Simplificada A telefonia embutida na plataforma: ramais, troncos, rotas, grupos de toque, gravações, limites e API — sem administrar um servidor Asterisk. Acessar capítulo →

## 3. Topologia de Fluxo de Voz

*Figura: Fluxo de uma chamada de voz no PABX Fácil: do cliente (PSTN / WhatsApp Cloud API) até o Webphone do atendente no AtenderBem, passando por rota de entrada, URA e filas. Fora do horário, o caminho é o anúncio / caixa postal.*

## 4. FAQ — Perguntas Frequentes (Telefonia e PABX Fácil)

As dúvidas mais recorrentes sobre operação e parametrização do PABX Fácil, organizadas a partir do conteúdo dos 9 capítulos desta documentação.

> **Sobre este FAQ:** cada resposta reflete o comportamento documentado nos capítulos 1 a 9 deste manual (troncos, rotas, ramais, filas, URAs, horários, Custom Destinations/ARI, CDR e CLI). Sempre que houver dúvida, o capítulo de origem traz o passo a passo completo.

### Q1. Por que o Tronco WhatsApp Cloud API (Meta) exige TLS e SRTP, enquanto um tronco de operadora VoIP usa UDP comum?

Porque o tronco Meta trafega pela infraestrutura da própria Meta (`wa.meta.vc`) e opera criptografado de ponta a ponta: transporte `0.0.0.0-tls` (TLSv1.2), mídia com **SRTP** e codec **Opus**. Já o tronco de operadora tradicional (Vivo, Embratel, TotalVoice, provedores SIP locais) usa UDP/TCP com codecs da rede pública (`alaw`, `ulaw`, `g729`). Regra prática: Meta → Transport `0.0.0.0-tls` + Media Encryption `srtp` + Opus; operadora → UDP + codecs padrão.

### Q2. Para que serve o sufixo `-direct` no hostname SIP que o AtenderBem fornece, e por que ele exige certificado Let's Encrypt?

O hostname com sufixo `-direct` é o endereço do servidor SIP gerado pelo AtenderBem ao clicar em **"Configurar telefonia"** (Configurações › Filas). Como o tronco Meta só aceita transporte TLS, o FreePBX precisa de um certificado válido para **esse hostname exato**. Gere-o em `Admin › Certificate Management › Generate Let's Encrypt Certificate` informando exatamente o hostname com `-direct`, e selecione-o em `Settings › Asterisk SIP Settings › TLS/SSL` com **SSL Method = tlsv1_2**. Hostname incorreto = handshake falha e o canal não sobe (Problema 2 do capítulo 9).

### Q3. Definir Authentication = None no tronco Meta não deixa a conexão insegura?

Negativo. `Authentication = None` e `Registration = None` são corretos porque a Meta **não usa REGISTER/SIP auth tradicional** — o canal opera por roteamento direto IP/TLS. A identificação da chamada de entrada é feita por `Match Inbound Auth = Auth username`, e a segurança vem da camada **TLS + SRTP**. Não confundir com tronco de operadora, onde `Authentication = Outbound` e `Registration = Send` com usuário/senha são obrigatórios.

### Q4. O que significam `X`, `Z`, `N` e `.` nos Dial Patterns de uma rota de saída?

São máscaras do Asterisk: `X` = qualquer dígito 0-9; `Z` = qualquer 1-9; `N` = qualquer 2-9; `.` = um ou mais dígitos até o fim do número. Exemplos práticos: celular local = Match Pattern `9XXXXXXXX` com Prepend `5511` (o DDD é adicionado automaticamente); fixo local = `[2-5]XXXXXXX` com Prepend `5511`; DDD nacional = `[1-9][1-9]XXXXXXXX` com Prefix `0` (o zero é removido) e Prepend `55`.

### Q5. Como garantir que as chamadas não parem se o tronco principal cair?

Configure a **Trunk Sequence** da rota de saída com dois troncos em ordem de prioridade: **Tronco 1 (prioritário)** — VoIP de menor custo / WhatsApp Cloud API — e **Tronco 2 (contingência)** — operadora secundária, que assume quando o Tronco 1 está ocupado, offline ou sem saldo.

### Q6. Qual tipo de ramal devo usar: Webphone, Softphone ou Telefone IP?

**Webphone (PJSIP/WebRTC):** roda dentro do painel do AtenderBem, sem instalar nada — recomendado para agentes de atendimento. **Softphone (MicroSIP/Zoiper/Linphone, PJSIP/SIP UDP/TCP):** aplicativo de desktop — recomendado para estações administrativas. **Telefone IP físico / ATA (Yealink, Grandstream, Intelbras):** aparelhos de mesa, com registro no IP público do PABX.

### Q7. O ícone do telefone do atendente está cinza/vermelho e ele não recebe ligações. O que verificar?

É falha de registro SIP. Confira, no AtenderBem, se a chave **"Habilitar softphone"** está ativa em `Configurações › Usuários`, se o campo **Ramal** contém o número exato da extension e se a **Senha** é o `secret` copiado do PABX. No PABX, valide com `asterisk -rx "pjsip show endpoints"` — o ramal deve aparecer *Available / Reachable*. Ícone **verde** no cabeçalho = registro OK (Problema 3 do capítulo 9).

### Q8. Como gravar 100% das chamadas de um ramal ou de uma fila?

No **ramal:** `Applications › Extensions › Recording Options`, definindo *Inbound External Calls* e *Outbound External Calls* como `Force`. Na **fila:** `Applications › Queues`, campo **Call Recording = Force**. O arquivo gerado aparece na coluna `recordingfile` do CDR.

### Q9. Qual estratégia de distribuição escolher numa fila?

`ringall` — toca em todos os ramais livres ao mesmo tempo; ideal para equipes pequenas, suporte emergencial ou vendas de alta velocidade. `rrmemory` (round-robin com memória) — **padrão da indústria**, distribui de forma justa lembrando quem atendeu por último. `leastrecent` — atendente há mais tempo ocioso, para nivelar a ociosidade. `fewestcalls` — quem recebeu menos chamadas completadas, para metas diárias. `random` — aleatório, quando não há ordem necessária. Na dúvida, use `rrmemory`.

### Q10. Qual a diferença entre agente estático e dinâmico, e como pausar um atendente?

**Estáticos:** ramais fixos na fila (ex.: `PJSIP/1001,0`), sempre conectados. **Dinâmicos:** o atendente entra na fila discando `*45` no softphone ou pelo sistema web do AtenderBem, podendo pausar/despausar na jornada. Pausa por CLI: `asterisk -rx "queue pause member PJSIP/1001 from 100"`; despausa com `queue unpause member...`; status completo com `queue show 100`.

### Q11. O que acontece com a chamada quando o tempo máximo de espera na fila estoura?

Ela é enviada ao **Fail Over Destination** configurado (outra fila, URA ou caixa postal). O **Max Wait Time** (ex.: 300s) e o Fail Over formam a regra de transbordo — que também dispara se não houver agentes logados. Complementam a experiência o **Agent Timeout** (ex.: 15s, quanto toca no ramal antes de passar ao próximo) e o **Retry** (ex.: 2s, intervalo entre tentativas).

### Q12. Qual o formato de áudio correto para o Asterisk? Posso subir MP3?

Use **WAV PCM, 16-bit, mono, 8000 Hz ou 16000 Hz**. Arquivos em MP3 ou estéreo passam por conversão e podem gerar ruído. O cadastro é em `Admin › System Recordings › + Add Recording › Upload Recording`, com nome descritivo, seguido de **Apply Config**.

### Q13. Qual a diferença entre um Announcement e uma URA (IVR)?

O **Announcement** reproduz uma mensagem gravada e transfere automaticamente para o destino ao fim da fala, *sem esperar tecla* (ex.: aviso "ligação gravada" → fila). A **URA/IVR** é um menu interativo por DTMF: toca o áudio de opções e aguarda o dígito do cliente (com *Timeout*, *Invalid Retries* e *Timeout Destination*) para rotear. Resumindo: Announcement informa e segue; IVR pergunta e decide.

### Q14. Como fechar a central em feriados e como forçar abertura fora do horário?

**Feriados:** no Time Group, cadastre a data exata (ex.: 25 de dezembro) com horário vazio, fechando o dia inteiro. **Abertura/fechamento manual:** use o **Override Code** da Time Condition (ex.: `*271`) — discando esse código no ramal, o gestor força a abertura ou o fechamento em emergências.

### Q15. Qual a relação entre Time Group e Time Condition?

São duas etapas complementares. O **Time Group** define o calendário (quais dias e horários a empresa funciona). A **Time Condition** testa se a chamada está dentro desse grupo e envia para *Destination if time matches* (aberto, ex.: URA) ou *Destination if time does not match* (fechado, ex.: anúncio). Depois, a Inbound Route deve apontar seu *Set Destination* para a Time Condition.

### Q16. O nome usado no target `ari-bridge,NOME_FILA,1` precisa ser igual no PABX e no AtenderBem?

Afirmativo, **rigorosamente o mesmo**. No `Admin › Custom Destinations` do PABX, o Target é `ari-bridge,NOME_FILA,1` (ex.: `ari-bridge,apptest,1`) com *Return = No*. No AtenderBem, crie em `Configurações › Filas` uma fila com nome exatamente igual (`apptest`), tipo **"Telefonia (URA)"**, apontada para a URA Avançada. Nomes divergentes quebram o vínculo e a chamada não chega ao fluxo.

### Q17. Como descobrir, pelo CDR, um atendente que recusa chamadas?

Três padrões: (1) `disposition = 'NO ANSWER'` com `dstchannel` preenchido pelo ramal — a chamada tocou e não foi atendida; (2) `disposition = 'ANSWERED'` com `billsec < 10`s em chamadas de fila — atendimento e desligamento imediato; (3) `disposition = 'BUSY'` sem outra chamada ativa — rejeição manual no softphone. A Query 1 do capítulo 8 calcula a taxa de recusa por atendente ((NO ANSWER + BUSY) ÷ total).

### Q18. Por que minhas alterações no FreePBX não surtem efeito?

Porque toda alteração exige o duplo passo: clicar em **Submit** (rodapé da página) e depois em **Apply Config** (barra superior), que recarrega o dialplan no Asterisk. Sem o Apply Config, o que está no banco de dados do FreePBX não chega ao motor de voz. É a Regra de Ouro repetida em todos os capítulos.

### Q19. O som funciona de um lado só (áudio mudo de uma via). Qual a causa e a solução?

Causa: o PABX está atrás de NAT e não envia o IP público correto no cabeçalho SDP dos pacotes de voz (RTP). Solução: em `Settings › Asterisk SIP Settings › General SIP Settings`, clique em **Detect Network Settings** (preenche o *External Address*) e confirme se as portas UDP **10000 a 20000** estão liberadas no firewall (Problema 1 do capítulo 9).

### Q20. O cliente digita os números na URA e o PABX não reconhece. O que fazer?

É incompatibilidade no envio de tons **DTMF** entre a operadora e o Asterisk. No tronco SIP da operadora, ajuste o parâmetro **DTMF Mode** para `rfc4733` ou `rfc2833` (Problema 4 do capítulo 9).

### Q21. A chamada cai imediatamente após ser atendida. Por quê?

Incompatibilidade de codecs de áudio entre as duas pontas. No FreePBX, em `Settings › Asterisk SIP Settings`, habilite `ulaw`, `alaw`, `g729` e `opus` para garantir compatibilidade universal (Problema 5 do capítulo 9).

---

# SimplePBX — Telefonia Simplificada

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/pabx-simplepbx.html*

**Resumo.** A telefonia gerenciada dentro da própria plataforma: o desenho da chamada, a trilha de configuração em doze etapas, a referência de cada tela, o diagnóstico e a API — num capítulo só.

> O **SimplePBX** é o módulo de **telefonia simplificada** do AtenderBem: um PABX compartilhado, provisionado e operado pela plataforma. Ele é diferente do **PABX Fácil** (o servidor Asterisk/FreePBX dedicado, documentado nos demais capítulos desta aba): aqui, toda a configuração é feita por telas dentro do sistema, sem acesso ao servidor.

> **Como ler este capítulo.** As primeiras seções explicam o módulo e as peças da telefonia. Depois vem a **trilha de configuração em doze etapas**, na ordem em que o sistema exige — se você já conhece o módulo, comece por ela. No fim ficam a **referência de cada tela** (gravações, CDR, importação), o **diagnóstico** e a **API de telefonia**.

## O que é e quando usar

Com o SimplePBX habilitado na instância, o menu **Telefonia** passa a aparecer e a operação de voz fica embutida no AtenderBem: os atendentes falam pelo **softphone no navegador**, os canais entram por **troncos SIP** cadastrados nas telas do sistema e as chamadas podem ser distribuídas por **grupos de toque** e **filas de telefonia**.

- **Você quer telefonia sem administrar servidor.** Tudo é configurado e monitorado dentro da plataforma.
- **O atendente atende pelo próprio sistema.** O softphone roda no navegador via WebRTC; não é preciso instalar um telefone IP.
- **Você precisa de ramais, troncos, rotas e gravações** com o mesmo padrão de tela dos demais módulos.
- **Você vai integrar por API.** Origem de chamadas, histórico (CDR) e download de gravações ficam expostos na API de telefonia.

## Onde fica no sistema

O módulo aparece no menu **Telefonia** e reúne as seguintes telas. Duas delas não abrem página: **Geral** abre uma **janela** com as abas Geral, Limites e IPs confiáveis, e **Gravações** concentra cota e lista por período. As **filas de voz**, as **URAs** e os **assistentes de IA** não ficam neste menu — vivem em Configurações (Filas, Fluxo de Automação e URA e Assistentes), porque são recursos de todos os canais:

| Tela | Rota | Para que serve |
|---|---|---|
| Geral | — | Tenant, política de gravação padrão, limites de proteção e IPs confiáveis. |
| Ramais | `/base/config/pbx-extensions` | Cadastro dos ramais SIP usados pelos atendentes e telefones. |
| Troncos | `/base/config/pbx-trunks` | Conexões com operadoras e demais canais de voz. |
| Rotas de Entrada | `/base/config/pbx-inbound-routes` | Encaminhamento das chamadas que chegam (por DID). |
| Rotas de Saída | `/base/config/pbx-outbound-routes` | Como as chamadas saem (padrão de discagem e tronco). |
| Grupos de Toque | `/base/config/pbx-ring-groups` | Toque simultâneo/sequencial de um conjunto de ramais. |
| Gravações | `/base/config/pbx-recordings` | Consulta, audição e download das gravações de chamada. |
| Debug SIP | `/base/config/pbx-debug` | Captura de tráfego SIP para diagnóstico de registro e chamada. |

## Status do módulo e o aviso "Telefonia indisponível"

As telas de Telefonia só operam quando o módulo está habilitado e o PABX está no ar. Quando a telefonia está desligada para a instância — ou o serviço não subiu — as telas abrem, porém com um aviso **"Telefonia indisponível"** no topo e as grades vazias; nenhuma chamada é processada nesse estado.

- **Habilitado x indisponível.** O módulo pode estar *habilitado* na instância e, ainda assim, o PABX aparecer *indisponível* por falha na inicialização (bootstrap), conexão AMI caída ou reinício pendente.
- **Reinício pendente.** Algumas alterações exigem reinício do serviço de telefonia para valer; a interface sinaliza isso no cabeçalho.
- **Cópia/instantâneo em andamento.** Durante uma sincronização (snapshot) o módulo pode ficar momentaneamente ocupado.
- **Estado do dia a dia.** A plataforma acompanha a conexão do PABX, o status de cada ramal e de cada tronco e as estatísticas das filas de telefonia.

> **Não é configuração de tela.** Se o aviso "Telefonia indisponível" persistir, o problema é do próprio serviço de telefonia (bootstrap/AMI) — reaplicar configurações ou reiniciar o navegador não resolve; nesse caso acione o suporte informando a mensagem exibida.

## SimplePBX x PABX dedicado

| Aspecto | SimplePBX (telefonia simplificada) | PABX dedicado (Asterisk/FreePBX) |
|---|---|---|
| Quem administra | A plataforma; tudo por telas no sistema. | Você/parceiro, no servidor Asterisk. |
| Acesso ao servidor | Não há — a operação é pela interface. | Sim (FreePBX/CLI). |
| Softphone do agente | No navegador (WebRTC/WSS). | No navegador e/ou telefone IP/softphone externo. |
| Gravação (download) | OGG. | MP3; se a ligação tiver mais de um arquivo, eles vêm emendados em um só. |
| Origem de chamada por API | Aceita `callerId` (número autorizado) e `trunkTag`. | Recusa `callerId` e `trunkTag`; sai pelas rotas do próprio PABX. |
| Cadastro por API | Exportar/consultar ramais, troncos e rotas e consultar o estado da telefonia. | Não disponível por esse caminho. |

## O caminho de uma ligação

Entender o desenho evita a maior parte dos erros de cadastro. Na entrada, a operadora entrega a chamada ao PABX pelo **tronco**; a **rota de entrada** lê o número discado (o DID) e escolhe o destino; o destino atende.

*Figura: Entrada: tronco → rota de entrada (DID) → um dos cinco destinos. A rota de entrada **não conhece horário**; o fora do expediente se resolve dentro da URA.*

*Figura: Saída: ramal → rota de saída (padrão de discagem) → tronco. Cada rota usa um único tronco — não existe desvio automático.*

| Peça | No prédio | Função no PABX |
|---|---|---|
| Tronco | O cabo que entra pela portaria | Conecta o PABX à operadora; por ele as chamadas entram e saem |
| Rota de entrada | A recepcionista do térreo | Lê o DID e decide o destino (sem horário) |
| Ramal | A mesa de cada pessoa | Telefone de 4 dígitos atendido por uma pessoa |
| Grupo de toque | A campainha coletiva da sala | Uma ligação, vários ramais tocando |
| Fila | A sala de espera do andar | Espera com música e distribuição por regra; o atendente entra e sai pelo painel |
| URA | A recepcionista eletrônica | Menu de voz que encaminha pela tecla digitada |
| Assistente de IA | A recepcionista virtual | Conversa por voz em tempo real; mora dentro da URA |
| Rota de saída | O porteiro da cancela | Escolhe por qual tronco a ligação sai |

### SimplePBX e PABX Fácil: correspondência

Quem vem do servidor Asterisk/FreePBX encontra os mesmos conceitos com outro nome:

| No PABX Fácil (Asterisk/FreePBX) | No SimplePBX |
|---|---|
| Trunk PJSIP (Settings > Trunks) | Telefonia › Troncos |
| Extension (Applications > Extensions) | Telefonia › Ramais |
| Inbound Route | Telefonia › Rotas de Entrada |
| Outbound Route + Dial Patterns | Telefonia › Rotas de Saída (Padrão de discagem) |
| Ring Group | Telefonia › Grupos de Toque |
| Queue | Fila de atendimento do sistema, tipo Telefonia, recebida pelo destino “Fila” |
| IVR / Announcement | Fluxo de Automação e URA + fila de URA (número de discagem), recebida pelo destino “URA” |
| Custom Destination / ARI Bridge | Elementos de automação/URA (não há equivalente direto) |
| SIP Settings (TLS, Codecs, SRTP) | Visão avançada do tronco + Codecs habilitados |
| CDR (Reports > CDR Reports) | Telefonia › Gravações + Relatórios › CDR e Gravações |
| Console/CLI do Asterisk | Telefonia › Debug SIP |

## Antes de começar

- **Perfil administrador.** As telas de telefonia, os grupos de toque, as rotas de entrada e a habilitação de voz no WhatsApp só aparecem por completo para o administrador. O supervisor faz parte das etapas e não conclui a habilitação do WhatsApp.
- **Módulo habilitado.** Com a telefonia simplificada ativa, o menu **Telefonia** aparece com: Geral, Ramais, Troncos, Rotas de Entrada, Rotas de Saída, Grupos de Toque, Gravações e Debug SIP.
- **Se aparecer “Telefonia indisponível”,** pare: é falha do serviço de telefonia (bootstrap/AMI), não de cadastro. Reaplicar configuração ou recarregar a tela não resolve — acione o suporte.
- **Dados da operadora em mãos.** Endereço do servidor SIP, usuário, senha e o número que deve aparecer como bina. Sem isso não há tronco de operadora.
- **Chave de IA** (só se houver assistente de voz): **Configurações › Geral › aba IA** — OpenAI para modelos GPT, Google AI Studio para Gemini. Use **Testar chave** antes de qualquer diagnóstico.
- **Chave de API global.** Importar/exportar cadastros e usar a API de telefonia exigem a chave de API global da instância.
- **Nada de servidor.** O PABX é compartilhado na nuvem e cada empresa enxerga somente os seus cadastros. O que você configura aqui é a sua parte do prédio.

### A ordem obrigatória de configuração

1. **Geral** — idioma, política de gravação, limites e IPs confiáveis.
2. **Ramais** — as mesas de cada pessoa (número de quatro dígitos).
3. **Troncos** — a linha que liga o PABX à operadora.
4. **Rotas de Saída** — quais números saem por qual tronco.
5. **Grupos de Toque** — campainha coletiva de uma sala.
6. **Filas** — a sala de espera organizada (tipo Telefonia).
7. **URA e assistente de voz** — o menu de voz e a recepcionista virtual (é a URA que dá número ao assistente).
8. **Rotas de Entrada** — por último: o DID aponta para o que já existe.

O WhatsApp com voz entra depois, na própria fila do canal — ali o sistema cria tronco e rota sozinho (Etapa 11).

### O exemplo usado neste guia

Números e nomes da clínica fictícia que percorre as doze etapas:

| Peça | Nome / número | Papel |
|---|---|---|
| Ramal | `1010` Recepção 1 | Webphone embutido (navegador), usuária Ana |
| Ramal | `1011` Recepção 2 | Aparelho externo, sem usuário associado |
| Grupo de toque | `5000` Recepção | Toca no 1010 e no 1011; se ninguém atender, vai para a fila |
| Fila de voz | `4001` Agendamentos | Transborda para o ramal 1011 após 120 s |
| Fila de voz | `4002` Financeiro | Fila com os padrões de fábrica |
| URA | `6100` Boas-vindas | Menu 1/2/3 → 4001, 4002 e 5000 |
| Assistente de IA | Sofia — Clínica Vida Plena | Recepcionista virtual por voz |
| URA do assistente | `6200` URA Sofia | Fila de URA que entrega a chamada à Sofia |
| Tronco | `operadora_exemplo` | Linha SIP da operadora, bina 1140001000 |
| Rota de entrada | DID `1140001000` | Número principal → URA 6100 |

## Trilha de configuração em doze etapas

A ordem não é sugestão: cada peça só aceita apontar para algo que já existe. A tela confirma “salvo” mesmo quando a central recusa o cadastro, então siga a sequência e confira cada etapa na lista correspondente antes de seguir. O exemplo é uma clínica fictícia — troque os números pelos da sua operação e mantenha a ordem.

### Etapa 1 — Geral: as regras da casa

Vídeo 01 · Conceitos e Geral

**Configurações › Telefonia › Geral.** Atenção: esta tela **não abre página, abre uma janela**. No alto o sistema mostra a qual empresa as regras pertencem; abaixo ficam três abas: **Geral**, **Limites** e **IPs confiáveis**. Essas regras valem para todo o PABX da empresa — não pertencem a uma peça só.

#### Aba Geral: idioma e política de gravação

| Campo | O que controla |
|---|---|
| Idioma padrão dos prompts | Idioma da voz das frases automáticas do PABX (ocupado, caixa postal). Três opções: português, inglês e espanhol. Vale para todos os ramais. |
| Política padrão de gravação | Aplicada quando o ramal, a fila ou o tronco não têm regra própria: gravar todas as chamadas, indiferente (deixa a decisão para as outras regras) ou não gravar por padrão. Em conflito, não gravar pesa mais. |

O botão **Salvar idioma e gravação** acende quando algo muda. Cada aba salva sozinha: o botão de uma aba não grava o que você mexeu nas outras.

*Figura: Telefonia › Geral abre uma **janela**, não uma página: no topo as três abas e, na aba Geral, o *Idioma padrão dos prompts* e a *Política padrão de gravação*, com o botão *Salvar idioma e gravação* no rodapé.*

#### Aba Limites: salvaguardas

Impedem que um problema de aplicação consuma todos os recursos da central. Passe o mouse sobre o campo para ler a explicação e o valor sugerido.

| Campo | O que faz |
|---|---|
| Chamadas simultâneas máximas | Quantas ligações a empresa pode ter ao mesmo tempo; acima disso o PABX recusa a nova. O sistema recalcula esse número a cada ramal criado ou removido — um valor digitado à mão vale só até a próxima mudança de ramais. |
| Duração máxima por chamada (s) | Derruba qualquer ligação que passe do tempo — proteção contra chamadas presas. |
| Tempo máximo em automação (s) | Limita quanto tempo uma ligação pode ficar dentro de uma URA. |

#### Aba IPs confiáveis

O PABX **bane endereços** que erram a senha repetidas vezes; os endereços desta lista nunca são banidos. Útil quando vários ramais saem pelo mesmo IP público.

1. Digite o **Endereço IP** — um por vez, **sem máscara de rede** (com `/24` a tela recusa e explica o motivo).
2. Opcionalmente, uma **Descrição** (ex.: *Matriz* ).
3. Clique em **Adicionar**. O botão **Usar meu IP atual** descobre o IP de quem está no painel e preenche o campo.
4. O contador **Cadastrados** mostra quantos endereços já estão na lista — até **256**. A tabela traz IP, descrição, quem adicionou e a lixeira.

Aqui **não existe botão Salvar**: adicionar e remover valem na hora.

*Figura: Aba *IPs confiáveis*: endereço e descrição, botão *Usar meu IP atual*, contador *Cadastrados* (limite 256) e a tabela com IP, descrição, quem adicionou e a lixeira. Sem botão de salvar — vale na hora.*

> **Quatro cuidados.** (1) Cada aba salva sozinha — mudou o idioma e foi para Limites sem salvar? A mudança se perde. (2) O idioma vale para todos os ramais: trocar para inglês muda a voz da empresa inteira. (3) Não conte com chamadas simultâneas digitadas à mão: elas se ajustam sozinhas quando os ramais mudam. (4) IP confiável é um por vez, sem máscara, e só de endereços que você conhece.

### Etapa 2 — Ramais

Vídeo 02 · Ramais

**Configurações › Telefonia › Ramais.** O ramal é a mesa de cada pessoa: um telefone com **número de quatro dígitos** que funciona como o crachá dela. No caminho da ligação, é a chegada.

#### A lista de ramais

- Colunas: **Número**, **Nome**, **Modo**, **Usuário** e **Status**.
- No topo, o contador **Em uso** mostra quantos ramais existem e quantos o contrato permite (ex.: 4 de 10).
- **Importar/Exportar** cadastra vários de uma vez por arquivo — com limite de 1.000 linhas por operação.
- No fim de cada linha: **dados de conexão**, **editar**, **webhooks de chamada** e **excluir**.

| Status | Significado |
|---|---|
| Online | Há um telefone conectado a este ramal. |
| Offline | Nenhum telefone conectado. |
| Desconhecido | Normal em ramal recém-criado — não é defeito. |

#### Cadastro campo a campo

| Campo | Regra |
|---|---|
| Número | Sempre quatro dígitos — com três ou cinco a tela não deixa salvar, porque a telefonia só alcança ramais de quatro dígitos. Em dúvida, use Sugerir próximo livre. |
| Senha SIP | A chave do telefone para entrar na central. Já vem forte; pode gerar outra. Manual: 12 a 64 caracteres, misturando letras, números e símbolos (sem espaços nem `,: @ \ ";` ). A tela mostra a força e recusa sequências comuns. |
| Nome | O que aparece no visor de quem recebe a ligação. |
| Modo | Webphone embutido (dentro do navegador, via WebRTC) ou Aparelho externo (telefone de mesa ou aplicativo softphone). |
| Usuário associado | Quem usa o ramal. Assim a pessoa atende pelo painel e os relatórios mostram quem atendeu. Para equipamentos, deixe em branco. |
| Destino em caso de falha | O que fazer se ligarem direto para este ramal e ele não atender: Encerrar ou enviar a outro ramal, grupo de toque, fila ou URA. |
| Captura de chamadas | Opcional — Grupo de captura (quais ramais este pode capturar) e Grupo deste ramal. Útil para recepções. |
| Política de gravação | O padrão segue a regra geral da empresa. Ver o alerta abaixo: “Nunca gravar” não é absoluto. |
| Visão avançada | Codecs e criptografia. Os padrões já vêm certos por modo — no dia a dia não precisa mexer. |

> **“Nunca gravar” não é absoluto.** Se a ligação vier de uma fila ou de um grupo de toque que grava, ela **será gravada mesmo assim**. A cascata é `não gravar > gravar > indiferente`, mas a origem que grava vence o “nunca” do ramal de destino.

O ponto de interrogação ao lado de cada campo abre a explicação correspondente.

*Figura: Telefonia › Ramais › Adicionar: número de 4 dígitos, senha SIP forte, nome (visor), modo Webphone/Aparelho externo, usuário associado e destino em caso de falha.*

#### O outro caminho: associar pela tela Usuários

1. Abra **Configurações › Usuários** e localize a pessoa.
2. No campo **Ramal SIP**, clique em **Associar**.
3. Crie um ramal novo ou escolha um que esteja **sem dono**.

#### Exemplo: os dois ramais da recepção

1. **Ramal 1010 — Recepção 1 (webphone).** Adicionar, digite o número, mantenha a senha gerada. Em **Usuário associado** escolha a Ana — o Nome é preenchido com o nome dela, então troque por *Recepção 1*. Modo **Webphone embutido**, destino *Encerrar*. Adicionar.
2. **Ramal 1011 — Recepção 2 (aparelho externo).** Modo **Aparelho externo**, usuário em branco. Em **Destino em caso de falha**, escolha *Ramal* e o `1010`: se a Recepção 2 não atender, a ligação cai na Recepção 1. Adicionar.
3. **Dados de conexão do 1011.** Na linha do ramal, o botão de dados de conexão mostra **usuário de autenticação**, **servidor** e **senha**, com botões para copiar. Feche a janela ao terminar: o sistema **audita cada exibição da senha**.

#### Cuidados com ramais

- **Quatro dígitos, sempre.** Com três ou cinco a tela não salva.
- **Desconhecido não é defeito.** O ramal novo fica assim até um telefone conectar.
- **Ramal sem WSS não abre o softphone.** O webphone do painel fala WebRTC sobre WSS; se o transporte do ramal não for WSS, o agente vê a mensagem “Ramal não é WSS — softphone não será inicializado”. É configuração do modo do ramal, não defeito do navegador.
- **Usuário de autenticação do aparelho externo** leva o nome da empresa na frente: use **exatamente** o que aparece em Dados de conexão.
- **Ramal em uso não pode ser excluído.** Se ele é destino de uma rota de entrada ou membro de fila/grupo de toque, tire-o de lá primeiro. A exclusão ainda pede a **palavra de segurança**, que é o próprio número do ramal.

### Etapa 3 — Troncos

Vídeo 03 · Troncos

**Configurações › Telefonia › Troncos.** O tronco é a linha que liga o PABX à operadora: por ele as chamadas chegam de fora e é por ele que elas saem.

#### A lista de troncos

- Colunas: **Nome**, **Tipo**, **Host** (endereço do servidor da operadora) e **Status**.
- **Tipo = Manual** nos troncos que você cadastra.
- **Status = Desconhecido** é esperado: essa coluna ainda não diz se a linha da operadora funciona. Só uma ligação de teste diz.
- À direita de cada linha: **plugue** (dados de conexão), **lápis** (editar) e **X** (excluir).
- No topo, **Importar/Exportar** leva a lista de/para uma planilha; **Adicionar** cria.

#### Cadastro campo a campo

| Campo | Regra |
|---|---|
| Nome do tronco | Apelido interno: só minúsculas, números, hífen e underline. Se errar, o sistema avisa e sugere o nome certo. Não pode ser trocado depois de criado. |
| Host | Endereço do servidor SIP da operadora. |
| Porta / Transporte | Já vêm com `5060` e UDP. Só mude se a operadora orientar. |
| Direção do registro | Enviar faz o PABX avisar “estou aqui, pode mandar as ligações”. |
| Autenticação | Outbound: é o PABX que prova quem é. Em operadoras tradicionais, deixe registro e autenticação como vêm. |
| Usuário / Senha | Exatamente os que a operadora entregou. O olhinho mostra ou esconde a senha digitada. |
| Caller ID padrão (bina) | Número mostrado nas ligações que saem por este tronco. Opcional, mas a operadora costuma exigir um número da própria conta. Só números. |
| Codecs habilitados | O padrão funciona; garanta que os dois G.711 continuem marcados (G.729 quando a operadora oferece). |
| Política de gravação | Herdar do tenant segue a regra geral da conta; Sempre gravar e Nunca gravar valem só para este tronco. |
| Visão avançada | Identidade do tronco e criptografia do áudio — só se a operadora pedir. |

#### Exemplo: tronco de operadora

1. **Adicionar** e nome `operadora_exemplo` (minúsculas, underline no lugar do espaço).
2. **Host** com o endereço do servidor da operadora; porta `5060` e transporte `UDP` como estão.
3. **Registro e autenticação**: mantenha *Enviar* e *Outbound*.
4. **Usuário e senha** da operadora (a senha fica escondida).
5. **Bina**: só os números, sem parênteses nem traço (ex.: `1140001000` ).
6. Codecs e gravação como estão → **Adicionar**. O tronco aparece na lista com Tipo *Manual* e Status *Desconhecido* — normal.

Se a operadora pedir **o endereço e as portas do seu PABX**, clique no **plugue**: aparecem o nome completo do tronco, o servidor do PABX e as portas.

*Figura: Tronco de operadora: host, porta/transporte, direção do registro *Enviar*, autenticação *Outbound*, usuário/senha e bina apenas com números.*

#### Tronco do WhatsApp Cloud API

O tronco de voz do WhatsApp oficial **não é cadastrado à mão** no fluxo normal: ele nasce junto com a habilitação feita na fila do canal (Etapa 11), com o nome `wacall` seguido do código da fila. O cadastro manual abaixo só se aplica quando o suporte orientar a fazê-lo — e os dados do canal (servidor com sufixo `-direct` e senha) aparecem no diálogo **Configurar telefonia** da fila WhatsApp Cloud API.

| Campo | Valor |
|---|---|
| Host (FQDN) | `wa.meta.vc` |
| Porta / Transporte | `5061` / TLS |
| Direção do registro / Autenticação | Nenhum / Nenhum (a Meta não usa REGISTER nem autenticação SIP tradicional) |
| Caller ID padrão | número do WhatsApp com DDI+DDD (ex.: `5511987654321` ) |
| Codecs | Opus (voz em banda larga do WhatsApp) |
| Media encryption (avançado) | DTLS-SRTP (par natural do TLS) ou SDES |
| DTMF mode (avançado) | RFC 4733 |
| Tipo de match inbound (avançado) | Padrão (PJSIP global) |

*Figura: Tronco do WhatsApp oficial: host `wa.meta.vc`, porta 5061, transporte TLS, registro/autenticação Nenhum e codec Opus.*

*Figura: Visão avançada do tronco: identidade SIP (from_user/from_domain), Media encryption, DTMF mode, SIP Bundle, RTCP-MUX, Rewrite Contact (NAT) e Tipo de match inbound.*

> **Aviso de identificação inbound.** Com Autenticação = Nenhum, a tela alerta que “a identificação inbound foi para Padrão (PJSIP global)” e desabilita identificar por usuário/cabeçalho/IP. É o comportamento esperado para o canal da Meta, que roteia por IP/TLS — mantenha **Padrão (PJSIP global)**.

#### Cuidados com troncos

- **O nome não muda depois de criado.** `operadora_exemplo` está certo; *Operadora Exemplo*, não.
- **“Desconhecido” não quer dizer problema — nem que está tudo bem.** Faça uma ligação de teste quando a rota de saída estiver pronta.
- **O usuário do tronco é único em todo o PABX.** Como o PABX é compartilhado, dois clientes não podem usar o mesmo; se for recusado por isso, fale com o suporte.
- **Tronco usado por rota de saída não pode ser excluído.** Remova a rota primeiro — o aviso pode falar em “número em uso”, mas é isso que acontece. Para excluir, digite o nome do tronco na confirmação.
- **Tronco sozinho não faz ligação sair.** Quem decide quais números usam o tronco é a rota de saída.

### Etapa 4 — Rotas de saída

Vídeo 04 · Rotas de saída

**Configurações › Telefonia › Rotas de Saída.** A rota de saída é o porteiro da cancela: olha o número discado e decide por qual tronco a ligação sai.

#### A lista e os campos

A lista mostra a **descrição**, o **padrão de discagem**, o **tronco** usado e o **estado**. **Importar** e **Exportar** trabalham com planilhas; **Adicionar** cria uma rota.

| Campo | Regra |
|---|---|
| Descrição | Nome livre, só para reconhecer a rota (ex.: Saída Nacional, Saída Celular ). |
| Padrão de discagem | Um molde: só os números que couberem nele saem por esta rota. Começa sempre com sublinhado `_`. |
| Tronco | Um único tronco por rota. Se a lista estiver vazia, cadastre o tronco primeiro. |
| Política de gravação | Segue a regra geral, ou força Sempre gravar / Nunca gravar nesta rota. |

#### A gramática do padrão de discagem

| Símbolo | Significa |
|---|---|
| `_` | Prefixo obrigatório do padrão. |
| `X` | Qualquer dígito, de 0 a 9. |
| `[1-9]` | Um dígito dentro da faixa indicada. |
| `.` | Curinga de tamanho livre. |
| `N` | Equivalente a `[2-9]` nos padrões no estilo Asterisk. |

> **Regra de segurança do curinga.** Se o padrão usa curinga, ele precisa exigir **ao menos quatro dígitos**. Um molde como `_X.` é recusado pela tela — ele aceitaria até o número de uma fila interna.

Os exemplos exibidos logo abaixo do campo servem para entender a escrita, mas **não funcionam para o DDD 11**. E não comece o padrão por zero.

#### Visão avançada

| Campo | Efeito |
|---|---|
| Strip | Tira dígitos do começo do número antes de enviar à operadora. |
| Prepend | Acrescenta dígitos na frente — como o `55` do Brasil. |
| CallerID override | Troca a bina mostrada a quem recebe. Vazio = vale a bina do tronco. Só números (com parênteses e traço a tela avisa). |
| Tag de contexto | Para automações avançadas — deixe em branco. |
| Rota ativa | Apenas uma marcação: desmarcar não desliga a rota. Para parar de usar, exclua. |

#### Filtrar a rota por ramal de origem

Por padrão, qualquer ramal que disque um número que caiba no padrão sai pela rota. Quando a operação precisa separar quem usa cada tronco — recepção num tronco, comercial em outro —, a rota aceita uma **lista de origens**: só os ramais dessa lista podem usá-la.

Cada origem é um **ramal** (só dígitos, ex.: `1001`) ou um **padrão de ramais** começando por `_` (ex.: `_20XX`, de 2000 a 2099). Cabem até 100 itens por rota. Lista vazia significa o de sempre: qualquer ramal.

Para *1001 e 1002 saírem pelo tronco A, e 2001 e 2002 pelo tronco B*, crie **duas rotas com o mesmo padrão de discagem**, uma com cada lista. Entre rotas do mesmo padrão o PABX segue a ordem da lista (menor prioridade primeiro) e usa a primeira cuja origem casa. Feche o grupo com uma rota **sem** filtro, no fim, para os demais ramais.

> **Chamada sem ramal de origem só usa rota sem filtro.** Discadora e campanhas, ligações abertas por automação ou assistente de voz e transferências feitas pelo sistema não têm ramal de origem — elas caem apenas nas rotas sem lista. Se todas as rotas do padrão tiverem filtro, esses caminhos ficam sem saída.

Duas rotas sem filtro no mesmo padrão (e mesma tag) são recusadas — é a mensagem *Rota repetida*. Um item fora do formato devolve *Origem da rota recusada*. Em um PABX que ainda não confirmou o recurso, a tela avisa *Filtro de origem indisponível* e nada é alterado.

#### Exemplo: fixo e celular

1. **Saída Nacional** (fixos). Descrição *Saída Nacional*. Padrão: sublinhado, duas casas de 1 a 9 (o DDD) e oito `X` → `_[1-9][1-9]XXXXXXXX`, dez dígitos. Se aparecer um aviso laranja, ele some quando o padrão fica completo.
2. Tronco `operadora_exemplo`; gravação e visão avançada como estão (a bina do tronco já serve) → **Adicionar**. A mensagem *Rota salva* confirma e a rota entra no fim da lista.
3. **Saída Celular.** O celular tem um dígito a mais (o nove): `_[1-9][1-9]9XXXXXXXX`, onze dígitos, mesmo tronco → **Adicionar**.

Na prática: fixo com DDD sai pela Saída Nacional, celular sai pela Saída Celular, as duas pelo mesmo tronco. **Os dois padrões esperam o número com DDD.**

*Figura: Rota de saída: descrição, padrão de discagem começando por `_` e o tronco de saída. Cada rota usa um único tronco.*

#### Cuidados com rotas de saída

- **Padrão com curinga exige 4+ dígitos.** `_X.` é recusado.
- **Sem DDD não sai.** Oriente a equipe a discar sempre com DDD; números curtos como `190` precisam de uma rota própria.
- **Um tronco por rota, sem plano B.** Se o tronco falhar, a ligação não desvia sozinha para outro.
- **Rota ativa não desliga nada.** Para parar de usar, exclua.
- **Editar recria a rota.** Se aparecer *Rota de saída perdida*, é só cadastrar de novo.
- **Filtro de origem não é permissão de discagem.** Ele só escolhe por qual tronco o ramal sai; o que cada ramal pode discar continua vindo do padrão.

### Etapa 5 — Grupos de toque

Vídeo 05 · Grupos de toque

**Configurações › Telefonia › Grupos de Toque** — só o administrador enxerga este menu. O grupo é a campainha coletiva de uma sala: uma ligação, vários ramais tocando. Ele tem número próprio, é um destino possível da rota de entrada ou da URA, e um ramal também pode discá-lo.

#### Cadastro campo a campo

| Campo | Regra |
|---|---|
| Número | O que se disca para chamar o grupo: 3 a 8 dígitos. Divide o mesmo espaço dos ramais, filas e URAs — não pode repetir nenhum deles. |
| Nome | Rótulo para listas e relatórios. Ninguém disca o nome. |
| Estratégia | Tocar em todos (todos ao mesmo tempo; quem atender primeiro fica), Sequencial (um de cada vez, na ordem da lista) ou Memória (rodízio que lembra onde parou). Há Aleatório, mas prefira uma das três primeiras: o comportamento é previsível. |
| Tempo de toque | Quantos segundos o grupo chama antes de desistir: mínimo 5, máximo 600. Entre 20 e 30 s costuma funcionar bem. |
| Membros | Clique na linha do ramal para marcar. Dá para buscar por número ou nome e marcar/desmarcar todos os visíveis. |
| Ordem de toque | Só faz diferença no Sequencial e na Memória (setinhas para subir/descer). No tocar em todos, a ordem não muda nada. |
| Destino se ninguém atender | Encerrar desliga; as outras opções mandam a ligação a um ramal, outro grupo, uma fila ou uma URA. |
| Política de gravação | Neste cadastro já vem Sempre gravar. Há também Herdar do tenant e Nunca gravar — confirme a regra da empresa antes de mudar. |

#### Exemplo: grupo 5000 Recepção

1. **Número** `5000`, **Nome** *Recepção*.
2. **Estratégia** *Tocar em todos* — os dois telefones da recepção tocam juntos.
3. **Tempo de toque** `20` segundos.
4. **Membros**: busque e marque o `1010` e o `1011`; o contador mostra dois selecionados.
5. **Destino se ninguém atender**: tipo *Fila* → fila *Agendamentos*. Assim ninguém fica sem resposta.
6. **Adicionar** → *Grupo salvo*; o grupo já pode ser escolhido como destino numa rota de entrada.

*Figura: Grupo de toque: número (3–8 dígitos), estratégia, tempo de toque, membros com ordem e destino se ninguém atender.*

#### Cuidados com grupos de toque

- **Botão Adicionar cinza?** Confira o número (3–8 dígitos) e o tempo de toque (5–600 s).
- **No Sequencial e na Memória o tempo de toque vale por ramal.** Três ramais com 20 s podem levar até um minuto para o grupo desistir.
- **O destino padrão é Encerrar** — derruba a ligação. Escolha sempre para onde ela deve ir.
- **Dentro do grupo vale o destino do grupo**, não o do ramal.
- **A gravação já vem em Sempre gravar**, diferente de outras telas que seguem a regra geral.

### Etapa 6 — Filas de atendimento de voz

Vídeo 06 · Filas

**Configurações › Filas.** A fila é a sala de espera organizada: se todos os atendentes estão ocupados, o cliente aguarda ouvindo música e a central chama quem ficar livre, seguindo a regra escolhida. Diferente do grupo de toque (membros fixos), aqui o atendente **entra e sai pelo painel**.

#### Criar a fila

1. **Adicionar** → **Nome da fila** (o que atendentes e supervisores veem).
2. **Tipo**: cuidado, a lista começa em WhatsApp e a opção de voz fica no final. Escolha **Telefonia › Fila de atendimento** ( **Telefonia › URA** é o menu de voz — Etapa 7 ).
3. **Número da fila**: o número interno pelo qual a rota de entrada, a URA e as transferências chamam a fila. Não pode repetir ramal, grupo ou outra fila — e o botão **Adicionar só acende quando o número está preenchido**.
4. Confirme. A fila aparece na lista com o **selo Telefone** e o número. Em **Servidor** mostra *Desabilitado*: normal, esse interruptor só é usado nas filas de URA.

**O número da fila não muda depois de criada.** Se errar, exclua a fila e crie de novo.

#### Aba Configurações

| Campo | Opções / efeito |
|---|---|
| Estratégia | Tocar em todos (todos os livres ao mesmo tempo), Menos recente (quem está há mais tempo sem atender), Menos chamadas (quem atendeu menos), Aleatório, Round-robin com memória (rodízio lembrando quem atendeu por último). |
| Música em espera | Padrão usa a música da central. Para a da empresa, envie o áudio à Galeria de arquivos marcando Enviar para o PABX. |
| Política de gravação | Gravar, Não gravar ou Herdar (segue a regra geral). |
| Tempo máximo de espera | Segundos na fila antes de sair; zero = sem limite. |
| Máximo de chamadas em espera | Com a fila cheia, quem ligar não entra nela. |
| Tempo de toque por agente | Quantos segundos o telefone do atendente toca. |
| Intervalo entre tentativas | Espera antes de chamar o mesmo atendente de novo. |
| Pausa pós-atendimento | Descanso entre uma ligação e outra (ex.: 10 s). |
| Transbordo | Para onde vai a chamada que sai da fila sem ser atendida (tempo esgotado ou fila cheia): Encerrar a chamada (padrão), Ramal, Grupo de toque, Outra fila ou URA. |
| Ramais fixos | Ramais que ficam sempre na fila, sem login nem logout. |

*Figura: Fila de voz expandida na aba *Configurações* (bloco “Telefonia (SimplePBX)”): estratégia, música em espera, política de gravação, tempo máximo de espera, máximo de chamadas em espera, tempo de toque por agente, intervalo e pausa pós-atendimento, **Transbordo** e **Ramais fixos**. Na captura os tempos estão em `0` — que significa *sem limite* e *sem pausa*.*

#### Exemplo: Agendamentos (4001) e Financeiro (4002)

1. **Agendamentos**, tipo Telefonia › Fila de atendimento, número `4001`.
2. Na aba Configurações: estratégia *Round-robin com memória*, gravação *Gravar*, **tempo máximo de espera 120 s**, **máximo de chamadas em espera 10**, pausa pós-atendimento 10 s.
3. **Transbordo**: tipo *Ramal*, destino `1011` (recepção) — quem esperar mais de dois minutos é encaminhado. Sem transbordo, a chamada é **encerrada**.
4. Nenhum ramal fixo marcado: o atendente entra pelo painel. **Salvar**.
5. **Financeiro**, número `4002`, com os padrões de fábrica (já nasce em rodízio).

#### Vincular o atendente e entrar na fila

1. **Configurações › Usuários** → abra a pessoa → aba **Filas e Atendimento** → campo **Filas** → escolha *Agendamentos* → **Salvar**.
2. **Conferir na central**: abra **Rotas de Entrada › Adicionar**, escolha o tipo de destino *Fila* e veja se as duas aparecem na lista. Se não aparecerem, a central não recebeu o cadastro.
3. **No painel do atendente**: o cartão **Ramal** mostra *Disponível* quando o telefone do painel está conectado. A fila aparece como *Deslogado* — clique nela e confirme em **Logar**. Para sair, clique de novo e confirme em **Deslogar**.

> **Sem os três, nada toca.** O atendente precisa estar **vinculado** à fila, **logado** nela e com o **ramal Disponível**. Faltando um, ele não recebe chamada.

#### Cuidados com filas

- **Número imutável.** Errar o número obriga a excluir e recriar a fila.
- **Sem transbordo, a chamada morre.** Tempo esgotado ou fila cheia sem destino = chamada encerrada.
- **O aviso verde de sucesso nem sempre garante a central.** Se ela recusar o número, a tela pode mostrar sucesso mesmo assim — confira na lista de destinos da rota de entrada.
- **Ramais fixos só existem em filas de telefonia** e a fila precisa ter número no PABX.

### Etapa 7 — URA telefônica (duas peças)

Vídeo 07 · URA telefônica

A URA é a recepcionista eletrônica do térreo: atende, toca uma mensagem e, conforme a tecla digitada, encaminha para o andar certo. No sistema ela é feita de **duas peças** — e as duas são obrigatórias:

| Peça | Onde fica | O que faz |
|---|---|---|
| Fluxo (Ura avançada) | Configurações › Automação › Fluxo de Automação e URA | O roteiro: cartões de áudio, espera, condição e transferência |
| Fila de URA | Configurações › Filas › tipo Telefonia (URA) | Dá ao roteiro um número de discagem e liga o servidor |

**Fluxo sem fila de URA não atende ninguém.**

> **O áudio não é gerado a cada ligação.** Gere a voz **uma vez** na galeria, envie para o PABX, e a URA apenas a toca — mais rápido e mais barato. O elemento *Gerar áudio com IA* dentro do fluxo cria a voz a cada chamada, com custo e espera: use só quando o texto muda de uma ligação para outra.

#### Passo 1: o áudio na galeria

1. **Configurações › Cadastros › Galeria de arquivos › Adicionar › Gerar áudio com IA.**
2. Dê um **Título** e escreva o **Texto** que a URA vai falar. Provedor, modelo e voz já vêm preenchidos.
3. **Gerar prévia** e **ouça** antes de salvar.
4. Ligue a chave **Enviar para o PABX** — é isso que deixa o áudio disponível para a URA — e **Salvar**.
5. Repita para o aviso de **opção inválida**. Na lista, o visto verde *Enviado ao PABX* mostra o que já está lá.

#### Passo 2: o fluxo no editor visual

Em **Fluxo de Automação e URA**, a lista mostra URAs de chat, automações e as URAs de telefonia (selo *URA Telefonia*). Na coluna **Funções**, o primeiro botão abre o editor; os outros mostram histórico, clonam, exportam e excluem. **Adicionar** pede nome e tipo (ex.: *Ura avançada (Telefonia)*) e cria um fluxo **vazio** — o desenho vem depois.

No editor, o **triângulo verde** é o Início; cada cartão é um passo; as setas mostram o caminho. A barra de cima traz os elementos, agrupados:

| Grupo | Elementos | Uso no menu de voz |
|---|---|---|
| Telefone | Tocar áudio, Aguardar interação, Transferir chamada, Encerrar chamada | O corpo da URA |
| Estrela (IA) | Assistente, Gerar áudio com IA | Recepcionista virtual; voz gerada por chamada |
| Lógica | Laço de repetição, Condição de variável | Repetir o menu e ramificar pela tecla |

Passe o mouse sobre um cartão para **editar, clonar ou remover**. O **triângulo laranja** é um passo sem configurar; a **bolinha na borda direita** é a saída, que você arrasta até o próximo cartão. No canto ficam **Salvar** (verde) e **Fechar** (vermelho, descarta o que não foi salvo).

*Figura: Editor visual do fluxo: **Início** (triângulo verde) → *Laço de repetição* (ramos *Repetir* e *Concluído*) → *Tocar áudio* → *Aguardar interação do usuário* → *Condição de variável* com os ramos 1, 2, 3 e *Padrão*, cada um terminando em *Transferir chamada*. Saídas soltas são os passos ainda não ligados.*

O roteiro do exemplo (URA *Boas-vindas*):

1. **Laço de repetição**: *Repetir um número de vezes*, `3`. O Início liga ao laço.
2. **Tocar áudio**: arquivo *Boas-vindas* da galeria; ligue **Parar áudio se o usuário digitar algo**. A saída *Repetir* do laço liga a este cartão.
3. **Aguardar interação do usuário**: `10` segundos de espera pela tecla. O fluxo segue quando o cliente digita ou quando o tempo acaba.
4. **Condição de variável**: em *Conteúdo para comparação* escreva `{{call_digits}}` — a variável da tecla digitada, já pronta no sistema. Crie três ramos e troque *Nova condição* por `1`, `2` e `3`. O ramo **Padrão** pega qualquer outra tecla (ou nenhuma).
5. **Transferir chamada** em cada ramo — sempre pelo **número**, nunca pelo nome: `4001`, `4002` e `5000`.
6. No ramo **Padrão**: outro **Tocar áudio** com o aviso *Opção inválida*, devolvendo a saída ao **Laço de repetição** — assim o menu toca de novo. Quando as três tentativas acabam, o laço sai por **Concluído**: ligue a um **Transferir chamada** para a recepção ( `5000` ).
7. Sem nenhum triângulo laranja, **Salvar** e fechar o editor.

**Só vale destino interno:** ramal, fila, grupo de toque ou outra URA.

#### Passo 3: a fila de URA

1. **Configurações › Filas › Adicionar**, nome *URA Boas-vindas*, tipo **Telefonia (URA)**. Aqui **não há campo de número**: ele vem depois.
2. Expanda a linha e, na aba **Conexão**, ligue **Habilitar Servidor** — é o que coloca a URA no ar.
3. Na aba **Configurações**: **Número de discagem** `6100` (3 a 8 dígitos) e o **fluxo** *Boas-vindas*. **Salvar**.

*Figura: A **fila de URA** nasce em Filas › Adicionar com o tipo *Telefonia (URA)*: aqui só entram nome e tipo — o **número de discagem** vem depois, na aba Configurações. Na lista, as filas de voz aparecem com o selo *Telefone*.*

#### Cuidados com URAs

- **São duas peças.** O fluxo sozinho não atende: falta a fila de URA com número, fluxo e *Habilitar Servidor* ligado.
- **O número de discagem falha em silêncio.** Use 3–8 dígitos sem repetir outro número da telefonia; se repetir, a tela diz que salvou e nada acontece.
- **O Tocar áudio só lista arquivos enviados ao PABX.** Sem marcar *Enviar para o PABX* na galeria, a lista fica vazia.
- **Dê limite ao menu repetido.** Laço com poucas voltas e uma saída para a recepção; ligar o Padrão direto ao áudio prende quem não digita.

### Etapa 8 — Assistente de IA por voz

Vídeo 08 · Assistente de IA por voz

O assistente é a recepcionista virtual da portaria: escuta o cliente, responde em português na hora e consulta o que a empresa ensinou. Ele precisa de quatro peças: **voz** (modelo que fala e escuta), **memória** (regras da casa), **saída** (transferir ou encerrar) e **tempo máximo** de conversa.

#### Antes: a chave de IA

**Configurações › Geral › aba IA.** Ali ficam as chaves dos provedores — **OpenAI** (modelos GPT) e **Google AI Studio** (modelos Gemini). Ficam ocultas, e o botão **Testar chave** confirma se funcionam. Sem chave válida o assistente **atende, mas fica mudo**.

#### A lista de assistentes

**Configurações › Assistentes.** Cada linha mostra **ID**, **Tipo** (modelo de texto), **Nome** e **Sucesso**. Na coluna Funções: perguntas não respondidas, últimos atendimentos, estatísticas, configuração e exclusão.

> **Criar já grava.** Ao confirmar em **Criar**, o assistente é salvo na hora com o nome *Novo assistente*. Só depois você abre a engrenagem e edita.

#### O editor, campo a campo

| Aba / campo | O que faz |
|---|---|
| Geral › Nome do assistente | Organização na lista — a IA não usa. |
| Geral › Assinatura | Vale só para o chat. |
| Geral › Modelo de IA | O modelo de texto, que ajuda nas consultas durante a ligação. |
| Geral › Contexto inicial | O mais importante: quem ele é, como deve falar e quando transferir. Vale para voz e chat. |
| Geral › Marcadores de saída | Os motivos que ele pode informar ao transferir — a URA pode usar esse motivo. Digite cada um sem espaços e confirme com Enter (ex.: `falar-com-recepcao` ). |
| Realtime › Modelo Realtime | O modelo que escuta e fala (Google ou OpenAI) — é outro campo, separado do Modelo de IA. |
| Realtime › Voz | O timbre. A lista separa femininas e masculinas, cada uma com estilo (Calorosa, Suave, Firme). Todas falam português do Brasil. |
| Realtime › Duração máxima | Limite da conversa em segundos. Quando acaba, a ligação é transferida, sem despedida. |
| Realtime › Iniciar conversa proativamente | Faz o assistente falar primeiro, assim que a ligação é atendida. |
| Realtime › Introdução | A frase de abertura, dita exatamente como escrita — use para o nome da empresa e o aviso de gravação. |
| Realtime › Resultado ao transferir / ao encerrar | Marcam o desfecho como Neutro, Sucesso ou Falha, para os relatórios. |
| Conhecimento | Liga a base de conhecimento da empresa. |
| Funções | Libera ações extras. |
| Testar | Chat de texto com a última versão salva. Não testa a voz. |

*Figura: Editor do assistente: abas *Geral*, *Conhecimento*, *Procedimentos*, *Funções* (e as demais), com **Perfil público**, **Nome**, **Assinatura**, **Modelo de IA**, **Contexto inicial**, **Marcadores de saída** e o bloco **Configurações Realtime** (modelo, duração máxima e voz). Na captura: `gpt-4o-mini`, 120 s e voz Sulafat.*

#### Exemplo: Sofia

1. **Adicionar › Criar**; abra a engrenagem do *Novo assistente*.
2. **Nome**: *Sofia - Clínica Vida Plena*. **Assinatura**: *Sofia*.
3. **Contexto inicial**: fala em português com frases curtas, ajuda a agendar consultas, consulta a base de conhecimento e transfere quando o cliente pedir uma pessoa ou falar de pagamento.
4. **Marcadores de saída**: `falar-com-recepcao`, `agendamento-concluido`, `assunto-financeiro`, `fora-do-escopo`.
5. **Modelo Realtime**: *Gemini 3.8 live* (o padrão de um assistente novo é outro, mais antigo). **Voz**: *Sulafat* (feminina, calorosa). **Duração máxima**: `300` s.
6. Ligue **Iniciar conversa proativamente** e escreva a **Introdução**: nome da clínica, quem é a Sofia, aviso de gravação e a pergunta “como posso ajudar?”.
7. **Salvar**. A Sofia já conversa — mas ainda não atende ligações: falta conectá-la a uma URA.

#### Cuidados com assistentes

- **Confira os padrões.** Todo assistente novo nasce com o primeiro modelo da lista (mais antigo) e apenas **120 segundos** de conversa.
- **Escolha o modelo antes da voz** — trocar de modelo pode mudar a voz.
- **A aba Testar é chat de texto** e não testa a voz. Para ouvir, só ligando.
- **Sem conversa proativa** ele espera o cliente falar primeiro; **sem Introdução** a saudação muda a cada ligação e o aviso de gravação não é garantido.
- **Sem chave válida ele não fala.** Antes de investigar o fluxo, use **Testar chave**.

### Etapa 9 — Conectar o assistente à telefonia

Vídeo 09 · Conectar o assistente

O assistente não atende sozinho: a ligação precisa chegar até ele. O caminho é sempre o mesmo — e o assistente mora **dentro de uma URA**.

*Figura: Três peças: rota de entrada → fila de URA com o servidor ligado → fluxo com o elemento *Assistente*, cujas saídas *Encerrado* e *Transferido* precisam terminar em Encerrar/Transferir.*

#### Montagem, passo a passo

1. **Confira a chave de IA** (Configurações › Geral › IA) com **Testar chave**. A Sofia usa modelo do Google → vale a chave do Google AI Studio.
2. **O assistente precisa existir** com a voz configurada ( Etapa 8 ).
3. **Fluxo**: Configurações › Automação › Fluxo de Automação e URA › Adicionar → nome *Atendimento Sofia*, tipo *Ura avançada (Telefonia)* → **Configurar fluxo**.
4. No menu das estrelas, escolha **Assistente**. Ele **já nasce com as duas saídas** ( *Encerrado* e *Transferido* ). Edite e escolha a Sofia; **Aplicar**. Ligue o **Início** ao Assistente.
5. **Saída Encerrado** → elemento **Encerrar chamada** (motivo *atendimento concluído* ).
6. **Saída Transferido** → **Transferir chamada** com número `5000` (grupo de toque da Recepção).
7. Sem triângulo laranja, **Salvar** e fechar.
8. **Fila de URA**: Filas › Adicionar → *URA Sofia*, tipo *Telefonia (URA)*. Ligue **Habilitar Servidor**; em Configurações, **Número de discagem** `6200` e o fluxo *Atendimento Sofia*. **Salvar**.
9. **Rota de entrada**: Adicionar → DID do número da Sofia, tipo de destino *URA*, destino *URA Sofia*.

#### Teste

1. No **painel de um atendente** com ramal webphone *Disponível*, disque o número da fila de URA — `6200` — e não o DID da empresa.
2. A Sofia deve atender, apresentar-se, avisar da gravação e, ao pedido de “falar com a recepção”, transferir: o telefone da recepção toca.
3. Só depois de o teste passar é que o DID da empresa deve apontar para o assistente.

#### Cuidados ao conectar

- **A ordem importa:** chave de IA → assistente → fluxo → fila de URA com servidor ligado → e só no fim a rota de entrada, que só aceita uma URA que já existe.
- **O assistente não desliga nem transfere sozinho.** Quem faz isso são os elementos ligados às saídas.
- **Três relógios contam o tempo** e **vale o menor**: a Duração máxima do assistente, o Tempo máximo em automação do PABX e a Duração máxima por chamada. Estourou o do assistente, ela é transferida sem despedida.
- **Ligação muda não é defeito do fluxo.** Comece pela chave ( **Testar chave** ) e ligue a conversa proativa com Introdução.

### Etapa 10 — Rotas de entrada

Vídeo 10 · Rotas de entrada

**Configurações › Telefonia › Rotas de Entrada** — só o administrador vê o menu. A rota lê o número que o cliente discou — o **DID** — e consulta a lista: este número vai para tal destino.

#### A lista

- Colunas: **DID**, **Descrição**, **Destino** e **Estado** (ativa/inativa).
- A coluna **Prioridade** mostra a posição de cada rota; as setas mudam a posição, mas **a nova ordem só vale depois de clicar em Publicar nova ordenação**. *Descartar* volta atrás.
- Como cada número tem uma só rota, não há disputa entre rotas: quem atende a ligação é a rota do número discado.

#### Cadastro campo a campo

| Campo | Regra |
|---|---|
| DID | O número que o cliente discou, do jeito que a operadora entrega: só números, sem espaço, parênteses ou traço. Pode ser o número completo com DDD ou só o final, conforme a operadora — na dúvida, pergunte a ela. Não muda depois de salvo (aparece com cadeado ao editar). |
| Descrição | Nome fácil de reconhecer. Só aparece nas listas; não muda o caminho da ligação. |
| Tipo de destino | Ramal, Fila, Grupo de toque, URA ou Desligar (encerra na hora — útil para bloquear um número). |
| Destino | A segunda lista traz os destinos daquele tipo que já existem, com o número entre parênteses. Lista vazia = cadastre o destino primeiro (a tela avisa que não há destino daquele tipo). |
| Política de gravação | Herdar do tenant segue a regra geral da empresa; Sempre gravar e Nunca gravar valem para este número. |
| Visão avançada › Filtro de CallerID | Faz a rota valer só para ligações de certos números; quem liga de outro número não entra nela. |
| Visão avançada › Rota ativa | Apenas organização: desmarcar não faz o número parar de atender. Para isso, só excluindo a rota. |

#### Exemplo: o número principal

1. **DID**: `1140001000` (só números).
2. **Descrição**: *Número principal da clínica*.
3. **Tipo de destino**: *URA* → destino *Boas-vindas*, `6100`.
4. **Política de gravação**: *Herdar do tenant*.
5. **Adicionar** → *Rota salva*; a rota entra no fim da lista, *Ativa*. Faça uma ligação de teste.

*Figura: Rota de entrada: DID (só números, imutável), descrição e o tipo de destino — Ramal, Fila, Grupo de toque, URA ou Desligar.*

#### Cuidados com rotas de entrada

- **Cada número tem uma só rota.** Uma segunda rota para o mesmo DID — mesmo com filtro de CallerID — é recusada com *Número em uso*. Errou o número? Exclua a rota e crie outra.
- **Destino novo não aparece na lista?** A tela guarda essa lista no navegador por **30 segundos**. Aguarde meio minuto ou recarregue com F5 e abra a tela de novo.
- **Desmarcar Rota ativa não desliga o número.** Exclua a rota.
- **Mudar destino ou filtro recria a rota por trás dos panos.** Se aparecer aviso de rota perdida, cadastre de novo.
- **A rota de entrada não conhece horário.** O fora do expediente se resolve dentro da URA, com o elemento de verificação de horário de atendimento.

### Etapa 11 — Chamadas de voz do WhatsApp

Vídeo 11 · WhatsApp com voz

O WhatsApp da empresa ganha uma linha telefônica escondida no PABX, criada sozinha pelo sistema com um clique. Ao habilitar, ele **liga as chamadas na Meta**, cria o **tronco** e cria a **rota de entrada**. Você só escolhe o destino.

> **Mão única.** O sistema **só recebe** as ligações do WhatsApp; ligar para o cliente por lá não é possível.

#### Habilitar, passo a passo

1. **Configurações › Filas**, como administrador. Abra o filtro da coluna **Tipo** e escolha **WA Cloud API**.
2. Clique na setinha à esquerda e abra a fila. Na aba **Conexão** está o botão **Configurar telefonia** (ao lado, *Verificar saúde do número* ).
3. O diálogo **Configuração de Telefonia** pergunta à Meta como o número está e mostra três indicadores: **Status da Telefonia** (chamadas habilitadas?), **Visibilidade do Ícone de Chamada** (o botão de telefone aparece para o cliente?) e **SIP Habilitado** (a Meta já entrega as ligações ao PABX?).
4. Clique em **Habilitar Telefonia** e escolha o **Destino padrão** — toda ligação que chegar a este WhatsApp vai para ele (depois dá para mudar editando a rota). Tipos: *Ramal*, *Fila*, *Grupo de toque*, *URA* (menu ou assistente) e *Desligar* (bloqueia chamadas).
5. **Confirmar e habilitar** só funciona com um destino escolhido. Acompanhe as etapas na tela — habilitar na Meta, buscar credenciais (pode levar alguns segundos), cadastrar o tronco e criar a rota — e **não feche a janela até acabar**.
6. Ao final: *Telefonia habilitada e roteada com sucesso*; status **Habilitada**, ícone **Visível** e SIP **habilitado**.

*Figura: Passo do **Destino padrão**: escolha o *Tipo de destino* (no exemplo, *Fila*) e depois o destino. *Confirmar e habilitar* só habilita com um destino escolhido — toda ligação que chegar a este WhatsApp vai para ele.*

#### Conferência obrigatória

- **Telefonia › Troncos**: existe um tronco chamado `wacall` seguido do código da fila. Ele **só nasce por este botão**; o status *Desconhecido* é esperado, porque esse tronco não usa registro.
- **Telefonia › Rotas de Entrada**: procure *WhatsApp Cloud API* seguido do número. O destino é o que você escolheu — para mudar, edite esta rota.

*Figura: Depois de habilitar: **Status da Telefonia** = Habilitada, **Visibilidade do Ícone de Chamada** = Visível e **SIP Habilitado** = Sim, com o aviso de que *tronco e rota de entrada* foram criados automaticamente. O botão vermelho é o *Desabilitar Telefonia*.*

**Desabilitar Telefonia** fica no mesmo diálogo. Por segurança, o sistema pede que você digite o número do WhatsApp; só então desliga na Meta e **apaga o tronco e a rota**.

#### Cuidados

- **O aviso verde não prova que deu tudo certo.** Se uma etapa falhar *depois* de ligar na Meta, ele continua aparecendo — confira sempre Troncos e Rotas de Entrada.
- **Só o administrador conclui.** O supervisor liga a chamada na Meta, mas não cria o tronco nem a rota.
- **As regras são da Meta.** O número precisa ser oficial, fora do modo *Coexistence*, com limite diário liberado e pagamento válido; o portfólio empresarial no Meta Business precisa estar verificado. Recusa da Meta aparece na tela.
- **Cadastre o destino antes.** Lista de destino vazia = cadastre primeiro o recurso (a URA, a fila etc.).
- ***Número em uso*** significa que já existe uma rota para ele.

#### O número de teste da Meta não recebe chamadas

Quando o número é o **número de teste público** do aplicativo (o “Test Number”, com DDI dos Estados Unidos), três regras da Meta se somam — e nenhuma delas aparece no PABX:

1. **As chamadas vêm desligadas nesse número.** A Meta entrega o número de teste com mensagens funcionando e *chamadas desabilitadas*. Para número de teste, o caminho documentado é a própria API: `POST /<PHONE_NUMBER_ID>/settings` com `{"calling": {"status": "ENABLED"}}` (o *phone number ID* está em App Dashboard › WhatsApp › API Setup). Em número de produção, o mesmo ajuste fica em WhatsApp Manager › Ferramentas da conta › Números de telefone › aba *Chamadas* › *Permitir chamadas de voz*.
2. **A sinalização precisa estar em SIP e apontar para o PABX.** O SimplePBX recebe a ligação por SIP, em `wa.meta.vc:5061/TLS`; no mesmo diálogo *Configurar telefonia* o indicador **SIP Habilitado** precisa estar em *Sim*. Com SIP desligado, a Meta espera a chamada por API/webhook e nada chega ao tronco.
3. **O número de teste só fala com a lista de destinatários.** Um número de teste troca mensagens *e chamadas* apenas com os até **5 números** cadastrados em API Setup › *To*. Se o aparelho que vai ligar não estiver nessa lista, a chamada não completa — e no envio de mensagens o erro é `131030`.

> **O diálogo é o placar da Meta.** Ao abrir *Configurar telefonia*, o SimplePBX pergunta à Meta como o número está e mostra três indicadores: *Status da Telefonia*, *Visibilidade do Ícone de Chamada* e *SIP Habilitado*. Se *SIP Habilitado* vier *Não*, não adianta olhar tronco nem rota: a chamada não sai da Meta.

> **Onde olhar primeiro quando a chamada não aparece.** Confira o CDR (Relatório de chamadas) e o Debug SIP. **CDR vazio** = a chamada nunca chegou ao PABX: o problema está antes dele (chamadas desligadas no número, SIP desligado na Meta ou telefone fora da lista de destinatários). **CDR com a chamada e sem áudio ou sem atendimento** = o problema está depois: tronco, rota de entrada ou destino sem atendente.

Do lado do PABX, dois pontos merecem conferência depois que a chamada começa a chegar. O primeiro é o **tronco do canal**: ele nasce criado pelo próprio botão, com host, transporte e o modo de identificação de entrada que o sistema define para a Meta — não edite esses campos à mão. Se o tronco foi alterado, desabilite e habilite a telefonia de novo na fila, para o sistema recriar tronco e rota coerentes. O segundo é o **destino da rota de entrada**: ele precisa ter alguém para atender — fila com atendente logado, ramal com webphone aberto ou grupo de toque. Destino sem atendente derruba a chamada mesmo com tudo o mais correto.

### Etapa 12 — Gravações e Debug SIP

Vídeo 12 · Acompanhamento

**Telefonia › Gravações** mostra o uso da cota, a próxima e a última execução da limpeza automática, os bytes liberados e o botão **Forçar limpeza agora**. Abaixo, a lista por período com **Data, Origem, Destino, Duração, Disposition e Áudio** (player e download).

*Figura: Gravações: cota, próxima/última limpeza, “Forçar limpeza agora” e a lista com player. O download sai em **OGG** na telefonia simplificada.*

**Telefonia › Debug SIP** captura o tráfego SIP para investigar registro e chamada e permite **Exportar JSON** — equivale a ligar o logger do Asterisk, mas pela interface.

*Figura: Debug SIP: tipo, ramal, identificador e duração; botões *Iniciar captura* e *Exportar JSON*.*

#### Cota, retenção e transcrição

- **Cota de armazenamento.** As gravações ocupam uma cota de espaço contratada na telefonia simplificada (quota total + eventual extra). Quando a cota se aproxima do limite, o sistema faz uma **limpeza automática** das gravações mais antigas.
- **Retenção por espaço, não por prazo fixo.** Uma gravação antiga pode deixar de existir quando o espaço acaba — não há um prazo fixo de guarda.
- **Formato.** Na telefonia simplificada o download da gravação vem em **OGG** (no PABX dedicado, em MP3).
- **Transcrição automática.** O sistema transcreve chamadas automaticamente *quando o agente atende pelo aplicativo desktop*; ligações atendidas por outro meio (softphone externo, telefone físico) ou conduzidas só por IA não são transcritas automaticamente — nesses casos, baixe a gravação e transcreva fora do sistema.

#### Debug SIP: o que a tela mostra

O **Debug SIP** captura o tráfego SIP para investigar problemas de registro e de chamada.

| Coluna | Descrição |
|---|---|
| Tipo | Natureza da captura. |
| Ramal | Ramal envolvido. |
| Identificador | Identificador da captura/chamada. |
| Duração (segundos) | Tempo de captura. |

A tela oferece **Iniciar captura** e **Exportar JSON** do resultado. Há limite de sessões de debug simultâneas.

### Conferência final

1. **Geral**: idioma e política de gravação salvos na aba certa; limites revisados; IPs confiáveis só de endereços conhecidos.
2. **Ramais**: 4 dígitos, senha forte, modo correto, usuário associado (vazio nos aparelhos) e destino em caso de falha.
3. **Troncos**: nome válido e imutável, host/porta/transporte, usuário e senha da operadora, bina só com números, G.711 marcados.
4. **Rotas de saída**: padrão começando por `_`, curinga com 4+ dígitos, um tronco, e uma ligação de teste feita.
5. **Grupos de toque**: número de 3–8 dígitos sem colisão, tempo de toque, membros e destino se ninguém atender.
6. **Filas**: tipo *Telefonia › Fila de atendimento*, número, estratégia, tempos e **transbordo definido**.
7. **URA**: fluxo salvo sem triângulo laranja + fila de URA com número e *Habilitar Servidor* ligado + áudios *Enviados ao PABX*.
8. **Assistente** (se houver): chave testada, modelo Realtime definido antes da voz, duração máxima, proativa e Introdução, e as duas saídas ligadas.
9. **Rotas de entrada**: DID só com números, destino existente, ordem publicada e ligação de teste concluída.
10. **WhatsApp** (se houver): tronco `wacall` e rota *WhatsApp Cloud API* presentes.

## Relatório de chamadas (CDR)

Além da tela de gravações, o relatório **Relatórios › CDR e Gravações** consolida as ligações com filtros de número, protocolo, resultado e período.

- **Atendidas x abandonadas.** Para ver só as atendidas, selecione *Atendidas* no filtro *Resultado*. O relatório de abandonadas conta os abandonos da *fila* (registrados pelo sistema), enquanto o CDR lista os registros brutos de chamada do PABX — por isso os totais podem divergir mesmo no mesmo período, e isso não é necessariamente erro.
- **Limite por consulta.** A busca do CDR tem um teto de linhas por consulta (da ordem de 5.000 chamadas). Em períodos de muito volume, reduza o intervalo (por semana, por exemplo) em vez de pedir o mês inteiro.
- **Sem acesso direto ao banco.** Não há acesso ao banco de dados do PABX para consultas externas; a integração é feita pela API de telefonia.

## Importar, exportar e API interna

As telas de Ramais, Troncos, Rotas de Entrada/Saída e Grupos de Toque trazem os botões **Importar/Exportar**, que trabalham com arquivos CSV e usam a **chave de API global** da instância.

- **Exportação em CSV** por recurso, e importação a partir de arquivo.
- **Limite de volume.** As operações de importação/exportação têm limite de **1.000 linhas** por operação ("Volume excedido (limite 1000 linhas)").
- **Coluna protegida.** A importação recusa colunas que começam com `tenant` ("Coluna 'tenant*' proibida em import") — esse campo é gerenciado pelo sistema.
- **Exportação sensível.** Há uma exportação específica para dados sensíveis (por exemplo, credenciais), tratada à parte.

## Diagnóstico: sintomas e códigos

Um sintoma de tela quase sempre tem uma causa de cadastro, e uma falha de integração quase sempre tem um código. Estas duas listas resolvem a maior parte dos casos — e, quando o assunto é chamada que não completa, o caminho é medir: CDR, Debug SIP e o estado ao vivo do tronco e do ramal.

### Sintomas ao configurar

| Sintoma | Causa provável / correção |
|---|---|
| Ramal não salva | Número com 3 ou 5 dígitos — use sempre quatro. |
| Ramal novo em Desconhecido | Normal: nenhum telefone conectou ainda. |
| Não consegue excluir o ramal | Ele é destino de rota ou membro de fila/grupo. Remova dessas listas primeiro. A confirmação pede o número do ramal. |
| Senha SIP fraca (recusa ao salvar) | Use 12–64 caracteres com letras, números e símbolos, sem sequências comuns. |
| “Nenhum tronco cadastrado” na rota de saída | Cadastre o tronco antes (Etapa 3). |
| Nome de tronco recusado | Só minúsculas, números, hífen e underline — e não muda depois de criado. |
| Tronco não pode ser excluído (“número em uso”) | Uma rota de saída usa este tronco. Exclua a rota primeiro. |
| Padrão de discagem recusado | Falta o sublinhado inicial ou o curinga não exige 4 dígitos. |
| Ligação externa não sai | Discou sem DDD; número curto (190) precisa de rota própria; ou a rota não existe mais (editar recria). |
| Botão Adicionar do grupo de toque cinza | Número fora de 3–8 dígitos ou tempo de toque fora de 5–600 s. |
| Grupo demora mais que o tempo configurado | Sequencial/Memória multiplicam o tempo por ramal. |
| Fila não aparece nos destinos da rota | O número colidiu com outro da telefonia (a tela pode ter dito “salvo”); recrie a fila com número livre. |
| Atendente não recebe chamada | Falta vínculo com a fila, login na fila ou ramal Disponível no painel. |
| URA não atende / silêncio | Falta a fila de URA com Habilitar Servidor, ou o número de discagem está repetido, ou o áudio não foi enviado ao PABX. |
| Assistente atende mudo | Chave de IA inválida ( Testar chave ) ou conversa proativa/Introdução desligadas. |
| Assistente não transfere | Saída Transferido sem elemento de transferência ligado — saída solta não tem desfecho. |
| DID recusado como “Número em uso” | Já existe rota para o número, mesmo que com filtro de CallerID. |
| Destino novo não aparece na rota | Cache de 30 s no navegador: aguarde ou recarregue com F5. |
| “Telefonia habilitada” mas o WhatsApp não toca | Confira o tronco `wacall` e a rota WhatsApp Cloud API; o aviso verde aparece mesmo se uma etapa falhar depois da Meta. |
| “Telefonia indisponível” em todas as telas | Serviço de telefonia fora do ar (bootstrap/AMI) — acione o suporte. |
| “Volume excedido (limite 1000 linhas)” ao importar | Divida o arquivo em lotes de até 1.000 linhas; remova colunas `tenant*`. |

### Códigos e mensagens

| Código / mensagem | Significado |
|---|---|
| `TELEPHONY_DISABLED` (503) | A instância não tem telefonia habilitada. |
| `SIMPLEPBX_DISABLED` (503) | A telefonia simplificada está desligada ou falhou ao inicializar. |
| `CDR_DISABLED` (503) | O PABX dedicado está ligado, mas o acesso ao histórico de chamadas não está configurado — acione o suporte. |
| `AMI_NOT_CONNECTED` (503) | O sistema está sem conexão com o PABX naquele momento; nenhuma chamada foi feita — é seguro tentar de novo. |
| `AMI_TIMEOUT` (504) | O PABX demorou a confirmar, mas a chamada pode ter sido feita: confira o histórico pelo `linkedid` antes de repetir. |
| `CALLERID_NOT_SUPPORTED` / `TRUNK_TAG_NOT_SUPPORTED` (400) | Retire esses campos quando a instância usa PABX dedicado. |
| `RECORDING_NOT_FOUND` (404) | A chamada não tem gravação. |
| `RATE_LIMITED` (429) | Excesso de requisições; espere um minuto e repita. |
| Senha SIP fraca | A senha não atende aos critérios mínimos (use ao menos 12 caracteres com maiúsculas e minúsculas). |
| Volume excedido (limite 1000 linhas) | A importação/exportação ultrapassou o limite por operação. |
| Coluna 'tenant*' proibida em import | A planilha traz uma coluna gerenciada pelo sistema; remova-a. |
| Comando rejeitado | Comando inválido ou não permitido. |
| Identificador inválido | O `linkedid` informado não é válido. |
| Fila sem telefonia / Fila sem número | Ramais fixos só existem em filas de telefonia, e a fila precisa ter número no PABX. |
| PABX indisponível | O serviço de telefonia não subiu; acione o suporte com a mensagem exibida. |

## API de telefonia

Aqui a mesma telefonia é operada por integração, com os recursos da família `telephony_*`. O contrato é o mesmo das telas: o que muda é o público — scripts, provisionamento em lote e diagnóstico medido. Comece pelo estado do PABX, siga pelo mapa de identificadores e só então monte payloads.

### O que a API cobre

A API de telefonia expõe as mesmas operações das telas de Telefonia: cadastrar ramais e troncos, montar rotas, criar grupos de toque e filas com número, publicar URAs telefônicas, definir política de gravação, ler o histórico de chamadas e rodar diagnósticos (registro de tronco, estado dos ramais, eventos SIP, captura de tráfego). Ela é a via indicada quando a operação é grande, repetitiva ou precisa nascer por script — e é o caminho mais seguro para **investigar** uma chamada que não completa, porque reúne, num mesmo lugar, o estado ao vivo do PABX.

- **Você provisiona em escala.** Criar dezenas de ramais, filas e grupos a partir de um inventário, em vez de digitar tela a tela.
- **Você integra telefonia ao restante da operação.** Provisionar a telefonia de uma fila nova junto com o resto do cadastro, ou amarrar ramal e usuário do sistema no mesmo passo.
- **Você diagnostica por medição.** Ler o estado ao vivo dos troncos e ramais, o histórico de eventos SIP, os IPs bloqueados e a captura de tráfego, sem depender de adivinhação.
- **Você governa gravação e cota.** Definir quem grava (por elemento ou pelo padrão da instância) e acompanhar o uso do armazenamento das gravações.

> **Antes de configurar qualquer coisa, leia o guia.** O recurso `telephony_guide` devolve o mapa das entidades e as receitas passo a passo (colocar uma operadora para funcionar, como o PABX identifica a entrada, BINA na saída e diagnóstico de tronco, entrada, saída e ramal). Ele é a fonte oficial das regras descritas nesta página; leia-o antes de montar um cenário do zero.

### As três operações públicas

A API pública do sistema expõe três operações de telefonia, que funcionam tanto na telefonia simplificada quanto em instâncias ligadas a um PABX dedicado. Todas usam a **chave de API global** da instância (a chave de uma fila não é aceita) e se conectam pelo identificador da chamada, o `linkedid`.

| Operação | O que faz |
|---|---|
| `simplepbxOriginate` (POST) | Origina uma chamada: informe o ramal em `from` e o destino em `to` (o `+` do país é removido). O ramal toca primeiro; ao atender, o sistema disca o destino. A resposta traz o `linkedid`. |
| `simplepbxCalls` | Consulta o histórico (CDR) por período ( `from` / `to` em AAAA-MM-DD) com paginação. Uma mesma ligação pode ter várias linhas (uma por trecho), todas com o mesmo `linkedid`; o campo `hasRecording` indica se há gravação. |
| `simplepbxRecordingDownload` | Baixa a gravação de uma chamada pelo `linkedid`. O arquivo vem como anexo (OGG na telefonia simplificada). |

### Limites da API

- **Histórico:** janela máxima de **31 dias** por consulta e até **500 linhas por página** (100 por padrão). Os limites do dia são interpretados em **UTC**: no horário de Brasília, o dia consultado vai das 21h do dia anterior às 20h59 — amplie a janela em um dia se precisar cobrir o dia local inteiro.
- **Gravações:** até **60 downloads por minuto** e **10 ao mesmo tempo**.
- **Na telefonia simplificada:** o `callerId` precisa ser um dos números autorizados da conta, e o `trunkTag` escolhe a rota de saída por etiqueta.
- **No PABX dedicado:** os campos `trunkTag` e `callerId` são recusados; o destino aceita somente dígitos; limite de 60 chamadas originadas por minuto.

> **A API não empurra dados sozinha.** Ela entrega o histórico e as gravações quando o seu sistema pede. A rotina que consulta periodicamente e grava na sua base (BI, data warehouse) fica do seu lado.

### Antes de começar: status, versão e recursos

Toda operação de telefonia começa pela leitura do estado geral. Os três primeiros recursos abaixo respondem "o PABX está no ar?", "o que ele oferece hoje?" e "como faço isso?".

| Recurso | Para que serve |
|---|---|
| `telephony_status` | Primeiro passo de qualquer diagnóstico: identificação/slug do tenant, status, idioma padrão, política de gravação padrão, limites de proteção (chamadas simultâneas e duração), IPs confiáveis e a flag `readonly` (tenant inativo). |
| `telephony_diagnostics_capabilities` | Versão do PABX e a lista de `features` que ele oferece — diz quais diagnósticos existem e quais campos de configuração são aceitos. `unreachable: true` significa que o PABX não respondeu agora (não é "sem recurso"). |
| `telephony_guide` | O guia de operação: mapa das entidades e receitas passo a passo (com os tópicos `mapa`, `configurar_do_zero`, `identificacao_de_entrada`, `identificacao_de_saida`, `diagnosticar_tronco`, `diagnosticar_entrada`, `diagnosticar_saida`, `diagnosticar_ramal` e `chamadas_e_gravacoes` ). |

> **Se `telephony_status` falhar, pare.** Sem o PABX respondendo, as demais operações também falharão. Um erro `SIMPLEPBX_DISABLED` aqui significa que o tenant não subiu no PABX (falha de bootstrap), e não que a telefonia foi desligada da instância. Quando a telefonia está desligada de fato, estas ferramentas nem são oferecidas — e as telas abrem com o aviso "Telefonia indisponível".

> **Recurso que existe, mas este PABX não tem:** campos novos de configuração são recusados com `TRUNK_FEATURE_UNSUPPORTED` quando a versão instalada ainda não os oferece. Consulte `telephony_diagnostics_capabilities` para saber o que está disponível antes de montar o payload.

### Mapa das entidades e identificadores

Cada cliente é um **tenant** (slug) num PABX compartilhado. Entender o identificador de cada peça evita o erro mais comum desse domínio: usar o *id do cadastro* onde o sistema espera o *número discável*.

| Entidade | Identificador | Família de recursos |
|---|---|---|
| Ramal | `sipId` = `"{slug}_{numero}"` (texto) | `telephony_extensions_*` |
| Tronco | id numérico local; nome interno imutável | `telephony_trunks_*` |
| Rota de entrada / saída | id numérico e ordem ( `reorder` ) | `telephony_inbound_routes_*` / `telephony_outbound_routes_*` |
| Grupo de toque | id numérico para editar; número discável para usar como destino | `telephony_ring_groups_*` |
| Fila de telefonia | fila Omni do tipo 0 com número | `telephony_queues_*` |
| URA de telefonia | fila Omni do tipo 22 com número + fluxo Ivrs do tipo 3 | `telephony_ivrs_*` |

> **Destino de roteamento é sempre o número discável (texto).** Ramal `"1001"`, fila `"9001"`, grupo `"2000"`, URA = o número da fila do tipo 22 — nunca o id do cadastro. Antes de criar qualquer rota ou destino de falha, liste tudo com `telephony_list_destinations` (agrupa ramais, filas, grupos e URAs, com `{id, label}` onde `id` já é o número). Para um número livre, use `telephony_next_free_number`, que varre todos os domínios para não colidir.

### Ramais (API)

O ramal é o ponto de atendimento. A criação reaproveita a rotina oficial da plataforma (trava distribuída, checagem de cota e de conflito de número, gravação atômica com rollback e auditoria), então vale usá-la em vez de replicar o cadastro por fora.

| Recurso | Operação |
|---|---|
| `telephony_extensions_list` | Lista os ramais com número, callerid, perfil (webphone/external), estado de registro, usuário vinculado e os principais knobs. Paginação em memória; limite máximo 200. A senha SIP nunca aparece aqui. |
| `telephony_extensions_get` | Configuração completa: knobs PJSIP/AOR, ACL (permit/deny), destino de falha, usuário vinculado e política de gravação. Use antes de editar. |
| `telephony_extensions_create` | Cria o ramal. A senha SIP é devolvida apenas aqui — repasse-a ao aparelho. Com `userId`, já vincula ao usuário do sistema e habilita o softphone dele. |
| `telephony_extensions_update` | Edita (merge-patch: envie só o que muda). Os knobs PJSIP vão no nível raiz aqui, ao contrário do create, que os recebe dentro de `advanced`. O número do ramal não muda — crie outro e exclua o antigo. |
| `telephony_extensions_get_secret` | Devolve a senha SIP em texto claro, para reconfigurar um aparelho sem derrubar o registro. A leitura é auditada. Só ramais; senhas de tronco não são acessíveis. |
| `telephony_extensions_regenerate_secret` | Gera senha nova e propaga para o usuário vinculado. O aparelho atual perde o registro até ser reconfigurado. |
| `telephony_extensions_get_status` / `_live_status` | Estado do registro (cache) e estado ao vivo no PABX, com aparelho, IP de origem e chamadas em curso. Use `_live_status` para "não registra/não toca". |
| `telephony_extensions_assign_user` / `_unassign_user` | Vincula/desvincula o ramal a um usuário do sistema, gravando `sipuser` / `sippass` e (no vínculo) habilitando o softphone dele. Recusa com `EXTENSION_ALREADY_ASSIGNED` se outro usuário já usa o número. |
| `telephony_extensions_get_webhooks` / `_set_webhooks` | Webhooks de chamada do ramal, por evento: received, placed, answered, ended, missed, transferred. Credenciais saem como `***`; devolva o trecho sem alteração para manter o valor guardado. |
| `telephony_extensions_delete` | Remove o ramal e desvincula o usuário. Recusa, por padrão, se o ramal ainda é destino de rotas, membros de fila ou grupos; `force=true` remove essas referências. Exige `confirm=true`. |

Exemplo — criar um ramal já vinculado a um usuário, com o próximo número livre:

```
// 1. Descobrir o próximo número livre (varre ramais, filas, grupos e URAs)
telephony_next_free_number { "type": "extension" }        // → { "number": "1007" }

// 2. Criar o ramal e vinculá-lo ao usuário do sistema
telephony_extensions_create {
  "number": "1007",
  "name": "Ana Souza",
  "mode": "webphone",
  "userId": 841,
  "recordingPolicy": "indiferente"
}
// → devolve o sipId e a SENHA SIP (única vez). Guarde/entregue agora.
```

> **Perfil do ramal.** `webphone` é o softphone do próprio sistema (WebSocket seguro + mídia criptografada); `external` é um telefone IP ou softphone de terceiros (UDP/TCP/TLS). O perfil é escolhido na criação (campo `mode`); na edição não há campo único — ajuste `transport` e, em `advanced`, os ajustes de WebRTC e criptografia de mídia, ou recrie o ramal com o perfil correto.

### Troncos SIP (API)

O tronco é a ligação com a operadora. Na criação, `authMode` e `registerDirection` são **dimensões independentes** — confundir as duas é a causa mais comum de tronco fora do ar.

- **Operadora/ITSP que registra** (caso clássico): `authMode="outbound"` + `registerDirection="outbound"` + `matchInboundAuth="registro"`.
- **Tronco autenticado por IP, sem registro:** `authMode="none"` + `registerDirection="none"` + `matchInboundAuth="ip_did"`, com os `dids` e `providerIps`.
- **Só saída (não recebe):** `matchInboundAuth="none"`.

| Recurso | Operação |
|---|---|
| `telephony_trunks_create` | Cria o tronco SIP. Devolve `{sipId, name, id, warnings}` — `id` é o id numérico usado em `troncoId` das rotas. Os `warnings` do PABX devem ser repassados (ex.: `did_sem_rota` ). |
| `telephony_trunks_list` / `_get` | Lista (id, nome, host, transporte, codecs, callerId, modo e online) e detalha (campos avançados, identificação de entrada efetiva, registro e identidade de saída). Senhas nunca são retornadas. |
| `telephony_trunks_update` | Merge-patch: envie só o que muda; o nome é imutável. Atenção à assimetria: aqui a porta é `porta` (na criação é `port` ). `PBX_TIMEOUT_UNKNOWN_OUTCOME` = releia antes de repetir. |
| `telephony_trunks_live_status` / `_get_status` | Estado ao vivo calculado pelo PABX: `online` / `degraded` / `failed` / `offline` / `unknown`, motivo, registro (status, próximo REGISTER, último evento com código SIP) e contatos. |
| `telephony_trunks_register` / `_qualify` | Força um novo REGISTER (não altera configuração) e envia um SIP OPTIONS para medir alcance/latência do host. `PBX_DIAG_RATE_LIMITED` = repetido rápido demais. |
| `telephony_trunks_list_calls` | Últimas chamadas do tronco, com `disposition`, `hangupcause` e `sip_code` — é onde se vê por que a chamada falhou. |
| `telephony_trunks_trace_start` / `_get` / `_stop` | Captura as mensagens SIP trocadas com a operadora por 30–120 s. Credenciais e nonces saem mascarados. Limites: 1 captura por servidor por vez e 1 por cliente a cada 5 min. |
| `telephony_trunks_delete` | Remove o tronco. Recusa, por padrão, quando há rotas de saída apontando para ele; `force=true` exclui também essas rotas. Exige `confirm=true`. |

Exemplo — tronco de operadora que registra:

```
telephony_trunks_create {
  "name": "Operadora SIP",
  "host": "sip.operadora.com.br",
  "port": 5060,
  "transport": "udp",
  "authMode": "outbound",
  "registerDirection": "outbound",
  "matchInboundAuth": "registro",
  "username": "usuario",
  "password": "senha",
  "callerIdPadrao": "1130000000",
  "codecs": ["g711a", "g711u"]
}
// Confirme depois: telephony_trunks_live_status → status "online", registration.status "Registered".
```

### Rotas de entrada e de saída (API)

As rotas decidem para onde vai cada chamada. A regra de ouro — **listar os destinos antes** — vale para as duas. Os destinos vêm de `telephony_list_destinations`.

#### Rotas de entrada

Uma rota liga um **DID** (o número recebido) a um destino. Cada DID tem *uma* rota: a prioridade só ordena a listagem, não decide nada na chamada. O destino é validado antes de gravar (`DESTINATION_NOT_FOUND`) e o DID precisa ser único (`EXTENSION_CONFLICT`).

```
// 1. Descobrir o número discável do destino (fila de telefonia, por exemplo)
telephony_list_destinations {}     // → { "filas": [ { "id": "9001", "label": "Vendas" } ], ... }

// 2. Criar a rota de entrada
telephony_inbound_routes_create {
  "did": "1130001234",
  "destinoTipo": "queue",
  "destinoId": "9001"
}
```

> **Editar pode recriar a rota com novo id.** Em `telephony_inbound_routes_update`, quando `did`, `destinoTipo`, `destinoId` ou `padraoCaller` mudam, a rota é recriada e a resposta traz `{id: <novo>, recreated: true, previousId}` — passe a usar o novo id. `INBOUND_ROUTE_LOST` indica que a recriação falhou e o DID ficou sem rota. Desativar a rota (`ativa=false`) **não** remove o roteamento no PABX: para deixar de atender o DID, exclua a rota.

#### Rotas de saída

A rota de saída casa um **padrão de discagem** (estilo Asterisk, iniciado por `_`) com um tronco. Obtenha o `troncoId` em `telephony_trunks_list`. Quando dois padrões casam o mesmo número, o PABX testa primeiro o de **texto mais longo**; a prioridade decide apenas entre rotas do *mesmo* padrão (filtro de origem, campo `origens`).

```
telephony_outbound_routes_create {
  "descricao": "Celular com DDD",
  "padrao": "_ZZ9XXXXXXXX",
  "troncoId": 12
}
```

> **O "0" de saída é consumido antes.** Padrão iniciado por `0` nunca casa, porque o zero discado é retirado antes do contexto de saída. Para 0800/0300, use por exemplo `_800XXXXXXX` com `prependDigits="0"`. Em PABX sem o recurso `outbound_origins`, alterar padrão, tronco, tag, strip/prepend, callerId ou prioridade **recria** a rota com novo id (a resposta traz `recreated: true`); só descrição e ativa não recriam. E, como nas rotas de entrada, `ativa=false` não tira a rota do dialplan — para parar de usar o caminho, exclua a rota.

### Grupos de toque (API)

Um grupo de toque é um número interno que, ao ser discado — ou usado como destino de rota, transbordo de fila ou destino de falha —, chama os ramais membros conforme a estratégia escolhida.

| Recurso | Operação |
|---|---|
| `telephony_ring_groups_create` | Cria o grupo. Sem `recordingPolicy`, ele nasce gravando. O número é validado contra ramais, filas, outros grupos e URAs. |
| `telephony_ring_groups_list` / `_get` | Lista/detalha com id numérico (editar/excluir), número discável (destino), estratégia, tempo de toque, membros na ordem e destino "se ninguém atender". |
| `telephony_ring_groups_update` | Edita (o número é imutável). `membros` substitui a lista inteira, na ordem informada. |
| `telephony_ring_groups_add_member` / `_remove_member` | Inclui (no fim) ou tira um ramal sem reenviar os demais; idempotentes. |
| `telephony_ring_groups_delete` | Remove o grupo. Recusa quando o número é destino de rota, "se ninguém atender" ou transbordo; `force=true` exclui mesmo assim. Exige `confirm=true`. |

### Filas de telefonia e URAs (API)

As filas de voz e as URAs telefônicas são, por dentro, filas do sistema: a **fila de telefonia** é do tipo 0 (com número) e a **URA de telefonia** é do tipo 22 (número + fluxo). O lado PABX é provisionado de forma assíncrona — sempre confira se ele subiu.

#### Filas de telefonia (type 0)

| Recurso | Operação |
|---|---|
| `telephony_queues_create` | Cria a fila e dispara o provisionamento no PABX. Se o PABX não criar o lado telefônico, a fila fica criada no sistema e a resposta traz `pbxWarnings` — corrija e use `telephony_queues_provision`. A fila nasce ativa porém `enabled=0` em operação; ajuste depois em `queues_update`. |
| `telephony_queues_list` | Junta a configuração telefônica real lida do PABX (estratégia, música, tempos, transbordo, gravação) e diz se o lado PABX existe ( `pbxProvisioned` ) e, quando não, o motivo em `pbxReason`. |
| `telephony_queues_provision` | Cria, repara ou corrige o lado PABX da fila (o mesmo botão "Criar telefonia desta fila"). `action` diz o que foi feito: `created`, `repaired`, `renumbered` ou `unchanged`. |
| `telephony_queues_set_config` | Define estratégia, música de espera, tempos, transbordo e gravação. Só em filas tipo 0. Cuidado: `pbx_max_wait_time` é tempo de espera e `pbx_max_callers` é quantidade de chamadas em espera. |
| `telephony_queues_set_fixed_members` / `_get_fixed_members` | Membros fixos (sempre na fila, sem depender de login do agente) versus o vínculo dinâmico agente↔fila. Máximo de 500 fixos por fila. |
| `telephony_queues_list_moh` | Músicas de espera disponíveis (áudios da galeria que já chegaram ao PABX). O campo `musicclass` é o valor a informar em `pbx_moh`; `"default"` vale sempre. |

> **Fila marcada como legada.** `pbxLegacy=true` indica fila criada pela primeira versão da integração: as chamadas dela não são gravadas e tempo máximo de espera/transbordo não valem até ser reprovisionada com `telephony_queues_provision`. Erro `PBX_TENANT_MISSING` = o tenant desta instância não existe no PABX (nenhuma fila tem telefonia).

#### URAs de telefonia (type 22)

Uma URA telefônica é o ponto de entrada discável de um fluxo do tipo **URA Telefônica** (type 3). O fluxo precisa existir antes.

```
// 1. O fluxo precisa ser do tipo 3 (URA Telefônica) — criado antes em Automações
// 2. Publicar como URA de telefonia: cria a fila type=22, associa o fluxo
//    e o número, e o PABX provisiona o aplicativo e o dialplan
telephony_ivrs_create {
  "name": "URA Recepção",
  "number": "5001",
  "ivrId": 7331
}
// Para receber chamadas externas nesta URA, crie depois uma rota de entrada
// com destinoTipo "ivr" e destinoId igual ao número informado aqui (5001).
```

Use `telephony_ivrs_list` para confirmar que o aplicativo correspondente já está provisionado no PABX, e `telephony_ivrs_update` para trocar nome, número ou fluxo — trocar número ou fluxo faz o PABX remover o provisionamento antigo e criar o novo.

### Gravação, histórico e transcrição

A política de gravação combina ao longo de toda a cadeia da chamada (padrão da instância, e por elemento: ramal de origem e destino, tronco, rota, fila, grupo, URA), com a precedência **não gravar > gravar > indiferente**: qualquer `nao_gravar` na cadeia (inclusive o padrão da instância) veta a gravação; só `indiferente` em tudo = não grava.

| Recurso | Operação |
|---|---|
| `telephony_recording_policy_get` / `_set` | Lê e define a política de um tronco, rota de entrada ou rota de saída ( `gravar` / `nao_gravar` / `indiferente` ). Ramais, filas e grupos têm o campo de gravação nas próprias ferramentas; o padrão da instância fica em `telephony_general_update`. |
| `telephony_recordings_storage_status` | Uso do armazenamento das gravações: bytes usados, quantidade, gravação mais antiga, cota, percentual e a última/próxima limpeza. A limpeza roda de madrugada e só apaga quando o uso passou da cota (remove as mais antigas até voltar ao limite). |
| `telephony_calls_list` | Histórico (CDR) do PABX numa janela de até 31 dias: `id`, `calldate`, `linkedid`, `src`, `dst`, `duration`, `billsec`, `disposition`, `recordingAvailable`. Filtros por ramal, `disposition` e `onlyWithRecording`. |
| `telephony_channels` | Canais ativos agora: canal, estado, duração, origem/destino, tronco, total de chamadas em curso e o limite de simultâneas. Use para "chamada presa" ou "linha ocupada". |
| `telephony_call_transcription` | Transcrição e avaliação por IA de uma chamada, pelo `linkedid`: segmentos (falante, papel, início, fim, texto) e a avaliação noturna quando já feita. Respostas longas são cortadas em `maxChars`. |

> **Informe o fuso ao filtrar por data.** Em `telephony_calls_list`, as datas sem fuso são interpretadas no fuso do servidor ou em UTC — informe sempre o deslocamento (ex.: `"-03:00"`), senão o recorte sai deslocado de algumas horas.

### Diagnósticos por medição

Quando uma chamada não completa, o caminho é medir, não adivinhar. Os recursos abaixo formam o kit de investigação; os roteiros prontos estão no `telephony_guide`.

| Recurso | Para que serve |
|---|---|
| `telephony_sip_events` | Eventos SIP gravados pelo PABX: registration (registro de tronco/ramal), contact (conectividade), security (tentativa recusada — senha errada, IP não autorizado, com o IP de origem) e call_failed (falha com o código SIP). Filtra por tronco, ramal, tipo e período. |
| `telephony_bans` | IPs bloqueados automaticamente por tentativas com senha errada que atingem este cliente. Explica o ramal ou tronco que "parou do nada". O bloqueio expira sozinho; corrija a senha do aparelho. |
| `telephony_extensions_live_status` | Estado ao vivo dos ramais no PABX, com aparelho/softphone, IP de origem e chamadas em curso — para "não registra/não toca" e para saber de onde ele registra. |
| `telephony_trunks_live_status` | Estado ao vivo dos troncos (primeiro passo de "tronco não funciona"), com motivo, registro e último evento. |
| `telephony_trunks_trace_start` / `_get` | Captura do diálogo SIP com a operadora. As mensagens são muitas e grandes: a resposta vem em janelas ( `maxChars`, `nextAfterSeq`, `more` ) — para ler o diálogo, ordene por `ts` (o `seq` é estável, mas não cronológico). |

> **Métricas e relatórios de voz.** Além do CDR, os atendimentos por voz aparecem nos relatórios personalizados (cubos de chamadas) quando o recurso de relatórios existe na instância — a ligação entre os dois é assunto do capítulo Relatórios: Cubos e Medidas.

### Receita completa: colocar uma operadora para funcionar

A trilha abaixo põe uma operadora para receber e fazer ligações. Configure sempre de trás para a frente: ramais e troncos, depois as rotas de saída, e só no fim as rotas de entrada — que só aceitam apontar para destinos que já existem.

1. **Confirme o PABX.** `telephony_status` (tenant ativo?) e `telephony_diagnostics_capabilities` (quais recursos a versão oferece).
2. **Crie o tronco.** Operadora que registra: `authMode="outbound"` + `registerDirection="outbound"` + `matchInboundAuth="registro"`. Por IP sem registro: `authMode="none"` + `registerDirection="none"` + `matchInboundAuth="ip_did"` com `dids` e `providerIps`. Informe o `callerIdPadrao` (número liberado pela operadora).
3. **Confirme o registro.** `telephony_trunks_live_status` deve mostrar `status "online"` e `registration.status "Registered"`. Se estiver offline ou recusado, siga o roteiro "diagnosticar_tronco".
4. **Monte os destinos.** Crie ramais (número livre por `telephony_next_free_number` ), filas, grupos e URAs se necessário, e confira tudo em `telephony_list_destinations`.
5. **Saída.** `telephony_outbound_routes_create` com o padrão Asterisk (ex.: `_ZZ[2-5]XXXXXXX` fixo com DDD, `_ZZ9XXXXXXXX` celular com DDD, `_55X.` com DDI) apontando para o `troncoId`. Use `callerIdOverride` só se a rota deve sair com número diferente do `callerIdPadrao` do tronco.
6. **Entrada.** `telephony_inbound_routes_create` com o DID **exatamente como a operadora entrega** (com ou sem 55/DDD — confirme num trace ou em `telephony_sip_events` ) e o número discável do destino.
7. **Teste de verdade.** Faça uma ligação e confira `telephony_trunks_list_calls` ( `disposition` / `sip_code` ). Se falhar, siga os roteiros "diagnosticar_entrada" e "diagnosticar_saida".

### Chamadas originadas por fluxo e assistente de voz

A telefonia conversa com as automações em dois pontos: um elemento de fluxo que **origina** chamadas e o assistente de IA que **atende** por voz.

#### Elemento `startCall` (type 142)

O elemento faz o PABX **ligar para um número** e, quando a pessoa atende, entrega a chamada no destino escolhido — um ramal, uma fila, uma URA telefônica ou um grupo de toque —, exatamente como uma chamada que chega por um número de entrada. O destino é informado pelo **número discável** (o mesmo valor usado nas rotas de entrada).

- **Dispara e segue.** O elemento não espera ninguém atender: assim que o PABX aceita, a chamada vive o ciclo normal (entra na fila, dispara a URA do destino, aparece no relatório) e o fluxo segue imediatamente.
- **Resultado da chamada por `endAutomationId`.** O atendimento em si (atendeu, ocupado) *não* volta para este fluxo. Para agir sobre ele, informe `endAutomationId`: quando a chamada termina, a automação indicada roda sem atendimento associado, com uma cópia das variáveis deste fluxo e as variáveis da categoria `call_end` ( `call_end_answered`, `call_end_status`, `call_end_duration`, `call_end_connected_time`, `call_end_linkedid`, entre outras).
- **Erro não interrompe.** A variável de resultado recebe o identificador da chamada quando ela é aceita; quando não é, uma variável de mesmo nome com o sufixo `_error` recebe o motivo (destino inexistente, número inválido, bina não autorizada, limite por minuto atingido) e o fluxo segue pelo caminho único de saída.

> **Limites do `startCall`.** O ramal só é alcançável quando o número tem 4 dígitos; a bina, quando informada, precisa ser um número já cadastrado no tenant (callerId padrão de um tronco ou um número de entrada), senão a chamada é recusada; e há um teto de chamadas originadas por fluxo por minuto na instância inteira, para que um fluxo em laço não derrube a telefonia. No chat de teste ("Testar") a chamada **não** é originada de verdade. O elemento exige a telefonia integrada habilitada na instância — sem ela, não aparece na paleta e, se já existir num fluxo, é ignorado com erro registrado no depurador.

#### Assistente de IA que atende ligações

Um assistente em modo **voz** entra na ligação pelo elemento de assistente dentro do fluxo da URA telefônica (type 3). Os modelos de voz e as vozes disponíveis são listados por `assistants_list_realtime_models`, que separa os **modelos** (por provedor) das **vozes** (nome, gênero, estilo). É por ele que você escolhe a voz do atendimento e confere o que a instância oferece hoje.

### O que não é alcançável pela API

Dois ajustes existem apenas na tela de **Configurações gerais** da telefonia e não têm operação equivalente na API:

- Os **webhooks gerais de chamada** da instância (chamada recebida, realizada, atendida, encerrada e perdida). Os webhooks *por ramal*, esses sim, estão em `telephony_extensions_set_webhooks`.
- As **automações em todas as chamadas** (ao iniciar e ao encerrar). Para uma ligação originada por fluxo, o gancho equivalente é o `endAutomationId` do elemento `startCall`.

Também não são acessíveis pela API: ouvir ou baixar o áudio de uma gravação (só pela tela) e as credenciais de tronco (somente as senhas de ramal podem ser lidas). A exclusão de uma fila ou URA de telefonia é feita pela operação usual de filas (o lado PABX sai junto); antes, aponte para outro destino as rotas e transbordos que usam o número dela.

### Erros da API, um a um

| Código | Significado e saída |
|---|---|
| `SIMPLEPBX_DISABLED` | O tenant não subiu no PABX (falha de bootstrap). Não é telefonia desligada — nesse caso os recursos nem seriam oferecidos. |
| `EXTENSION_CONFLICT` | Número já em uso por outro ramal, fila, grupo ou URA. Sugira um livre com `telephony_next_free_number`. |
| `DESTINATION_NOT_FOUND` | Destino de rota inexistente. Liste com `telephony_list_destinations` e use o número discável. |
| `TRUNK_DID_CONFLICT` / `TRUNK_IP_CONFLICT_*` | DID ou IP já identificam outro tronco. |
| `TRUNK_FEATURE_UNSUPPORTED` | Campo que esta versão do PABX não tem. Veja `telephony_diagnostics_capabilities`. |
| `TRUNK_AUTH_REQUIRES_PASSWORD` | A alteração passou a exigir autenticação e a senha não foi enviada. |
| `PBX_TENANT_MISSING` | O PABX não conhece esta instância; nenhuma fila tem telefonia. |
| `QUEUE_030` / `QUEUE_031` / `QUEUE_032` / `QUEUE_033` | Configuração de fila recusada (campo não aceito), valor inválido, PABX não respondeu e campos salvos mas telefonia não aplicada (repita). |
| `INBOUND_ROUTE_LOST` | A recriação da rota de entrada falhou e o DID ficou sem rota — crie de novo. |
| `PBX_DIAG_TRACE_BUSY` / `PBX_DIAG_TRACE_RATE_LIMITED` / `PBX_DIAG_TRACE_NO_TARGET` | Captura SIP indisponível: já há uma em curso no servidor, o limite de 5 minutos por cliente não passou, ou o tronco não tem alvo para filtrar. |
| `PBX_DIAG_RATE_LIMITED` | Ação de diagnóstico repetida rápido demais (ex.: forçar registro). A resposta indica `retryAfterS`. |
| `PBX_TIMEOUT_UNKNOWN_OUTCOME` | O PABX não respondeu a tempo e a alteração pode ter sido aplicada — releia antes de repetir. |

## Boas práticas

1. **Confirme o estado do módulo antes de tudo.** Se aparecer “Telefonia indisponível”, o problema é o serviço de telefonia (bootstrap/AMI), não o cadastro — reaplicar configuração não resolve.
2. **Configure de trás para a frente.** Ramais, troncos, rotas de saída, grupos, filas, URA e assistente; só no fim as rotas de entrada, que só aceitam apontar para destinos existentes.
3. **Um número por peça.** Ramais (quatro dígitos), grupos, filas e URAs compartilham o mesmo espaço de numeração: um número repetido falha em silêncio.
4. **Desconfie do aviso verde.** Em filas, URAs e WhatsApp a tela pode confirmar sucesso e a central recusar o cadastro. A prova é o destino aparecer na lista da rota de entrada — e uma ligação de teste.
5. **Padronize a política de gravação.** Escolha o padrão em Geral e use regra específica só onde precisar, lembrando a cascata `não gravar > gravar > indiferente`.
6. **Vigie a cota de gravações.** A limpeza é automática e por espaço: se as gravações antigas importam, baixe e arquive antes de a cota apertar.
7. **Ajuste os limites com folga.** Chamadas simultâneas, duração máxima e tempo em automação são salvaguardas; suba conforme a operação cresce, sem desligá-las.
8. **Migre dados por arquivo, não à mão.** Importar/exportar aceita até 1.000 linhas por operação, exige a chave de API global e recusa colunas `tenant*`.
9. **Na API, destino é o número discável, não o id.** Passe sempre por `telephony_list_destinations` antes de criar rotas ou definir destino de falha.
10. **Trate a senha do ramal como segredo de uso único.** Ela só é devolvida na criação; depois, a leitura é auditada e a regeneração derruba o registro do aparelho atual.
11. **Investigue por medição.** Diante de falha, siga os roteiros de diagnóstico (tronco, entrada, saída, ramal) em vez de deduzir a causa pela tela; para BI, respeite os limites de 31 dias, 500 linhas por página e 60 downloads por minuto.
12. **Antes de acionar o suporte**, reúna o código de erro exato, o ramal ou tronco envolvido e o horário da ocorrência.

---

# URA telefônica: estudo de caso completo

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/pabx-ura-exemplo-clinica.html*

**Resumo.** Uma URA que atende de verdade: confere o horário, gera protocolo, consulta uma API externa, oferece menu por teclado, chama o assistente de IA, cria oportunidade no CRM, tarefa, ticket e notificação — e só então transfere a ligação. O fluxo inteiro está explicado e disponível para importar.

> **Para que serve este capítulo.** A trilha de configuração do SimplePBX ensina a montar cada peça. Aqui a peça é o *atendimento*: um fluxo de URA telefônica que usa o máximo de recursos do sistema e serve de modelo para qualquer segmento. O exemplo é uma clínica odontológica fictícia; a última seção mostra como trocar o roteiro para pizzaria ou provedor de internet sem refazer a estrutura.

> **Dois arquivos, duas formas de usar.** O fluxo completo está em `automacoes/ura-clinica-sorriso.ivr` (importar pelo botão *Importar* da tela de fluxo) e em `automacoes/ura-clinica-sorriso.txt` (a mesma trilha em linguagem de fluxo, para ler e para criar por API).

## O desenho da URA

A chamada entra pelo tronco, a rota de entrada a entrega na fila de URA e o fluxo assume. O caminho da esquerda é o fora do horário; o da direita é o atendimento normal, com o menu em laço de duas voltas.

*Figura: Do tronco ao destino, com o fora do horário à esquerda e o atendimento normal à direita. O laço do menu dá duas voltas; quem não digita nada cai na fila da recepção em vez de ser desligado.*

### A árvore de teclas

| Tecla | O cliente pede | O que o fluxo faz | Recursos usados |
|---|---|---|---|
| `1` | Agendar consulta | Cria a oportunidade na etapa Agendamento e entrega a conversa ao assistente de IA; se ele transferir, a chamada vai para a fila da recepção. | addOpportunity, aiAssistant, callTransfer |
| `2` | Remarcar ou cancelar | Cria a oportunidade na etapa Retenção, deixa um alerta na tela do atendente, abre uma tarefa de retorno, notifica o responsável e encerra informando o protocolo. | addOpportunity, sendAlert, createTask, sendNotification, callTerminate |
| `3` | Convênios e valores | Responde em voz e transfere para o grupo de toque da equipe. | aiTts, callPlayAudio, callTransfer |
| `4` | Urgência, com dor | Avisa que vai transferir para o plantão e chama o ramal do consultório. | aiTts, callPlayAudio, callTransfer |
| `5` | Falar com a recepção | Transfere direto para a fila. | aiTts, callPlayAudio, callTransfer |
| nenhuma | — | Repete o menu uma vez; na segunda volta sem dígito, cai na recepção. | loop, callWaitClientReply, newVar |

## Mapa de recursos do exemplo

Cada elemento existe no fluxo por um motivo didático. Esta tabela é o atalho para quem vai montar o próprio roteiro: escolha o recurso, veja onde ele aparece e copie a configuração.

| Recurso | Elemento | O que o exemplo demonstra |
|---|---|---|
| Horário de funcionamento | `businesshoursCheck` | Dois roteiros no mesmo fluxo: atendimento normal e retorno fora do horário. |
| Protocolo | `protocol` | Número único citado em todas as falas e gravado no ticket, na oportunidade e na tarefa. |
| Voz sintetizada | `aiTts` | Texto do fluxo virando áudio, com variáveis dentro da fala. |
| Reprodução de áudio | `callPlayAudio` | Áudio interrompido pela tecla, sem obrigar o cliente a ouvir o menu inteiro. |
| Menu por teclado | `callWaitClientReply` | Captura do dígito e ramificação por tecla, com tempo limite. |
| Ramificação | `varCondition` | Um ramo por tecla e um `else` que devolve ao menu em vez de encerrar. |
| Repetição | `loop` | Menu com duas voltas e saída humana garantida ao final. |
| Cálculo e leitura de dados | `jscode` | Extrair o DDD do número e ler o retorno da API sem depender de template. |
| Integração HTTP | `request` | Consulta externa com tempo limite e uso do resultado na fala seguinte. |
| CRM | `addOpportunity` | Registrar a intenção antes de transferir, com protocolo e telefone. |
| Tarefa | `createTask` | Retorno agendado para o dia seguinte, ligado à oportunidade criada. |
| Ticket | `addTicket` | Fora do horário, o pedido vira ticket no motivo configurado. |
| Aviso interno | `sendAlert` e `sendNotification` | Contexto na tela do atendente e alerta para o responsável. |
| Assistente de IA | `aiAssistant` | Conversa por voz que coleta, confirma e devolve a chamada para a fila. |
| Transferência e encerramento | `callTransfer` e `callTerminate` | Destino interno por ramo, com motivo distinto em cada encerramento. |

## O que precisa existir antes

A URA só aponta para o que já existe. Neste exemplo usamos os objetos abaixo — no seu cliente, os equivalentes dele.

| Peça | Neste exemplo | Para que a URA usa |
|---|---|---|
| Horário de funcionamento | Comercial — segunda a sexta, 8h às 18h | Decidir entre o roteiro de fora do horário e o atendimento normal. |
| Fila de telefonia | 5500 — recepção | Destino dos ramos 1 e 5, e da queda por falta de opção. |
| Ramal | 5501 — consultório de plantão | Destino do ramo de urgência. |
| Grupo de toque | 5599 — equipe | Destino do ramo de convênios. |
| Assistente de IA | Sofia — voz em tempo real, com abertura falada e teto de 5 min por chamada | Conduzir a conversa do ramo de agendamento até a transferência. |
| Funil do CRM | funil de demonstração com as etapas Agendamento e Retenção, e com os grupos de acesso definidos | Registrar a intenção do cliente antes de transferir ou encerrar. |
| Motivo de ticket | URA — Retorno de ligação | Abrir o ticket do fora do horário na fila certa. |
| Usuário responsável | o atendente que recebe tarefa e notificação | Responsável pela tarefa de retorno e destinatário do alerta. |
| Chave de IA | OpenAI, em Configurações › Geral › aba IA | Gerar as vozes ( `aiTts` ) e alimentar o assistente. |

> **Funil criado por API nasce sem acesso.** Funil sem grupo vinculado não aparece para ninguém no CRM — nem para o administrador que o criou. Defina os grupos de acesso na aba de permissões do funil antes de testar; é a causa mais comum de “a oportunidade não foi criada” quando, na verdade, ela existe e está invisível.

> **Horário: confira antes de culpar o fluxo.** Se a URA cair sempre no aviso de fora do horário, o teste está sendo feito fora da janela configurada — não é defeito. Use `businesshours_check` informando a data e a hora para simular o gate sem esperar o relógio.

### O assistente de voz do exemplo

O assistente da clínica roda em **modo voz** (modelo realtime), com quatro decisões que fazem diferença no telefone:

| Ajuste | Valor no exemplo | Por quê |
|---|---|---|
| Prompt | proativo, frases curtas, uma pergunta por vez | Voz não tolera texto longo; o cliente precisa saber o próximo passo a cada frase. |
| Abertura falada | ligada, com saudação fixa | O cliente ouve voz humana imediatamente, sem silêncio depois da transferência. |
| Duração máxima | 300 segundos | Modelo realtime é cobrado por tempo de sessão; o teto transfere a ligação em vez de estourar o custo. |
| Marcador de saída | `transferencia_solicitada` | É o que aciona a porta `transfer` do elemento e leva a chamada para a fila. |

> **O prompt não pode prometer o que o telefone não faz.** Não informe preço, agenda nem percentual de convênio: o assistente não tem esses dados e, se improvisar, o cliente chega à recepção com a informação errada. No exemplo ele coleta, confirma e transfere.

## A trilha, bloco por bloco

São 51 elementos. A leitura abaixo segue a ordem de execução; cada bloco traz o que o elemento faz, a configuração usada e a armadilha correspondente.

### 1. Entrada: protocolo e horário

1. **`protocol` com `type=0`.** Gera o protocolo do atendimento na primeira posição do fluxo — antes de qualquer decisão. Assim, mesmo a ligação que cai no aviso de fora do horário tem número para o cliente citar. O valor fica em `{{call_protocol}}` e é reutilizado na voz, no ticket, na oportunidade, na tarefa e no alerta.
2. **`businesshoursCheck` com `configId` do horário.** Elemento de duas saídas: a seta normal segue quando está aberto; o bloco `{ closed -> destino }` segue quando está fechado. Ele também publica `bh_is_open`, `bh_reason`, `bh_next_open_date` e `bh_minutes_to_close`, que podem ser usados nas mensagens.

> **Ordem importa.** Se o protocolo viesse depois do horário, o ramo fechado não teria protocolo para oferecer. Regra prática: tudo o que os dois caminhos usam fica antes da primeira bifurcação.

### 2. Fora do horário: aviso, retorno e encerramento

1. **`aiTts` → `callPlayAudio`.** O modelo de voz do exemplo é o atual da OpenAI ( `gpt-4o-mini-tts` ). O texto é convertido em áudio e o áudio é tocado na chamada. O `aiTts` devolve o identificador do arquivo em uma variável ( `resultVariableName` ), e o `callPlayAudio` consome essa variável em `fileId`. É o par que dá voz ao fluxo sem gravar áudio nenhum.
2. **`callWaitClientReply` com `timeout=8`.** Aguarda o dígito. Os dígitos recebidos ficam em `{{call_digits}}`.
3. **`varCondition` em `{{call_digits}}`.** Um ramo para `1`; o `else` encerra com uma despedida.
4. **Ramo `1`: `addTicket`.** Cria o ticket com assunto e descrição que citam o protocolo e o número de origem. O motivo escolhido define a fila de destino do ticket — motivo sem fila válida não cria nada, e o erro aparece na depuração.

### 3. Abertura: boas-vindas com protocolo

Três elementos em sequência: `aiTts` com o texto de boas-vindas citando `{{call_protocol}}`, `callPlayAudio` e a primeira interação. O tempo do TTS depende do provedor; textos de até duas frases mantêm a ligação fluida.

### 4. Consulta externa: de onde vem a ligação

Este é o bloco que ensina a integrar. São três elementos:

1. **`jscode` — preparar o dado.** Pega o número de origem ( `{{call_src}}` ), remove o que não é dígito, descarta o código do país quando presente e guarda os dois primeiros dígitos em `vars.ddd`. Sem regex, para não depender de escape dentro da linguagem de fluxo.
2. **`request` — chamar a API.** `method="get"`, `dataType="json"`, `timeout=8000` e a URL com a variável no caminho. O elemento cria três variáveis com o prefixo escolhido: `req_ddd_httpStatus`, `req_ddd_rawBody` e `req_ddd_parsedBody`.
3. **`jscode` — ler o retorno com segurança.** Confere se o corpo virou objeto e guarda a UF e a primeira cidade do retorno. Se a API falhar, os campos ficam vazios e a ligação continua — nada quebra.

```
// URL usada no exemplo (pública, sem chave)
https://brasilapi.com.br/api/ddd/v1/{{ddd}}

// retorno (resumido)
{ "state": "SP", "cities": ["São Paulo", "Osasco", "..."] }
```

Para apontar para a sua API (a “fooAPI”), troque a URL e, se precisar de POST, use `dataType="json"` com `data`:

```
a_req: request varPrefix="req_api" dataType="json" method="post" timeout=8000
  url="https://api.suaempresa.com.br/v1/cobertura"
  data={"telefone": "{{call_src}}", "protocolo": "{{call_protocol}}"}
  headers={"Authorization": "Bearer {{api_token}}", "X-Origem": "ura"}
```

> **Nunca deixe o fluxo depender da API.** Toda chamada externa pode falhar ou demorar: informe `timeout`, trate o caso de `httpStatus` diferente de 200 e siga o atendimento. Uma URA que para porque o terceiro caiu é pior do que uma URA que responde “não consegui consultar agora”. Segredos (token, chave) vão em variável global da fila e são lidos por `globalVars`, nunca no código do elemento.

### 5. Menu em laço

1. **`loop` com `mode="repeat"` e `count="2"`.** O corpo do laço começa na saudação do menu e termina voltando ao próprio laço. Se o cliente escolher um ramo, a ligação sai do laço pela transferência ou pelo encerramento; se não digitar nada, a volta seguinte repete o menu.
2. **`callPlayAudio` com `stopOnUserInput=true`.** O cliente pode digitar antes de o áudio terminar — quem atende é a tecla, não o fim da gravação.
3. **`callWaitClientReply` com `timeout=8` seguido de `jscode`.** O código guarda *o último dígito* em `vars.opcao`. Esse detalhe evita o defeito mais comum de URA: se `call_digits` acumular dígitos de menus anteriores, comparar o valor inteiro nunca casa. Trabalhar com o último dígito torna o menu previsível em qualquer versão.
4. **`varCondition` com cinco ramos e um `else`.** O `else` devolve o fluxo ao laço, sem encerrar a ligação.

### 6. Os cinco ramos

| Ramo | Configuração que faz diferença | Armadilha |
|---|---|---|
| 1 · Agendar | `addOpportunity` com `pipelineId` e `stageId` numéricos (não aceitam variável), título citando o protocolo e telefone vindo de `{{call_src}}`; depois `aiAssistant` com a porta `transfer` apontando para a transferência. | O assistente só existe dentro da URA: sem a porta de transferência, a conversa termina no `nextElementId` e o cliente fica sem destino. |
| 2 · Remarcar | `addOpportunity` na etapa de retenção, `sendAlert` para o atendente, `createTask` com `action=1` (ligação), `dueDate=1` (amanhã) e `opportunityId="{{opp_ret_id}}"`, e `sendNotification` com `type=2` (alerta). | `responsiblesIds` não aceita variável; quando o responsável vem de variável, use `selectionMode=0` com `responsibleId`. |
| 3 · Convênios | Resposta em voz e `callTransfer` para o grupo de toque. | Grupo precisa de pelo menos um membro; sem membro, a chamada não toca em lugar nenhum. |
| 4 · Urgência | Resposta em voz e `callTransfer` para o ramal do plantão. | Ramal interno tem quatro dígitos; a transferência para número externo é recusada pelo PABX por segurança. |
| 5 · Recepção | Resposta curta e `callTransfer` para a fila. | Fila sem atendente logado não atende; a chamada aparece no CDR e não completa. |

### 7. Saídas: transferência, encerramento e tempo esgotado

- **`callTransfer`** recebe o número interno discável — ramal, fila, grupo ou URA. É o ponto final de todo ramo que entrega a ligação a uma pessoa.
- **`callTerminate`** encerra com um motivo, que aparece na depuração e ajuda a separar “cliente desligou” de “fluxo encerrou”. Use motivos distintos por ramo.
- **`timeout` do cabeçalho** (900 s, neste exemplo) é o teto da chamada dentro da URA: ao estourar, a ligação é encerrada pelo próprio sistema. É proteção contra chamada presa, não uma etapa do roteiro — por isso o exemplo não tem elemento de despedida no estouro.

## As variáveis que o fluxo cria e usa

| Variável | Origem | Uso no exemplo |
|---|---|---|
| `call_protocol` | `protocol` | Protocolo na voz, no ticket, na oportunidade, na tarefa e no alerta. |
| `call_src` | Sistema | Número de origem; base do DDD e do telefone da oportunidade. |
| `call_digits` | `callWaitClientReply` | Dígitos recebidos no último aguardo. |
| `ddd` | `jscode` | Dois primeiros dígitos do número, sem DDI. |
| `req_ddd_httpStatus` / `req_ddd_parsedBody` | `request` | Status da consulta e corpo já convertido em objeto. |
| `cidade`, `uf`, `regiao` | `jscode` | Texto da saudação com a região identificada (ou “sua região”). |
| `opcao` | `jscode` | Último dígito digitado — o valor que o menu compara. |
| `tentativa`, `indice` | `loop` | Volta atual e índice do laço do menu. |
| `opp_agenda`, `opp_ret` | `addOpportunity` | Objeto da oportunidade criada; `opp_ret_id` alimenta a tarefa. |
| `ticket_retorno` | `addTicket` | Dados do ticket aberto no fora do horário. |
| `bh_is_open`, `bh_reason`, `bh_next_open_date` | `businesshoursCheck` | Resultado do gate de horário e próximos horários. |

## Como testar de ponta a ponta

Para ouvir a URA sem mudar a rota do número, disque o número interno da URA (no exemplo, `5590`) a partir de um ramal com webphone aberto. Quando quiser que ela atenda as ligações externas, aponte a rota de entrada do DID para esse número.

1. **Dentro do horário.** Ligue e confirme a voz de boas-vindas com o protocolo e com o DDD e a UF lidos na API.
2. **Tecla 1.** A oportunidade aparece na etapa *Agendamento* do funil; o assistente assume a conversa; ao transferir, a chamada entra na fila 5500.
3. **Tecla 2.** Oportunidade na etapa *Retenção*, alerta na tela do atendente, tarefa para o dia seguinte e notificação; a ligação encerra com o protocolo na voz.
4. **Tecla 3.** O grupo 5599 toca; se ninguém atender, vale o destino “se ninguém atender” configurado no grupo.
5. **Tecla 4.** O ramal 5501 toca.
6. **Tecla 5.** A chamada entra na fila 5500 — com atendente logado, toca; sem atendente, o CDR registra a entrada e a chamada não completa.
7. **Sem digitar nada.** O menu repete uma vez e, na segunda volta, cai na fila 5500.
8. **Fora do horário.** Use a simulação de horário com uma data à noite ou no fim de semana: a URA deve oferecer o retorno, criar o ticket no motivo configurado e encerrar.

> **Onde olhar quando algo não acontece.** A depuração do fluxo mostra o caminho elemento por elemento, com as variáveis de cada passo. No PABX, CDR e Debug SIP dizem se a chamada entrou. Fluxo que não executa nada costuma ser cabeçalho com permissão desligada ou destino sem atendente — não é o menu.

## Checklist de implantação

A ordem abaixo é a que evita retrabalho, porque cada peça só aceita apontar para algo que já existe.

1. **Horário de funcionamento.** Crie a configuração com os dias, os períodos e a mensagem de fechamento. Guarde o id.
2. **Destinos.** Garanta o ramal do plantão, a fila da recepção e o grupo de toque, todos com número discável e com gente que atende.
3. **Fila de telefonia.** Estratégia `ringall` quando todos devem tocar juntos; `rrmemory` distribui um por vez. Defina tempo de toque e espera máxima — é a espera máxima que encerra a chamada de quem ninguém atendeu.
4. **Membros da fila.** Ramal como *membro fixo* toca sem depender de login; o vínculo do usuário à fila é outra coisa e não substitui o membro fixo.
5. **Assistente de voz.** Prompt curto, abertura falada, teto de duração e marcador de saída que dispara a transferência.
6. **Funil e etapas do CRM.** Crie as etapas e **defina os grupos com acesso ao funil** — funil criado por API nasce sem grupo e fica invisível para todos.
7. **Motivo de ticket.** O motivo define a fila do ticket; sem fila válida, o ticket não nasce.
8. **Usuário responsável.** Anote o id do atendente que recebe tarefa, alerta e notificação.
9. **Chave de IA.** Sem ela o `aiTts` devolve arquivo vazio, a URA fica muda e o cliente não tem menu para digitar.
10. **Importar o fluxo** e trocar os identificadores que não aceitam variável: horário, funil, etapas, motivo, assistente e usuário.
11. **Testar na ordem:** ramal a ramal (interno), depois URA pelo número interno, depois a chamada externa com transferência.
12. **Ler a depuração** de cada execução antes de considerar pronto: elemento, resultado, alerta e variável criada.

## Como adaptar para outro negócio

A estrutura não muda: o que muda é o texto, o número de ramos e o destino. O mapa abaixo mostra o que trocar.

| Peça do fluxo | Clínica | Pizzaria | Provedor de internet |
|---|---|---|---|
| Menu | Agendar, remarcar, convênios, urgência, recepção | Pedido, cardápio, status do pedido, endereço | Suporte, financeiro, vendas, cancelamento, atendente |
| Consulta externa | DDD → unidade/região | DDD → área de entrega e taxa | DDD → cobertura; CPF → contrato e faturas |
| CRM | Oportunidade de agendamento e de retenção | Oportunidade de pedido | Oportunidade de venda/upgrade e de retenção |
| Tarefa e notificação | Retorno de remarcação | Confirmação de pedido | Retorno de cancelamento e visita técnica |
| Ticket | Retorno fora do horário | Pedido fora do horário | Chamado de suporte fora do horário |
| IA | Triagem e agendamento | Anotação do pedido | Diagnóstico guiado de conexão |

Para a pizzaria, corte os ramos que não fazem sentido e mantenha horário, protocolo, menu, API e transferência. Para o provedor, acrescente um segundo nível de menu (suporte › sem conexão / lentidão / troca de senha) antes da transferência — o mesmo desenho de laço, repetido um nível abaixo.

## Limites e cuidados

- **Voz sintetizada custa por uso.** Cada `aiTts` gera um áudio novo. Em produção, considere áudio fixo na galeria para as mensagens que nunca mudam (abertura, menu, despedida) e TTS só onde há variável — protocolo, região, nome.
- **Transferência é sempre interna.** O PABX recusa transferir chamada de cliente para número externo, mesmo com zero na frente. Para devolver a ligação ao cliente existe o elemento `startCall`, que exige tronco de saída — no WhatsApp com voz não há saída, é mão única.
- **Assistente de IA em voz depende de chave válida** e de modelo realtime. Sem chave, ele atende mudo; a aba *Testar* é texto e não valida a voz.
- **Sem CPF na URA.** Dado pessoal digitado no teclado é frágil e desnecessário para triagem. Identifique por número de origem e deixe a confirmação de dados para o atendente.
- **Laço tem teto.** O `maxIterations` do laço é a proteção contra loop infinito; deixe o `else` sempre apontando para uma saída humana, não para o início do fluxo.
- **Softphone atrás de VPN pode registrar e não receber.** É comum o REGISTER e o teste de alcance passarem e o INVITE não chegar ao aplicativo (redes CGNAT/VPN, como túneis de privacidade). Se um ramal toca em chamada interna e não toca em chamada da fila, olhe primeiro a rede do softphone — não a fila.
- **Código no `jscode` roda em sandbox**, sem rede e sem disco, com 1,5 s de execução. Não coloque segredo no código: use variável global da fila.

## Perguntas frequentes

### Preciso de um número novo para a URA?

Não. A URA é uma fila de telefonia do tipo URA, com número discável de 3 a 8 dígitos, e recebe chamadas por uma rota de entrada. O mesmo DID que aponta para a recepção pode apontar para a URA — nesse caso o menu é a primeira coisa que o cliente ouve.

### Por que o protocolo é gerado antes do horário de funcionamento?

Porque os dois caminhos usam o número: o atendimento normal cita o protocolo na saudação e o ramo de fora do horário usa o mesmo protocolo no ticket de retorno. Gerar depois da bifurcação deixaria um dos caminhos sem protocolo.

### A URA fala sempre com a mesma voz?

A voz é escolhida em cada elemento `aiTts` (provedor, modelo e voz). Mantenha a mesma combinação em todos os elementos do fluxo — trocar a voz no meio do atendimento soa como outra empresa. A abertura, o menu e as despedidas podem usar áudio fixo da galeria, o que também reduz custo.

### O cliente pode digitar antes de o menu terminar?

Sim, quando o `callPlayAudio` está com `stopOnUserInput=true`. É o ajuste que evita a reclamação mais comum de URA: cliente que já sabe a tecla e é obrigado a ouvir o menu inteiro.

### Por que comparar só o último dígito em vez de `{{call_digits}}`?

Porque o conteúdo de `call_digits` pode carregar mais de um dígito, dependendo do que foi digitado antes. Comparar o último dígito normaliza o menu e evita o defeito silencioso de ramo que nunca casa. Se você precisa do valor inteiro (por exemplo, um código de convênio), use um aguardo dedicado e valide o tamanho antes de comparar.

### A consulta externa pode usar POST com token?

Pode. Use `dataType="json"`, `method="post"`, `data` com os campos e `headers` com a autorização. O token deve estar em variável global da fila e ser lido com `globalVars` — nunca escrito no código do elemento.

### O que acontece se a API externa estiver fora do ar?

O `request` estoura o `timeout`, grava o status da falha e o fluxo continua. No exemplo, um segundo `jscode` detecta o corpo vazio e usa o texto neutro “sua região”. A ligação segue para o menu — a URA nunca depende do terceiro para atender.

### Por que a oportunidade é criada antes da transferência?

Para o atendente receber a chamada com o contexto pronto. Criar depois faria o registro nascer sem vínculo com o atendimento e sem o protocolo que o cliente ouviu. A oportunidade é associada ao contato atual quando existe.

### A tarefa de retorno precisa de oportunidade?

Não, mas ajuda. No exemplo a tarefa aponta para a oportunidade criada no mesmo ramo, usando a variável de resultado (`{{opp_ret_id}}`). Sem oportunidade, informe `0` em `opportunityId`.

### O ticket do fora do horário vai para qual fila?

Para a fila definida no motivo do ticket. O elemento não escolhe fila: ele herda a cadeia de escalonamento do motivo. Motivo sem fila válida faz o ticket não ser criado — confira o motivo antes de testar.

### Por que a URA não transfere para o celular do dentista?

Porque o PABX recusa transferir chamada de cliente externo para número externo, inclusive com zero na frente. O destino da transferência é sempre interno: ramal, fila, grupo de toque ou outra URA. Para falar com alguém fora, use ramal registrado em aparelho ou softphone.

### A chamada foi transferida mas não tocou em ninguém. O que olhar?

Três coisas, nesta ordem. Primeiro a estratégia da fila: em `rrmemory` ela toca um integrante por vez e gira — parece que só um ramal existe. Em `ringall` todos tocam juntos. Segundo, o tempo de espera máxima: quando ele estoura, a chamada é encerrada mesmo com gente disponível. Terceiro, o softphone do outro lado: registro ativo e aplicativo em modo de alerta, sem não perturbe. No CDR, duas pernas com o mesmo horário indicam toque simultâneo; pernas de 15 ou 20 segundos em sequência indicam rodízio.

### A oportunidade foi criada, mas ninguém a encontra no CRM. Por quê?

Funil criado por API nasce sem grupos de acesso e fica invisível para todos, inclusive para o administrador. Confira os grupos na aba de permissões do funil. E lembre que o elemento não atribui responsável: a oportunidade aparece na etapa, mas não em “minhas oportunidades”.

### Como reproduzo esse fluxo na minha instância?

Baixe o `.ivr` e use *Importar* na tela de fluxo, ou envie o `.txt` pela API. Depois troque: o horário de funcionamento, os números de destino (ramal, fila, grupo), o funil e as etapas do CRM, o motivo do ticket, o usuário responsável e o assistente de IA. Os identificadores numéricos de funil, etapa e motivo são os únicos que não aceitam variável — por isso precisam ser trocados à mão.

### Como faço o oposto: uma URA só para fora do horário?

Inverta o gate: use `businesshoursCheck` com o ramo aberto indo direto para a transferência e o ramo fechado com o roteiro de ticket. Em muitos clientes é exatamente isso que se quer — a URA só existe quando não há ninguém para atender.

---

# Guia Completo de Troncos SIP (Trunks)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/pabx-troncos.html*

**Resumo.** Aprenda a configurar Troncos SIP convencionais de operadoras VoIP e o Tronco PJSIP seguro (TLS/SRTP) para números oficiais da WhatsApp Cloud API (Meta).

*Figura: Interface de configuração de Tronco PJSIP em Connectivity › Trunks.*

## 1. O que é um Tronco (Trunk)?

O **Tronco SIP** é o canal digital de comunicação que conecta o PABX Fácil (Asterisk) ao mundo externo. É através dos troncos que as chamadas originadas em telefones convencionais, celulares ou chamadas de voz via WhatsApp chegam até a sua central e que as ligações feitas pelos seus atendentes saem para os clientes.

> **Regra de Ouro:** Sempre que alterar qualquer configuração de tronco, clique em **Submit** no rodapé da página e em seguida na barra **Apply Config** no topo.

## 2. Tipos de Troncos Suportados

- **Tronco SIP Convencional (Operadora VoIP / PSTN):** Utiliza autenticação por IP ou Usuário/Senha (SIP Registration), transportado via UDP/TCP padrão e codecs como G.711 (alaw/ulaw) ou G.729.
- **Tronco WhatsApp Cloud API (Meta):** Utiliza criptografia de mídia **SRTP**, transporte seguro **TLSv1.2**, autenticação de entrada via cabeçalho SIP e codec de alta fidelidade **Opus**.

---

## 3. Configuração Passo a Passo: Tronco WhatsApp Cloud API (Meta)

Esta configuração permite receber e realizar chamadas de voz oficiais do WhatsApp diretamente na plataforma.

### Passo 1: Habilitar Telefonia no AtenderBem

No painel do AtenderBem, acesse `Configurações › Filas`. No número WhatsApp Cloud API Oficial, clique no botão **"Configurar telefonia"**. O sistema exibirá o Servidor SIP gerado (com sufixo `-direct`) e a senha.

### Passo 2: Instalar Certificado SSL Let's Encrypt no PABX

*Figura: Geração de certificado Let's Encrypt no menu Admin › Certificate Management.*

1. No PABX, acesse `Admin › Certificate Management › + New Certificate › Generate Let's Encrypt Certificate`.
2. No campo **Certificate Host Name**, insira exatamente o hostname fornecido pelo AtenderBem (com o sufixo `-direct` ).
3. Preencha o e-mail do administrador, selecione o país e clique em **Generate**.
4. Acesse `Settings › Asterisk SIP Settings › SIP Settings (chan_pjsip)`. Na seção **TLS/SSL**, selecione o certificado criado e configure o **SSL Method** como `tlsv1_2`.
5. Na aba **General SIP Settings**, na seção **Audio Codecs**, marque a opção `opus`.

### Passo 3: Criar o Tronco PJSIP no FreePBX

Acesse `Connectivity › Trunks › + Add Trunk › Add SIP (chan_pjsip) Trunk` e preencha rigorosamente conforme a tabela abaixo:

| Aba do FreePBX | Parâmetro | Valor Obrigatório | Explicação Técnica |
|---|---|---|---|
| General | Trunk Name | `5511987654321` | Número do WhatsApp com DDI (55) + DDD (11) + Número (12 dígitos no total). |
| General | Outbound CallerID | `5511987654321` | Identificador que será enviado nas chamadas efetuadas. |
| pjsip Settings › General | Authentication | `None` | A Meta não utiliza autenticação SIP tradicional por REGISTER. |
| pjsip Settings › General | Registration | `None` | O canal opera via roteamento direto por IP/TLS. |
| pjsip Settings › General | SIP Server | `wa.meta.vc` | Servidor oficial de telefonia da Meta. |
| pjsip Settings › General | Context | `from-pstn` | Contexto padrão do Asterisk para entrada de chamadas externas. |
| pjsip Settings › General | Transport | `0.0.0.0-tls` | Exige transporte seguro criptografado com o certificado instalado. |
| pjsip Settings › Advanced | Media Encryption | `srtp` | Criptografia obrigatória dos pacotes de áudio (RTP). |
| pjsip Settings › Advanced | Match Inbound Auth | `Auth username` | Identificação da chamada de entrada pelo cabeçalho de usuário. |
| pjsip Settings › Codecs | Codecs habilitados | Marcar `opus` e desmarcar incompatíveis | O WhatsApp utiliza áudio em banda larga com codec Opus. |

### Passo 4: Verificação de Status

Após clicar em **Submit** e **Apply Config**, vá até `Reports › Asterisk Info`. Na seção *Chan_PJSIP Registrations / Channels*, o tronco recém-criado deve constar com status **ONLINE**.

---

## 4. Configuração de Tronco SIP Convencional (Operadora VoIP)

Para troncos fornecidos por operadoras como Vivo, Embratel, TotalVoice, Directcall ou provedores SIP locais:

| Parâmetro PJSIP | Valor Típico (Exemplo) | Descrição |
|---|---|---|
| Trunk Name | `Tronco_Operadora_Principal` | Nome de identificação interna. |
| Outbound CallerID | `"Empresa" <1130902755>` | Número do telefone fixo principal ou DDR. |
| Authentication | `Outbound` | Exige usuário e senha para discar. |
| Registration | `Send` | O PABX envia registro periódico para a operadora. |
| SIP Server | `sip.operadora.com.br` | Host ou IP fornecido pela operadora. |
| Username / Secret | `usuario_sip` / `senha_forte` | Credenciais fornecidas no contrato VoIP. |
| Codecs | `alaw, ulaw, g729` | Codecs padrão da rede pública de telefonia. |

## 5. Diagnóstico de Troncos via Linha de Comando (CLI)

Execute no terminal SSH para verificar a saúde dos troncos:

```
# Verificar status de troncos PJSIP registrados:
asterisk -rx "pjsip show registrations"

# Listar todos os endpoints de troncos e ramais:
asterisk -rx "pjsip show endpoints"

# Testar se a porta TLS 5061 está escutando:
netstat -tulpn | grep 5061
```

### Comandos PJSIP complementares

Comandos adicionais do acervo para inspeção fina de troncos e ramais no mesmo terminal SSH:

| Comando | O que faz | Uso prático |
|---|---|---|
| `pjsip show contacts` | Lista todos os contatos registrados. | Mostra quais endpoints estão registrados no momento. |
| `pjsip show endpoint <nome>` | Mostra os detalhes de um endpoint específico. | Confere a configuração de um tronco ou ramal (ex.: `pjsip show endpoint 2000` ). |
| `pjsip show transports` | Lista os transportes configurados. | Mostra os transportes UDP/TCP/TLS ativos (ex.: o transporte `0.0.0.0-tls` do tronco Meta). |
| `pjsip qualify endpoint <nome>` | Envia um OPTIONS para verificar se o endpoint está online. | Testa se o tronco/ramal está acessível antes de abrir chamado. |
| `pjsip show channelstats` | Mostra estatísticas de canais PJSIP. | Exibe métricas de qualidade como MOS, jitter e perda de pacotes de uma chamada em curso. |
| `pjsip set logger on` / `pjsip set logger off` | Ativa/desativa o log de mensagens SIP no console. | Útil para depurar o handshake TLS/SRTP de um tronco (ativar, reproduzir a falha e desativar). |

---

## 6. Conceitos de SIP Trunking: SIP x VoIP, DDR e Canais SIP

Além da configuração prática, vale fixar os conceitos que explicam por que o Tronco SIP é a base da telefonia em nuvem usada pelo PABX Fácil.

### SIP e VoIP não são a mesma coisa

**VoIP** (Voice over Internet Protocol) refere-se a qualquer chamada de voz feita pela internet. **SIP** (Session Initiation Protocol) é uma das tecnologias de protocolo que tornam o VoIP possível — é ele que cria as conexões em tempo real entre dois telefones. Ou seja, todo tronco SIP é VoIP, mas nem toda implantação de VoIP usa SIP.

### Discagem Direta ao Ramal (DDR)

Com um serviço **DDR**, o provedor conecta o PABX da empresa a um bloco de números de telefone. Esses números virtuais ignoram a linha de recepção principal e vão diretamente para um ramal ou grupo de ramais. O número DDR identifica o telefone e o tronco SIP é o elo entre o telefone identificado e a internet, permitindo que a chamada seja encaminhada ao telefone correto. No PABX, esse número é o **DID Number** preenchido nas Rotas de Entrada.

### Canais SIP e dimensionamento

Cada tronco contém vários **canais SIP** independentes. Um canal SIP equivale a uma linha telefônica — só que digital. Se a empresa costuma fazer 20 chamadas simultâneas, serão necessários 20 canais SIP. Dimensione a quantidade de canais do tronco conforme o volume de ligações simultâneas esperado.

### Por que usar SIP Trunking

- **Redução de custo:** usa a conexão de internet ou rede IP em vez de linhas analógicas caras; ligações de longa distância tornam-se locais por trafegarem pela internet. Segundo o Gartner, a adoção pode reduzir os custos de telefonia em até 50%.
- **Escalabilidade:** adicionar ou remover usuários e largura de banda conforme o crescimento da empresa.
- **Flexibilidade e mobilidade:** as chamadas podem ser direcionadas ao celular ou a qualquer dispositivo com conexão à internet.
- **Produtividade e comunicações unificadas:** consolida voz e dados em uma única rede, caminho natural para uma plataforma de comunicação unificada (UCaaS).

> **Desvantagem relatada:** a única desvantagem citada é o custo inicial de configuração. Em cenários de grande volume de chamadas, o SIP Trunking garante o retorno do investimento inicial.

---

## 7. NAT e Obtenção do IP Externo do PABX

O **IP externo** do PABX é o endereço usado para configurar telefones IP e aplicativos VoIP (como o MicroSIP) que acessam a central pela internet.

1. Acesse o PABX e vá em `Settings › Asterisk SIP Settings`.
2. Abra a aba **General SIP Settings**.
3. Em **NAT Settings**, no campo **External Address**, clique no botão **Detect Network Settings**.
4. O IP será atualizado automaticamente. Utilize o endereço obtido para configurar os acessos externos ao PABX.

> **Quando usar:** mantenha o *External Address* atualizado sempre que o PABX estiver atrás de NAT — é ele que garante que ramais remotos e softphones externos consigam localizar a central.

---

# Rotas de Entrada (Inbound) e Saída (Outbound)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/pabx-rotas.html*

**Resumo.** Aprenda a controlar o tráfego de chamadas: para onde as ligações recebidas devem ir e como direcionar as ligações originadas pelos atendentes com o menor custo.

## 1. Visão Geral do Roteamento Telefônico

O roteamento é o coração operacional do PABX. Ele é dividido em duas direções opostas:

- **Rotas de Entrada (Inbound Routes):** Quando um cliente liga para a empresa através de um tronco (seja PSTN, 0800 ou WhatsApp), a rota de entrada decide o destino: URA, Fila de Espera, Ramal Direto ou Validador de Horário.
- **Rotas de Saída (Outbound Routes):** Quando um atendente disca um número no teclado do Webphone/MicroSIP, a rota de saída avalia o padrão de dígitos (Dial Pattern) e escolhe qual tronco usar.

---

## 2. Rotas de Entrada (Inbound Routes)

Para criar ou editar rotas de entrada, acesse `Connectivity › Inbound Routes` no menu do FreePBX.

| Campo | O que preencher | Exemplo / Finalidade |
|---|---|---|
| Description | Texto descritivo | Ex.: `Entrada_Principal_WhatsApp_Meta` ou `Entrada_0800_Suporte`. |
| DID Number | Número do telefone recebido ou vazio | Preencha com o número exato (ex.: `5511987654321` ). Se deixar em branco, captura qualquer chamada que entrar sem DID específico (Catch-All). |
| CallerID Number | Número de quem liga ou vazio | Deixe em branco para aceitar qualquer cliente, ou informe um número para criar uma rota VIP/exclusiva. |
| Set Destination | Seleção de Destino | Para onde a chamada vai: Time Conditions (Horário), IVR (URA), Queues (Fila), Extensions (Ramal) ou Custom Destinations (ARI Bridge). |

### Exemplo Prático de Rota de Entrada Inteligente

1. O cliente liga para o número do WhatsApp `5511987654321`.
2. A Inbound Route intercepta o DID correspondente.
3. O **Set Destination** aponta para uma **Time Condition** (Horário Comercial).
4. Se estiver dentro do horário (8h às 18h), a ligação é enviada para a **URA Principal**.
5. Se estiver fora do horário, a ligação é enviada para um **Anúncio de Voz** informando o encerramento das atividades do dia.

---

## 3. Rotas de Saída (Outbound Routes) e Padrões de Discagem

Acesse `Connectivity › Outbound Routes` para gerenciar como os atendentes realizam chamadas externas.

### Padrões de Discagem (Dial Patterns)

Os padrões utilizam uma sintaxe especial do Asterisk para interpretar números digitados:

- `X` — Representa qualquer dígito de 0 a 9.
- `Z` — Representa qualquer dígito de 1 a 9.
- `N` — Representa qualquer dígito de 2 a 9.
- `.` — Curinga que representa um ou mais dígitos quaisquer até o final do número.

| Tipo de Chamada | Prepend | Prefix | Match Pattern | Explicação da Regra |
|---|---|---|---|---|
| Celular Local (DDD local) | `5511` | - | `9XXXXXXXX` | O atendente digita 9 dígitos (ex: 987654321) e o PABX adiciona 5511 antes de enviar para a operadora. |
| Fixo Local | `5511` | - | `[2-5]XXXXXXX` | O atendente digita o fixo de 8 dígitos e o PABX adiciona o DDI + DDD automaticamente. |
| DDD Nacional | `55` | `0` | `[1-9][1-9]XXXXXXXX` | O atendente digita com zero na frente (ex: 031987654321). O PABX remove o 0 e adiciona 55. |
| Números 0800 | - | - | `0800XXXXXXX` | Envia a discagem direta sem alteração para o tronco SIP padrão. |

### Sequência de Troncos de Contingência (Trunk Sequence)

No final da configuração da Rota de Saída, defina a lista de troncos em ordem de prioridade:

1. **Tronco 1 (Prioritário):** Tronco VoIP de menor custo / WhatsApp Cloud API.
2. **Tronco 2 (Contingência / Backup):** Tronco de operadora secundária caso o Tronco 1 esteja ocupado, offline ou sem saldo.

## 4. Demais Campos da Rota de Saída no FreePBX

Além dos padrões de discagem e da sequência de troncos, a tela de Rota de Saída do FreePBX possui outros campos e abas que controlam o comportamento da chamada:

| Aba / Campo | O que preencher | Finalidade |
|---|---|---|
| Route Settings › Route Name | Texto de identificação | Nome interno da rota (ex.: `outbound` ). |
| Route Settings › Route CID | Número do CallerID ou vazio | Força um identificador de origem específico para as chamadas desta rota. Deixe em branco para herdar o CallerID do tronco. |
| Route Settings › Route Password | Senha ou vazio | Quando preenchida, exige senha para usar a rota — útil para restringir chamadas de longa distância. |
| Route Settings › Route Type | `Emergency` ou `Intra-Company` | Classifica a rota (emergência ou intra-empresa), afetando como o FreePBX a prioriza no plano de discagem. |
| Route Settings › Music On Hold | Classe de música (ex.: `default` ) | Música de espera reproduzida enquanto a chamada é estabelecida. |
| Route Settings › Time Match | Time Group ou vazio | Restringe a rota a um grupo de horário. Fora da janela definida, a rota não é utilizada. |
| Trunk Sequence for Matched Routes | Lista ordenada de troncos | Define quais troncos atenderão a chamada e em que ordem de prioridade. |
| Dial Patterns | Prefix / Prepend / Match Pattern | Regras de transformação e casamento dos dígitos discados (detalhado na seção 3). |
| Optional Destinations | Destino do PABX | Para onde enviar a chamada quando o tronco estiver congestionado ou indisponível (fallback). |

> **Fallback recomendado:** configure o campo *Optional Destinations* para encaminhar a chamada a um destino interno (ramal, fila ou anúncio) caso todos os troncos da sequência estejam ocupados. Assim o cliente nunca fica sem resposta.

---

## 5. DDR e o Roteamento por DID nas Rotas de Entrada

A **Discagem Direta ao Ramal (DDR)** é o serviço em que o provedor conecta um bloco de números de telefone ao PABX. Cada número virtual ignora a linha de recepção principal e vai diretamente para um ramal ou grupo de ramais. Internamente, esse número chega ao PABX como um **DID** e é casado pelo campo *DID Number* da Rota de Entrada.

1. O provedor entrega o bloco de números e o tronco SIP associado a ele.
2. Cada número do bloco deve ter uma Inbound Route com o seu *DID Number* preenchido (ou uma rota Catch-All para os não mapeados).
3. O *Set Destination* define o destino final: ramal, fila, URA ou validador de horário.
4. O tronco SIP serve de elo entre o número identificado e a internet, encaminhando a chamada ao destino certo.

---

# Gestão de Ramais (Extensions) e Softphones

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/pabx-ramais.html*

**Resumo.** Como criar e administrar ramais PJSIP, configurar telefones físicos/MicroSIP, habilitar gravação de chamadas e vincular o Webphone ao sistema AtenderBem.

*Figura: Painel de gerenciamento de ramais em Applications › Extensions.*

## 1. O que é um Ramal (Extension)?

O **Ramal** é o ponto de terminação individual de cada atendente ou estação de trabalho. Ele permite que os colaboradores conversem gratuitamente entre si dentro da empresa e recebam ou realizem chamadas externas através dos troncos SIP.

| Tipo de Ramal | Onde é Utilizado | Protocolo / Recomendação |
|---|---|---|
| Ramal Webphone (Navegador) | Diretamente dentro do painel do AtenderBem, sem instalar nada. | PJSIP / WebRTC (Recomendado para agentes de atendimento). |
| Ramal Softphone (Computador) | Aplicativos de desktop como MicroSIP, Zoiper ou Linphone. | PJSIP / SIP UDP/TCP (Recomendado para estações administrativas). |
| Telefone IP Físico / ATA | Aparelhos de mesa físicos (Yealink, Grandstream, Intelbras). | PJSIP / SIP UDP com registro no IP público do PABX. |

---

## 2. Passo a Passo: Criando um Ramal PJSIP no FreePBX

1. No menu do PABX, acesse `Applications › Extensions › Add Extension › Add New PJSIP Extension`.
2. **Aba General:**
  - **User Extension:** Número numérico do ramal (ex.: `1001`, `1002`, `2001` ).
  - **Display Name:** Nome do atendente ou departamento (ex.: `Carlos Silva - Suporte` ).
  - **Outbound CID:** Identificador enviado ao discar externamente (opcional, pode herdar do tronco).
  - **Secret:** Senha alfanumérica forte gerada pelo sistema. *Copie este valor!*
3. **Aba Recording Options (Gravação de Voz):**
  - **Inbound External Calls:** Definir como `Force` ou `Yes` para gravar todas as ligações recebidas de clientes.
  - **Outbound External Calls:** Definir como `Force` ou `Yes` para gravar todas as ligações feitas pelos atendentes.
4. **Aba Voicemail (Caixa Postal - Opcional):**
  - Habilite `Status = Enable`, defina uma senha numérica e insira o e-mail do atendente para receber o áudio da mensagem por e-mail em formato WAV.
5. Clique em **Submit** e depois em **Apply Config** no topo da tela.

---

## 3. Vinculando o Ramal ao Atendente no AtenderBem

Após criar o ramal no PABX, é necessário vinculá-lo ao cadastro do operador no sistema omnichannel:

*Figura: Tela de edição de usuário em Configurações › Usuários no AtenderBem.*

1. No sistema AtenderBem, acesse `Configurações › Usuários`.
2. Localize o atendente na listagem e clique no ícone de edição.
3. Nas opções do formulário, ative a chave **"Habilitar softphone"**.
4. No campo **Ramal**, informe o número da extension criada (ex.: `1001` ).
5. No campo **Senha**, cole o `secret` copiado do PABX.
6. Clique em **Salvar**.

> **Verificação em Tempo Real:** Quando o atendente fizer login no AtenderBem, o ícone do telefone no cabeçalho ficará **Verde** indicando registro SIP com sucesso. No PABX, execute `asterisk -rx "pjsip show endpoints"` para ver o ramal em estado *Available / Reachable*.

---

## 4. Configuração em Aplicativos Softphone (Ex: MicroSIP)

Caso o atendente utilize um aplicativo desktop (MicroSIP):

- **Account Name:** Nome do atendente (ex.: `Carlos` ).
- **SIP Server:** IP Externo do PABX (obtido no Asterisk SIP Settings) ou domínio (ex.: `pabx.suaempresa.com.br` ).
- **User / Login:** Número do ramal (ex.: `1001` ).
- **Password:** O `secret` do ramal.
- **Media Encryption:** Desativado para conexões locais padrão ou *Mandatory SRTP* se configurado com TLS.

---

## 5. Tipo do Ramal no PABX Fácil: Softphone vs Webphone

Além do cadastro do protocolo (PJSIP), o PABX Fácil permite classificar o ramal pelo seu **tipo de uso**, determinando em qual interface ele será consumido:

| Tipo do Ramal | Para que Serve |
|---|---|
| Tipo Softphone | Usado por softwares de desktop (MicroSIP e similares) e por telefones IP físicos. |
| Tipo Webphone | Usado dentro do sistema de atendimento (navegador), sem instalação de software no posto de trabalho. |

> A definição do **tipo** é feita no PABX. O vínculo do ramal com o atendente continua sendo feito em `Configurações › Usuários`, conforme a seção 3.

---

## 6. Aba Advanced do Ramal PJSIP (WebRTC e Mídia)

Para que o ramal opere como **webphone** no navegador, é preciso habilitar os parâmetros de conectividade de mídia na aba `Advanced` do formulário *Add PJSIP Extension*. Conforme o guia do parceiro, estes campos devem estar definidos como `Yes`:

| Parâmetro (aba Advanced) | Valor Recomendado | Finalidade |
|---|---|---|
| Enable AVPF | `Yes` | Habilita o perfil de feedback de áudio/vídeo (RTCP) usado pelo WebRTC. |
| Enable ICE Support | `Yes` | Permite a descoberta de caminho de mídia (ICE/STUN) para conexões atrás de NAT. |
| Enable WebRTC | `Yes` | Habilita o endpoint para chamadas WebRTC (webphone no navegador). |

1. Acesse `Applications › Extensions` e clique no ícone de editar o ramal desejado.
2. Abra a aba **Advanced** (role a página, os parâmetros ficam mais abaixo).
3. Ajuste **Enable AVPF**, **Enable ICE Support** e **Enable WebRTC** para `Yes`.
4. Clique em **Submit** e depois em **Apply Config**.

---

## 7. Atualizar o NAT e Obter o IP Externo do PABX

O **IP externo** é o endereço usado para configurar telefones IP e aplicativos VoIP (tipo MicroSIP) que se conectam de fora da rede local. Sem o IP externo correto no NAT, ramais externos não conseguem registrar.

1. No PABX, acesse `Settings › Asterisk SIP Settings`.
2. Abra a aba **General SIP Settings**.
3. Em **NAT Settings**, no campo **External Address**, clique no botão **Detect Network Settings**.
4. O IP será atualizado automaticamente — utilize-o para configurar os acessos externos (softphones e telefones IP).

> O mesmo IP externo detectado aqui é o valor a informar no campo **SIP Server** dos aplicativos softphone (veja a seção 4).

---

## 8. Diagnóstico de Ramais via CLI

Comandos Asterisk úteis para conferir o cadastro e o registro dos ramais:

```
# Lista todos os ramais (endpoints PJSIP) cadastrados:
asterisk -rx "pjsip show endpoints"

# Exibe a configuração detalhada do ramal 2000:
asterisk -rx "pjsip show endpoint 2000"

# Ramais registrados no momento:
asterisk -rx "pjsip show contacts"
asterisk -rx "pjsip show registrations"

# Transportes configurados (UDP / TCP / TLS):
asterisk -rx "pjsip show transports"

# Testa se o ramal responde (envia OPTIONS ao endpoint):
asterisk -rx "pjsip qualify endpoint 2000"
```

> Para depurar o registro SIP em detalhe, ative `asterisk -rx "pjsip set logger on"` (e desative depois com `pjsip set logger off`) para visualizar os pacotes SIP no console.

---

# Filas de Atendimento (Queues)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/pabx-filas.html*

**Resumo.** Como criar e gerenciar filas de espera no FreePBX, configurar estratégias de distribuição entre atendentes, tempos de transbordo e música de espera.

## 1. O que é uma Fila de Atendimento?

Uma **Fila (Queue)** organiza o fluxo de ligações quando há mais clientes ligando do que atendentes disponíveis. O cliente permanece ouvindo uma música de espera e mensagens periódicas (ex.: *"Sua posição na fila é 2..."*) enquanto o sistema busca o próximo operador de acordo com a regra de distribuição configurada.

---

## 2. Estratégias de Distribuição (Ring Strategies)

Ao criar uma fila em `Applications › Queues`, a escolha da estratégia determina a experiência de atendimento e a divisão da carga de trabalho:

| Estratégia | Como Funciona | Cenário Recomendado |
|---|---|---|
| ringall | Toca em todos os ramais livres ao mesmo tempo. O primeiro que atender pega a chamada. | Equipes pequenas ou suporte emergencial / vendas de alta velocidade. |
| rrmemory (Round-Robin com Memória) | Distribui sequencialmente (1, 2, 3...), lembrando quem atendeu por último para chamar o próximo da lista. | Padrão da Indústria: Distribui as chamadas de forma justa e equilibrada entre toda a equipe. |
| leastrecent | Toca no atendente que está há mais tempo ocioso sem atender chamadas. | Operações de Call Center com foco em nivelamento de ociosidade. |
| fewestcalls | Toca no atendente que recebeu menos chamadas completadas durante o dia. | Equipes com metas de chamadas diárias por operador. |
| random | Escolhe um atendente livre de forma puramente aleatória. | Ambientes onde não há necessidade de fila sequencial. |

---

## 3. Configurações Críticas de uma Fila no FreePBX

Acesse `Applications › Queues › + Add Queue` para parametrizar os seguintes itens:

| Campo / Parâmetro | Valor Recomendado | Finalidade Operacional |
|---|---|---|
| Queue Number | `100` ou `200` | Número de discagem interna da fila. |
| Queue Name | `Suporte_Nivel_1` | Identificação descritiva da fila. |
| Music on Hold Class | `default` ou personalizada | Música ou mensagem institucional tocada durante a espera. |
| Max Wait Time | `300 segundos` (5 minutos) | Tempo limite que o cliente pode ficar aguardando antes do transbordo. |
| Max Callers | `0` (Ilimitado) ou limite | Número máximo de clientes esperando simultaneamente na fila. |
| Agent Timeout | `15 segundos` | Tempo que toca no ramal do atendente antes de passar para o próximo. |
| Retry | `2 segundos` | Tempo de intervalo antes de tentar o próximo atendente. |
| Fail Over Destination | Outra fila / URA / Caixa Postal | Para onde enviar a chamada se o tempo esgotar (Max Wait Time) ou se não houver atendentes logados. |
| Call Recording | `Force` | Obriga a gravação de 100% das chamadas atendidas nesta fila. |

## 4. Membros Estáticos vs Dinâmicos

- **Static Agents (Agentes Estáticos):** Ramais adicionados no campo *Static Agents* da fila (ex.: `PJSIP/1001,0` ). Permanecem sempre conectados na fila.
- **Dynamic Agents (Agentes Dinâmicos):** O atendente entra na fila discando `*45` no teclado do softphone ou através do sistema web do AtenderBem, podendo pausar e despausar conforme sua jornada.

---

## 5. Comandos de Gerenciamento de Filas via CLI

```
# Exibir status completo da fila 100 (membros, tempo de espera e chamadas):
asterisk -rx "queue show 100"

# Pausar o ramal 1001 na fila 100 (ex: saída para almoço/pausa):
asterisk -rx "queue pause member PJSIP/1001 from 100"

# Despausar o ramal 1001 na fila 100:
asterisk -rx "queue unpause member PJSIP/1001 from 100"

# Resetar estatísticas de atendimento da fila:
asterisk -rx "queue reset stats 100"
```

---

## 6. Fila de Telefonia (URA): Integrando o PABX ao Omnichannel

Além das filas internas do FreePBX (Queues), é possível receber chamadas do PABX em uma **Fila de Telefonia (URA)** do Omnichannel. O vínculo é feito por um *Custom Destination* que aponta para a ponte ARI (`ari-bridge`) consumida pelo sistema de atendimento.

### 6.1 Criar o Custom Destination no PABX

1. No PABX, acesse `Admin › Custom Destinations`.
2. Clique no botão **Add Destination**.
3. Preencha os campos:
  - **Target:** `ari-bridge,apptest,1` (o nome `apptest` pode ser alterado).
  - **Destination Quick Pick:** `(pick destination)`.
  - **Description:** descrição do destino (ex.: *Enviar para a fila apptest* ).
  - **Notes:** informações adicionais (opcional).
  - **Return:** `No`.
4. Clique em **Submit** e depois em **Apply**.

### 6.2 Criar a Fila de Telefonia (URA) no Omnichannel

1. No sistema de atendimento, acesse `Configurações › Filas` e clique em **+ Adicionar**.
2. No campo **Nome da fila**, informe exatamente o **mesmo nome** criado no *custom-destination* do PABX (no exemplo, `apptest` ).
3. No campo **Tipo**, selecione **Telefonia (URA)**.
4. Em **Configurações** da fila, na opção **Enviar para a URA**, crie uma nova URA do tipo *URA Avançada (telefonia)* ou atribua uma já existente do mesmo tipo.

> O nome informado após `ari-bridge,` no PABX precisa ser **idêntico** ao nome da fila no Omnichannel. Divergência de nome impede que a chamada seja entregue ao atendimento.

---

## 7. Comandos Adicionais de Filas via CLI

Complementando os comandos da seção 5, estes comandos gerenciam membros, prioridade e recarga das filas:

```
# Adiciona o ramal 2000 como membro da fila 100:
asterisk -rx "queue add member PJSIP/2000 to 100"

# Adiciona agente estático usando interface Local:
asterisk -rx "queue add member Local/7078@from-queue/n to 200"

# Remove o ramal 2000 da fila 100:
asterisk -rx "queue remove member PJSIP/2000 from 100"

# Define a penalidade (prioridade) do membro 2000 na fila 100:
asterisk -rx "queue set penalty PJSIP/2000 5 from 100"

# Recarrega todas as filas sem reiniciar o Asterisk:
asterisk -rx "queue reload all"

# Exibe as regras definidas no queuerules.conf:
asterisk -rx "queue show rules"
```

> Na penalidade, **valor menor = prioridade maior**: membros com penalidade baixa são chamados antes dos demais quando a fila distribui uma chamada.

---

# Gravações de Áudio, Anúncios e Menus de URA (IVR)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/pabx-ura-audios.html*

**Resumo.** Como fazer upload de áudios profissionais, criar mensagens informativas (Announcements) e estruturar menus vocais interativos de autoatendimento.

## 1. Gravações do Sistema (System Recordings)

As **Gravações do Sistema** são a base sonora da central. Elas contêm as vozes que os clientes escutam ao ligar para a empresa.

> **Padrão Técnico de Áudio para Telefonia:** Para máxima clareza e compatibilidade com o Asterisk, os arquivos de áudio devem estar no formato **WAV PCM, 16-bit Mono, taxa de amostragem de 8000 Hz ou 16000 Hz**. Arquivos em MP3 ou estéreo sofrem conversão e podem gerar ruído.

### Como cadastrar um áudio no FreePBX:

1. No menu do PABX, acesse `Admin › System Recordings › + Add Recording`.
2. Clique em **Upload Recording** e selecione o arquivo `.wav` gravado em seu computador.
3. Defina um **Name** descritivo (ex.: `Audio_Menu_Principal` ou `Audio_Fora_Horario` ).
4. Clique em **Save** e aplique as alterações com **Apply Config**.

---

## 2. Anúncios Informativos (Announcements)

Um **Anúncio (Announcement)** reproduz uma mensagem gravada para o cliente e, imediatamente após o fim da fala, transfere a chamada para o próximo destino automaticamente, sem esperar interação de teclas.

### Casos de uso comuns:

- *"Esta ligação está sendo gravada para fins de controle de qualidade..."* ➔ Direciona para a **Fila de Atendimento**.
- *"Nosso horário de atendimento é de segunda a sexta, das 8h às 18h..."* ➔ Direciona para **Desligar (Hangup)** ou **Caixa Postal**.
- *"Estamos realizando manutenção técnica preventiva..."* ➔ Direciona para a **URA de Emergência**.

Para configurar, acesse `Applications › Announcements › + Add Announcement`, selecione a gravação cadastrada no campo *Recording* e defina o destino final em *Destination after playback*.

---

## 3. Criação de URA / IVR (Interactive Voice Response)

A **URA (IVR)** é o menu eletrônico que orienta o cliente: *"Olá, bem-vindo à Central de Atendimento! Digite 1 para Suporte Técnico, 2 para Financeiro, ou 3 para Vendas."*

*Figura: Fluxo lógico de decisão por DTMF na URA do PABX: Dígito 1 encaminha para a Fila Suporte, Dígito 2 para a Fila Financeiro e Timeout ou opção inválida repete o áudio do menu.*

### Passo a passo no FreePBX (`Applications › IVR`):

1. Acesse `Applications › IVR › + Add IVR`.
2. Defina o **IVR Name** (ex.: `URA_Principal_Diurna` ).
3. No campo **Announcement**, selecione a gravação com as opções de menu (ex.: `Audio_Menu_Principal` ).
4. **Timeout:** Defina o tempo de espera pelo dígito do cliente (padrão: `5 segundos` ).
5. **Invalid Retries:** Número de tentativas permitidas se o cliente digitar uma opção inexistente (ex.: `2` ).
6. **Timeout Destination:** O que fazer se o cliente não digitar nada (ex.: repetir o menu ou transferir para a recepção).
7. **Tabela de Entradas (IVR Entries):** Mapeie os dígitos numéricos para seus destinos:
  | Dígito DTMF | Destino (Destination) | Descrição |
  |---|---|---|
  | `1` | Queues › Fila_Suporte | Direciona para os técnicos de suporte. |
  | `2` | Queues › Fila_Financeiro | Direciona para faturamento/cobrança. |
  | `3` | Queues › Fila_Comercial | Direciona para o time de vendas. |
  | `9` | Extensions › 1000 (Recepção) | Atendimento humano geral. |
  | `t` (Timeout) | IVR › URA_Principal_Diurna | Repete o menu caso nada seja digitado. |
  | `i` (Invalid) | Announcements › Opcao_Invalida | Toca aviso de opção incorreta. |
8. Clique em **Submit** e em **Apply Config**.

> **URA = Unidade de Resposta Audível.** É o recurso de autoatendimento que resolve demandas simples sem intervenção humana — por exemplo: consulta de 2ª via de fatura, atualização de dados de contato, confirmação de pagamento, verificação de faturas em atraso, agendamento/cancelamento de visita técnica. Cada um desses serviços pode virar um dígito do menu ou um bloco do fluxo.

---

## 4. Vinculação da URA de Telefonia ao Sistema Omnichannel

Nem toda URA precisa viver dentro do FreePBX. Em vez de montar a árvore toda no PABX, é possível entregar a chamada para o **Sistema de Atendimento (Omnichannel)** por meio de uma fila do tipo **Telefonia (URA)**. Neste modelo, o PABX faz apenas o "handoff" da ligação via *Custom Destination* e o fluxo de decisão é construído no construtor visual de URAs da plataforma.

> **Quando usar este modelo:** quando o menu precisa continuar dentro do sistema de atendimento — para reaproveitar blocos modernos (Pesquisas, Horário de Atendimento, IA) e centralizar relatórios. A URA tradicional do FreePBX continua válida para árvores simples que não dependem de dados da plataforma.

### Passo a passo da vinculação:

1. No PABX, acesse `Admin › Custom Destinations › + Add Destination`.
2. No campo **Target**, informe o destino no formato `ari-bridge,<nome_da_fila>,1` — por exemplo, `ari-bridge,apptest,1` (o nome `apptest` é livre e deve ser reaproveitado no próximo passo).
3. Preencha **Description** e **Notes** de forma descritiva (ex.: *"Enviar para a fila apptest"* ) e mantenha **Return** em `No`.
4. Clique em **Submit** e depois em **Apply Config** para publicar o destino no PABX.
5. No sistema de atendimento, vá em `Configurações › Filas › + Adicionar` e crie uma fila com o **MESMO NOME** usado no Custom Destination (no exemplo, `apptest` ). O **Tipo** da fila deve ser `Telefonia (URA)`.
6. Na aba **Conexão** da fila, ative a chave **Habilitar Servidor** e clique em **Salvar**.
7. Em `Configurações` da fila, na opção **Enviar para a URA**, crie uma nova URA do tipo `URA Avançada (telefonia)` ou atribua uma já existente do mesmo tipo.

| Campo (Custom Destination) | Valor de Exemplo | Observação |
|---|---|---|
| Target | `ari-bridge,apptest,1` | Formato `ari-bridge,<nome>,1`. O nome precisa bater com o nome da fila criada na plataforma. |
| Destination Quick Pick | `(pick destination)` | Seleção rápida opcional do destino. |
| Description | `Enviar para a fila apptest` | Texto livre para identificar o destino na lista. |
| Notes | Informações adicionais | Campo opcional de anotação interna. |
| Return | `No` | Define se o destino retorna ao fluxo anterior (manter `No` ). |

> **Atenção ao nome da fila:** o vínculo depende do nome idêntico nos dois lados (PABX e plataforma). Um destino `ari-bridge` apontando para uma fila inexistente resulta em chamada sem tratamento — confira o nome antes de aplicar as mudanças.

---

## 5. Pesquisas de Satisfação em URAs (v13+)

A partir da versão 13, o **Módulo de Pesquisas** substitui os fluxos longos e repetitivos de perguntas dentro da URA. Em vez de encadear dezenas de blocos de "digite 1 a 5", a pesquisa é montada uma única vez em `Configurações › Pesquisas` e reaproveitada no fluxo por blocos dedicados.

| Elemento de URA / Fluxo | Função |
|---|---|
| Gerar Link de Pesquisa | Cria uma URL única de acesso externo à pesquisa, com validade configurável em dias (mínimo de 1 dia). A URL é gravada em uma variável e deve ser enviada ao cliente (ex.: por WhatsApp). |
| Submeter Resposta de Pesquisa | Registra respostas vindas de outros canais: interação direta no atendimento, preenchimento por agentes ou processamento via IA ( Processar com IA ), mapeando variáveis de fluxo para os campos da pesquisa. |
| Completar Resposta de Pesquisa | Complementa perguntas ocultas do formulário, preenchendo metadados por automação. |

### Variáveis e regras de negócio:

- Cada pergunta expõe duas chaves em tempo de execução: `survey_q_<id>` (valor bruto) e `survey_q_<id>_label` (rótulo amigável).
- O **id** é numérico e incremental, gerado no cadastro da pergunta.
- Links gerados dinamicamente aceitam **uma única submissão**: uma segunda tentativa retorna "Link já utilizado".
- Links não respondidos dentro do prazo de validade expiram automaticamente por timeout.
- É possível configurar uma **Automação Pós-Resposta**, disparada assim que o cliente envia o formulário, para tratar as respostas em um fluxo assíncrono.

---

## 6. Horário de Atendimento Dentro do Fluxo da URA

Nos fluxos de URA e automação, o expediente pode ser validado por um elemento nativo de **Horário de Atendimento**, configurado com o ID do horário desejado. O sistema avalia automaticamente dias, feriados e datas especiais no momento da chamada e direciona o cliente para a saída **Aberto** ou **Fechado**.

> **Fluxo único para todos os casos fora de horário:** usando as variáveis `bh_reason_label` e `bh_reason`, é possível saber *por que* o horário está fechado (data especial, feriado, fora do expediente) e ramificar dentro do mesmo fluxo com mensagens diferentes para cada situação.

---

# Condições de Horário (Time Conditions & Time Groups)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/pabx-horarios.html*

**Resumo.** Como automatizar a abertura e o fechamento da central telefônica por dia e horário, tratar feriados e configurar códigos de sobreposição manual.

## 1. Visão Geral do Controle Temporal

As **Condições de Horário** garantem que os clientes sejam atendidos pela equipe durante o expediente e recebam mensagens adequadas quando ligarem fora do horário comercial, à noite ou aos finais de semana e feriados.

A configuração opera sempre em duas etapas complementares:

1. **Time Group (Grupo de Horários):** Define o calendário (quais dias e horários a empresa funciona).
2. **Time Condition (Condição de Decisão):** Testa se a chamada atual está dentro do grupo de horários e direciona para o destino A (aberto) ou B (fechado).

---

## 2. Passo 1: Criando o Time Group (`Applications › Time Groups`)

Acesse `Applications › Time Groups › + Add Time Group` e cadastre as faixas de trabalho da empresa:

| Linha / Regra | Horário Início / Fim | Dias da Semana | Meses / Dias do Mês |
|---|---|---|---|
| Regra 1: Seg a Sex | `08:00` às `18:00` | Segunda a Sexta (Monday-Friday) | Todos |
| Regra 2: Sábado (Plantão) | `08:00` às `12:00` | Sábado (Saturday) | Todos |
| Feriados Exceção | - | - | Cadastrar data exata (ex.: 25 de Dezembro) com horário vazio para fechar o dia todo. |

---

## 3. Passo 2: Criando a Time Condition (`Applications › Time Conditions`)

Acesse `Applications › Time Conditions › + Add Time Condition` e configure os destinos de atendimento:

| Campo | Valor Configurado | Comportamento no Sistema |
|---|---|---|
| Time Condition Name | `Horario_Comercial_Geral` | Identificação descritiva. |
| Time Group | `Horario_Comercial_Seg_Sex` | O grupo de horários criado no Passo 1. |
| Destination if time matches (Dentro do Horário) | `IVR › URA_Principal` ou `Queues › Suporte` | Quando o cliente liga em horário útil, entra no atendimento normal. |
| Destination if time does not match (Fora do Horário) | `Announcements › Fora_Horario` | À noite ou aos domingos, toca o áudio informativo e desliga ou vai para a caixa postal. |
| Override Code (Código de Sobreposição) | Ex.: `*271` | Código que o gerente pode discar no ramal para forçar abertura ou fechamento manual em emergências. |

> **Como conectar à rota:** Após criar a Time Condition, vá em `Connectivity › Inbound Routes` na rota do seu número de telefone e altere o *Set Destination* para apontar para a **Time Condition: Horario_Comercial_Geral**.

---

## 4. Módulo de Horário de Atendimento da Plataforma (v13+)

Além das **Time Conditions** do FreePBX (tratadas nos passos 1 a 3), o Sistema de Atendimento conta, desde a **versão 13**, com um **módulo nativo de Horário de Atendimento**. Ele é integrado ao resto do sistema e dispensa as antigas "Tabelas de Horário" espalhadas em cada fluxo. A parametrização fica em `Cadastros › Horários`.

> **Os dois mecanismos convivem.** As Time Conditions do FreePBX controlam o roteamento das *rotas de entrada* (telefonia). O módulo nativo da plataforma controla o expediente de **filas, usuários e fluxos de URA/automação**. Use cada um na camada correspondente.

### 4.1 Feriados

Em `Cadastros › Horários › Feriados` são registrados todos os feriados considerados pela empresa. Após cadastrados, ficam em uma lista com resumo das informações e a chave **Ativo**.

| Campo | Descrição |
|---|---|
| Nome | Nome do feriado que está sendo cadastrado. |
| Data | Dia do feriado. O sistema não permite mais de um feriado para a mesma data. |
| Tipo | Nível do feriado: Municipal, Estadual, Nacional ou outro. |
| Recorrente | Se ativado, determina a repetição anual do feriado a partir do momento em que foi cadastrado. |
| Ativo (na lista) | Define se aquele feriado deve ou não ser considerado pelo sistema. |

### 4.2 Horário de Atendimento

Em `Cadastros › Horários › Horário de Atendimento` são criados os expedientes, com comportamento próprio para feriados e datas especiais. É possível ter vários expedientes (por exemplo, um por setor).

| Campo / Aba | Descrição |
|---|---|
| Nome | Nome do expediente criado (pode ser definido por setor). |
| Descrição (opcional) | Para que serve o horário que está sendo criado. |
| Mensagem para clientes (opcional) | Mensagem padrão para quando o cliente entrar em contato fora do expediente. |
| Aba Semanal | Definição dos horários por dia da semana, em período único ou dividido. Permite reaplicar o(s) período(s) definido(s) em outros dias, agilizando dias semelhantes. |
| Aba Feriado | Configuração usada caso o dia atual seja feriado, por meio da chave "Aberto em feriados": desativada, não há expediente (permite configurar apenas a mensagem fora do horário); ativada, há expediente e permite definir o horário padrão a ser seguido nos feriados. |
| Datas Especiais | Exceções de expediente que não são feriados (ex.: Dia da Mulher, aniversário da empresa). Ao adicionar uma data, o sistema exibe as mesmas opções de configuração dos feriados. |
| Visualizar Calendário | Análise visual, por mês, dos dias de expediente, com cores diferentes para cada tipo de data. |
| Testar Configuração | Testa, com base no dia e horário, se o sistema considerará o expediente aberto ou fechado. |

> **Regras de preenchimento da aba Semanal:** os períodos **não podem se sobrepor** e os horários devem seguir ordem **cronológica**.

### 4.3 Prioridade do Sistema para o Expediente

Quando existem várias configurações aplicáveis ao mesmo dia, o sistema decide nesta ordem:

1. **Data Especial:** tem a maior prioridade. Se existir uma data especial para o dia atual, ela é considerada acima de qualquer outra configuração.
2. **Feriado:** se não houver data especial, mas o dia atual for feriado, aplica-se a configuração determinada para feriados.
3. **Horários de Atendimento:** se não houver feriado nem data especial, valem os horários diários padrão.

---

## 5. Aplicação do Horário em Filas, Usuários e URAs

O Horário de Atendimento é vinculado por campo próprio em cada contexto. Em todos eles, o critério do módulo tem **prioridade sobre as tabelas de horário antigas**, que só são avaliadas quando não há horário definido (ou quando o item já está dentro dos conformes).

### Filas

Na aba **Configurações** de cada fila há o campo **Horário de Atendimento** — o horário selecionado é aplicado aos chats vindos por aquela fila. A ordem de avaliação é:

1. **Horário de Atendimento da fila:** primeiro critério, se definido nas configurações da fila.
2. **Tabela de Horário da Fila:** avaliada se não houver horário de atendimento, ou se o item estiver dentro dos conformes.
3. **Tabela de Horários da URA:** considerada se não houver horário de atendimento nem tabela configurada diretamente na fila, ou se estiverem dentro dos conformes.

### Usuários (Agentes e Supervisores)

Nas configurações gerais do usuário há o campo **Horário de Atendimento**, que define o expediente considerado para o login. A ordem de avaliação é:

1. **Horário de Atendimento do usuário:** primeiro critério, se definido nas configurações do usuário.
2. **Tabela de Horário do Usuário:** avaliada se não houver horário de atendimento, ou se o item estiver dentro dos conformes, para determinar o expediente em que o usuário é autorizado a logar.

### URAs e Fluxos de Automação

Durante a criação de URAs ou fluxos, o expediente é aplicado por um elemento nativo do módulo, configurado com o **ID do Horário de Atendimento** desejado. O sistema valida automaticamente todas as definições de dias e datas para o momento atual e direciona para o fluxo **"Aberto"** ou **"Fechado"**.

| Variável | Uso |
|---|---|
| `bh_reason` | Informa o motivo do fechamento em formato de código (ex.: feriado, data especial). |
| `bh_reason_label` | Informa o motivo do fechamento em rótulo legível, pronto para exibição ao cliente. |

> **Fluxo único para todos os casos fora de horário:** com `bh_reason` / `bh_reason_label` em uma condição, é possível ramificar dentro do mesmo fluxo e dar respostas diferentes para data especial, feriado ou simplesmente fora do expediente — sem duplicar blocos.

---

# Custom Destinations e Integração ARI Bridge com AtenderBem

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/pabx-custom.html*

**Resumo.** Como conectar o motor de telefonia do Asterisk à inteligência de URA Avançada e fluxos de atendimento do AtenderBem via ARI (Asterisk REST Interface).

*Figura: Tela de cadastro em Admin › Custom Destinations no FreePBX.*

## 1. O que é o ARI Bridge?

O **ARI (Asterisk REST Interface)** é uma API moderna do Asterisk que permite que aplicações externas controlem canais de voz em tempo real. Através do destino especial `ari-bridge`, o PABX Fácil transfere a chamada recebida para a URA Visual Avançada do sistema **AtenderBem**, permitindo fluxos com inteligência artificial, integração de banco de dados e roteamento dinâmico.

---

## 2. Passo 1: Criando o Custom Destination no FreePBX

1. No menu superior do PABX, acesse `Admin › Custom Destinations`.
2. Clique no botão **+ Add Destination**.
3. **Preencha os campos com os parâmetros exatos:**
  - **Target:** `ari-bridge,NOME_FILA,1` (Exemplo: `ari-bridge,apptest,1` ). *Importante: O nome `apptest` será o identificador da fila no sistema web.*
  - **Description:** `Ponte ARI - URA Telefonia AtenderBem`.
  - **Notes:** `Encaminha chamada de voz para o fluxo de URA do sistema omnichannel`.
  - **Return:** Selecione `No`.
4. Clique em **Submit** e em **Apply Config**.

---

## 3. Passo 2: Criando a Fila no AtenderBem

1. No painel do AtenderBem, acesse `Configurações › Filas › + Adicionar`.
2. No campo **Nome da Fila**, digite **RIGOROSAMENTE O MESMO NOME** informado no target do PABX (no exemplo: `apptest` ).
3. No campo **Tipo da Fila**, selecione a opção **Telefonia (URA)**.
4. Na seção de configurações da fila, na opção **Enviar para a URA**, selecione a URA do tipo *"URA Avançada (telefonia)"* que você deseja que atenda as chamadas.
5. Clique em **Salvar**.

> **Vínculo Estabelecido:** A partir deste momento, qualquer rota de entrada no PABX que tiver como destino este *Custom Destination* entregará a chamada diretamente para o fluxo de URA inteligente do AtenderBem.

---

## 4. Referência dos Campos do Custom Destination

Os campos do formulário de Custom Destination no FreePBX e o que preencher em cada um:

| Campo | O que preencher | Observação |
|---|---|---|
| Target | `ari-bridge,NOME_FILA,1` | Aponta para o destino ARI e para o nome da fila (ex.: `apptest` ). O nome `apptest` pode ser alterado. |
| Destination Quick Pick | Seleção de destino existente | Atalho (pick destination) para reaproveitar um destino já cadastrado no PABX como ponto de partida. |
| Description | Texto descritivo | Descrição do destino (ex.: `Ponte ARI - URA Telefonia AtenderBem` ). |
| Notes | Notas / informações adicionais | Campo livre para documentar a finalidade do destino. |
| Return | `No` | Indica que a chamada não retorna ao ponto de origem após executar o destino. |

> **Nome da fila:** o identificador usado no *Target* (no exemplo, `apptest`) deve ser exatamente o mesmo cadastrado como nome da fila no AtenderBem — é essa correspondência que faz a ponte ARI encontrar a fila correta.

---

## 5. Parâmetros de Integração do Módulo de Telefonia

A comunicação entre o AtenderBem e o Asterisk é definida por um objeto de configuração do módulo de telefonia. Os parâmetros documentados no acervo são:

| Chave | Descrição |
|---|---|
| `enableTelephony` | Habilita ( `true` ) ou desabilita o módulo de telefonia na instância. |
| `asteriskHost` | Endereço do servidor Asterisk que hospeda o PABX. |
| `amiUser` / `amiPort` | Credenciais e porta do Asterisk Manager Interface — AMI ( `5038` por padrão), usado para controlar e monitorar chamadas. |
| `asteriskWssHost` / `asteriskWssPort` | Host e porta do WebSocket seguro ( `2087` ) usado pelo webphone no navegador. |
| `pjsip` | Indica que o driver de canais é o `chan_pjsip` ( `true` ). |
| `asteriskCDREnabled` / `asteriskCDRDBHost` / `asteriskCDRDBName` / `asteriskCDRDBPort` | Habilitação e conexão com o banco de CDR ( `asteriskcdrdb`, porta `3306` ) usado pela auditoria de chamadas. |
| `audioMode` / `audioServer` / `audioPath` | Modo de áudio ( `remote` ) e servidor/caminho onde ficam armazenados os áudios das URAs. |

> **Segurança:** campos de credencial (`amiPass`, `asteriskCDRDBPass`, `audioServerToken`) são segredos da instalação. Nunca os exponha em documentação compartilhada — trate-os como dados sensíveis do cliente.

---

# Auditoria de Chamadas e Análise Profunda de CDR

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/pabx-cdr-auditoria.html*

**Resumo.** Guia completo para decifrar os registros de CDR (Call Detail Record), identificar atendentes que recusam chamadas e executar consultas analíticas em SQL.

## 1. O que é o CDR (Call Detail Record)?

O **CDR** é o log pericial e financeiro gerado pelo Asterisk para cada tentativa ou conclusão de chamada telefônica. Ele registra exatamente quem ligou, para quem, por quanto tempo, qual atendente recebeu, se houve transferência e o nome do arquivo de áudio gravado.

---

## 2. Dicionário Completo das Colunas do CDR

| Coluna | Nome Técnico | Significado e Exemplo Real |
|---|---|---|
| `calldate` | Data e Hora | Momento de início da chamada (ex.: `2026-02-09 14:24:35` ). |
| `clid` | Caller ID Completo | Nome e número de quem originou (ex.: `"11982076263" <11982076263>` ). |
| `src` | Source (Origem) | Número puro do chamador ou ramal de origem. |
| `dst` | Destination (Destino) | Número discado ou código especial (ex.: `1001`, `100`, `s` ). |
| `dcontext` | Contexto | Onde no dialplan a chamada rodou (ex.: `ivr-9`, `ext-queues`, `from-internal` ). |
| `channel` | Canal de Entrada | Canal SIP/PJSIP de entrada (ex.: `PJSIP/wa.meta.vc-00001ba8` ). |
| `dstchannel` | Canal do Atendente | Ramal que recebeu o toque (ex.: `PJSIP/1003-00001ba7` ). |
| `lastapp` | Última Aplicação | Comando executado (ex.: `Queue`, `Dial`, `BackGround`, `Hangup` ). |
| `duration` | Duração Total | Tempo total em segundos desde a entrada até o desligamento. |
| `billsec` | Tempo Cobrado/Falado | Tempo efetivo de conversação após o atendimento (em segundos). |
| `disposition` | Desfecho da Chamada | `ANSWERED`, `NO ANSWER`, `BUSY`, `FAILED`. |
| `recordingfile` | Arquivo de Gravação | Nome do arquivo WAV gravado no disco (ex.: `in-s-11982076263-20260209-142435.wav` ). |
| `linkedid` | ID Unificado | Permite rastrear toda a jornada da chamada mesmo após transferências. |

---

## 3. Como Identificar Chamadas Recusadas por Atendentes

Na gestão de contact centers, alguns operadores desenvolvem comportamentos evasivos para evitar o atendimento. O CDR permite auditar esses padrões com 100% de precisão matemática:

### Padrão 1: Não Atendimento Proposital (NO ANSWER no Ramal)

- **Sintoma no CDR:** `disposition = 'NO ANSWER'` com o campo `dstchannel` preenchido com o ramal do atendente (ex.: `PJSIP/1003-xxxx` ).
- **Significado:** A chamada foi entregue com sucesso pela fila até a mesa do atendente, tocou por 15 segundos e o atendente deliberadamente não atendeu.

### Padrão 2: Desligamento Imediato / Descarte Rápido

- **Sintoma no CDR:** `disposition = 'ANSWERED'` e `billsec < 10` segundos em chamadas originadas de filas de suporte.
- **Significado:** O atendente aperta para atender e imediatamente desliga na cara do cliente para ficar livre ou constar como produtivo.

### Padrão 3: Rejeição Manual (BUSY Falso)

- **Sintoma no CDR:** `disposition = 'BUSY'` quando o atendente não estava em nenhuma outra chamada ativa.
- **Significado:** O atendente apertou o botão "Rejeitar / Ocupado" no softphone para derrubar a chamada.

---

## 4. Consultas SQL Avançadas para Auditoria (`asteriskcdrdb`)

Conecte-se ao banco de dados MySQL/MariaDB do servidor para gerar relatórios periciais instantâneos:

### Query 1: Relatório de Taxa de Recusa por Atendente

```
SELECT 
    CASE 
        WHEN dstchannel LIKE '%/1001-%' THEN '1001 - Carlos'
        WHEN dstchannel LIKE '%/1002-%' THEN '1002 - Mariana'
        WHEN dstchannel LIKE '%/1003-%' THEN '1003 - Roberto'
        ELSE 'Outros'
    END AS atendente,
    COUNT(*) AS total_chamadas_recebidas,
    SUM(CASE WHEN disposition = 'ANSWERED' THEN 1 ELSE 0 END) AS atendidas,
    SUM(CASE WHEN disposition = 'NO ANSWER' THEN 1 ELSE 0 END) AS nao_atendidas,
    SUM(CASE WHEN disposition = 'BUSY' THEN 1 ELSE 0 END) AS rejeitadas,
    ROUND((SUM(CASE WHEN disposition IN ('NO ANSWER', 'BUSY') THEN 1 ELSE 0 END) / COUNT(*)) * 100, 2) AS taxa_recusa_percent
FROM cdr
WHERE dstchannel IS NOT NULL AND dstchannel != ''
  AND calldate >= DATE_SUB(NOW(), INTERVAL 7 DAY)
GROUP BY atendente
ORDER BY taxa_recusa_percent DESC;
```

### Query 2: Localizar Chamadas Desligadas em Menos de 10 Segundos

```
SELECT calldate, src, dstchannel, billsec, recordingfile
FROM cdr
WHERE dcontext = 'ext-queues'
  AND disposition = 'ANSWERED'
  AND billsec < 10
ORDER BY calldate DESC;
```

---

## 5. Dicionário Complementar: Colunas Avançadas do CDR

Além das colunas essenciais, o arquivo exportado pelo FreePBX/Asterisk (formato padrão com 25 colunas) traz campos adicionais valiosos para auditoria, bilhetagem e rastreamento da jornada:

| Coluna | Nome Técnico | Significado |
|---|---|---|
| `lastdata` | Parâmetros da Última Aplicação | Argumentos passados para o comando registrado em `lastapp` (ex.: `"102,t,,,,,,,,"` para `Queue`; `custom/downloadMedia__1_` para `BackGround` ). |
| `amaflags` | Flags de Documentação | Valor comum `3` = DOCUMENTATION, indicando que a chamada deve ser gravada e documentada. |
| `accountcode` | Código de Conta | Campo para separação por departamento ou cliente (frequentemente vazio). |
| `uniqueid` | Identificador Único | Formato `timestamp.ID` (ex.: `1770657875.7080` ). É a chave primária para relacionar os registros de uma mesma chamada. |
| `userfield` | Campo do Usuário | Campo personalizável — pode armazenar ID do cliente, código de campanha ou etiqueta de negócio. |
| `did` | Direct Inward Dialing | Número discado pelo cliente externo que chegou ao PABX (ex.: `551130902755` ). |
| `cnum` | Caller Number | Número do chamador (equivalente ao `src` ). |
| `cnam` | Caller Name | Nome do chamador quando disponível; sem nome, repete o número. |
| `outbound_cnum` | Número de Saída | Número apresentado em chamadas externas originadas (geralmente vazio). |
| `outbound_cnam` | Nome de Saída | Nome apresentado em chamadas externas originadas. |
| `dst_cnam` | Nome do Destino | Nome do destino/ponta atendida, quando o sistema o conhece. |
| `peeraccount` | Conta do Par | Conta da outra ponta da chamada, usada para bilhetagem cruzada. |
| `sequence` | Sequência | Número sequencial do registro no sistema (ex.: `7554` ), útil para ordenação e identificação. |

> **Valor adicional de `disposition`:** além de `ANSWERED`, `NO ANSWER`, `BUSY` e `FAILED`, o Asterisk pode registrar `CONGESTION` — congestionamento na operadora, ou seja, sem rotas/canais disponíveis no momento. Trata-se de um problema de infraestrutura/tronco, não de comportamento do atendente.

---

## 6. Padrão de Nomes do Arquivo de Gravação (`recordingfile`)

O próprio nome do arquivo WAV revela a direção da chamada, o número envolvido, o ramal e o instante exato da gravação:

| Direção | Formato do Nome |
|---|---|
| Chamada recebida | `in-s-NUMERO-YYYYMMDD-HHMMSS-UNIQUEID.wav` / Exemplo real: `in-s-11982076263-20260209-142435-1770657875.7080.wav` |
| Chamada originada | `out-NUMERO-RAMAL-YYYYMMDD-HHMMSS-UNIQUEID.wav` |

> **Dica de auditoria:** use `recordingfile` para validar os casos suspeitos apontados pelo relatório (recusas, desligamentos em poucos segundos e transferências). A gravação é a evidência final antes de levar o caso ao parceiro.

---

## 7. Interpretação de Cenários Comuns

### Cenário 1: Chamada recebida em URA (menu interativo)

- **Como aparece:** `dst = 's'`, `dcontext = 'ivr-9'` e `lastapp = 'BackGround'` com `lastdata = 'custom/downloadMedia__1_'`.
- **Leitura:** a chamada entrou no menu de voz, tocou o áudio configurado e aguardou a digitação do cliente. `duration` reflete o tempo total ouvindo o menu; `disposition = 'ANSWERED'` indica que a URA atendeu automaticamente.

### Cenário 2: Chamada recebida em Fila e atendida com sucesso

- **Como aparece:** `dst` = número da fila (ex.: `102` ), `dcontext = 'ext-queues'`, `dstchannel` preenchido com o ramal (ex.: `PJSIP/1003-00001ba7` ) e `disposition = 'ANSWERED'`.
- **Leitura:** a chamada ficou 42 segundos na fila e foi entregue ao ramal 1003, que a atendeu. `dstchannel` preenchido é a prova de que a chamada tocou em um dispositivo final.

### Cenário 3: Chamada abandonada na fila

- **Como aparece:** `dst = '102'` (número da fila), `dcontext = 'ext-queues'`, `dstchannel` **vazio** e `disposition = 'ANSWERED'`.
- **Leitura:** a fila “atende” a chamada para tocar a música de espera, então o registro aparece como `ANSWERED`; porém, como o `dstchannel` está vazio, nenhum atendente foi conectado. Olhe o `billsec`: se for baixo (ex.: 15s) e o `dstchannel` estiver vazio, o cliente desistiu enquanto ouvia a música.

### Cenário 4: Chamada externa originada e não atendida

- **Como aparece:** `dcontext = 'from-internal'`, `lastapp = 'Dial'`, `dst` = número externo discado, `disposition = 'NO ANSWER'` e gravação salva como arquivo `out-...`.
- **Leitura:** o ramal discou para um destino externo, ouviu até o tempo limite e o outro lado não atendeu (ex.: 7 segundos de espera).

### Cenário 5: Reprodução de gravação do sistema

- **Como aparece:** `dcontext = 'play-system-recording'` e `lastapp = 'Playback'`.
- **Leitura:** a chamada reproduziu um áudio do sistema (ex.: `custom/downloadMedia__2_` ) por 21 segundos, sendo atendida automaticamente pelo próprio sistema.

### Cenário 6: Transferência entre atendentes

- **Como aparece:** `dcontext = 'from-internal-xfer'`, `lastapp = 'Queue'`, com o mesmo `linkedid` em mais de uma linha do relatório.
- **Leitura:** o `linkedid` compartilhado permite rastrear a chamada original através da transferência. Transferências legítimas para o setor correto também aparecem assim — avalie o contexto antes de classificar como recusa.

---

## 8. Análise pela Interface Web do FreePBX (Reports › CDR Report)

Você não precisa de SQL para as auditorias do dia a dia. A tela nativa de relatórios do FreePBX resolve a maioria dos casos:

1. Acesse `Reports › CDR Report` no menu do PABX.
2. Clique em **Pesquisar / Search** para abrir os filtros.
3. Para encontrar **chamadas recusadas** de um atendente: no campo **Destination** digite o número do ramal (ex.: `1003` ) e no campo **Disposition** selecione `BUSY` ou `NO ANSWER`. Clique em Pesquisar.
4. Para encontrar chamadas **desligadas após o atendimento**: no campo **Destination** informe o ramal, em **Disposition** selecione `ANSWERED` e, no campo **Duration**, filtre por chamadas muito curtas (ex.: menores que 5 segundos).
5. Como filtro avançado, use **Destination Channel** contendo o número do ramal — assim você isola todas as chamadas em que aquele ramal foi a ponta final.
6. Exporte o resultado com o botão **CSV** ao final da página para análises mais profundas em Excel, Google Sheets ou LibreOffice Calc (médias por ramal, taxas de recusa, tempos de espera).

> **Atalho em planilhas:** após exportar o CSV, use a busca (Ctrl+F) por `/1003-`, `/1004-` etc. para localizar rapidamente todas as ocorrências de cada atendente na coluna `dstchannel`.

---

## 9. Consultas SQL Complementares

### Query 3: Volume de Chamadas por Hora

```
SELECT HOUR(calldate) AS hora, COUNT(*) AS total
FROM cdr
GROUP BY HOUR(calldate)
ORDER BY hora;
```

### Query 4: Top 10 Números que Mais Ligam

```
SELECT src, COUNT(*) AS total
FROM cdr
GROUP BY src
ORDER BY total DESC
LIMIT 10;
```

### Query 5: Eficiência e Tempo Médio por Fila

```
SELECT dst AS fila,
       COUNT(*) AS total,
       SUM(CASE WHEN disposition = 'ANSWERED' THEN 1 ELSE 0 END) AS atendidas,
       ROUND(AVG(duration), 1) AS tempo_medio
FROM cdr
WHERE dcontext = 'ext-queues'
GROUP BY dst
ORDER BY total DESC;
```

### Query 6: Chamadas com Espera Excessiva na Fila (acima de 300s)

```
SELECT calldate, src, dst, duration, dstchannel
FROM cdr
WHERE lastapp = 'Queue'
  AND duration > 300
ORDER BY duration DESC;
```

### Query 7: Chamadas Perdidas (Não Atendidas ou Ocupadas)

```
SELECT calldate, src, dst, disposition
FROM cdr
WHERE disposition IN ('NO ANSWER', 'BUSY')
ORDER BY calldate DESC;
```

### Filtros SQL Mais Usados

| Objetivo | Filtro |
|---|---|
| Chamadas perdidas | `disposition IN ('NO ANSWER', 'BUSY')` |
| Tempos longos de espera | `lastapp = 'Queue' AND duration > 300` |
| Chamadas externas originadas | `dcontext = 'from-internal'` |
| Reproduções de gravação do sistema | `dcontext = 'play-system-recording'` |

---

## 10. Métricas de Gestão do Call Center

Traduza o CDR em indicadores de gestão para acompanhar a operação e embasar decisões:

| Métrica | Como Calcular | Fórmula |
|---|---|---|
| TASA (Taxa de Abandono) | Percentual de chamadas não completadas | `(NO ANSWER + BUSY) / TOTAL` |
| TMA (Tempo Médio de Atendimento) | Média do tempo efetivo de conversa | Média de `billsec` para `disposition = 'ANSWERED'` |
| Volume por Hora | Contagem de chamadas agrupada por faixa horária | `COUNT(*) GROUP BY HOUR(calldate)` |
| Eficiência por Ramal | Proporção de chamadas atendidas por atendente | `ANSWERED / TOTAL` agrupado por `dstchannel` |

---

## 11. Cuidados na Análise: Falsos Positivos x Indicadores Reais

Uma taxa de recusa alta só tem valor probatório quando interpretada com contexto. Separe o que pode ser comportamento evasivo do que é apenas operação normal:

### Falsos Positivos (não caracterizam recusa)

- Atendente realmente ocupado com outra chamada ativa no momento.
- Problemas técnicos: fone desconectado, queda de internet ou instabilidade do ramal.
- Chamada recebida fora do horário de trabalho do atendente.
- Chamadas de teste ou engano (número errado).
- Transferências legítimas para o setor correto.

### Indicadores Reais de Recusa

- Padrão **repetitivo** do mesmo atendente ao longo do período.
- Chamadas de clientes conhecidos não atendidas de forma recorrente.
- Tempos de conversa consistentemente curtos (ex.: `billsec < 10` segundos).
- Muitas transferências para a mesma fila/ramal, sugerindo repasse sistemático.

### Sinais de Problema no Arquivo

| Sinal no CDR | Possível Causa |
|---|---|
| Muitos registros `NO ANSWER` | Problemas no tronco de entrada ou nos ramais. |
| `duration` diferente de `billsec` | Problemas na cobrança/bilhetagem. |
| `linkedid` sem correspondência | Falhas no rastreamento de chamadas transferidas. |
| `recordingfile` vazio | Problemas na gravação das chamadas. |

---

## 12. Modelo de Relatório de Recusas/Desligues por Atendente

Consolide as queries em um relatório pronto para entregar ao parceiro. Exemplo de saída do período de um dia de operação:

| Atendente | Total | Não Atendeu ( `NO ANSWER` ) | Ocupado ( `BUSY` ) | < 15s | Taxa de Recusa |
|---|---|---|---|---|---|
| `1003` | 8 | 2 | 1 | 0 | 37,5% |
| `1004` | 5 | 1 | 0 | 1 | 20,0% |
| `1005` | 6 | 0 | 0 | 0 | 0,0% |
| `1007` | 10 | 3 | 2 | 2 | 50,0% |
| `1009` | 7 | 1 | 1 | 0 | 28,6% |
| `1013` | 12 | 0 | 0 | 0 | 0,0% |

**Legenda:** *Não Atendeu* = disposition `NO ANSWER`; *Ocupado* = disposition `BUSY`; *< 15s* = atendeu e desligou em menos de 15 segundos; *Taxa de Recusa* = (Não Atendeu + Ocupado + <15s) / Total.

> **Recomendações ao parceiro:** (1) defina critérios claros do que é considerado "recusa" (apenas `NO ANSWER`? `BUSY` conta? qual tempo mínimo de conversa?); (2) analise o contexto (horário, tipo de cliente, carga de trabalho); (3) implemente treinamento sobre como lidar com chamadas difíceis e quando é aceitável transferir; (4) ajuste o sistema (tempo máximo de ring antes do voicemail, regras de roteamento e alertas em tempo real).

> **Monitoramento em tempo real (opcional):** com o módulo *Call Center Reports* instalado, é possível configurar limites por atendente (máximo de `NO ANSWER` por hora, tempo mínimo de conversa) e disparar notificações por e-mail quando os limites forem atingidos.

---

# Comandos CLI do Asterisk e Resolução de Problemas

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/pabx-cli-troubleshooting.html*

**Resumo.** Guia completo de comandos de console traduzidos para diagnóstico avançado e resolução definitiva dos 5 problemas mais comuns em telefonia VoIP.

## 1. Como Acessar a Linha de Comando (CLI)

Você pode executar comandos do Asterisk de duas formas:

- **Via Painel Web do FreePBX:** Acesse o menu `Admin › Asterisk CLI`, digite o comando no campo e clique em *Send Command*.
- **Via Terminal SSH no Servidor:** Execute `asterisk -rx "SEU_COMANDO_AQUI"` para uma execução rápida e segura sem travar a sessão.

---

## 2. Tabela de Comandos CLI Traduzidos e Comentados

### A. Comandos Gerais e de Status do Sistema

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `core show version` | Mostra a versão instalada do Asterisk. | `asterisk -rx "core show version"` |
| `core show uptime` | Exibe o tempo que o servidor está rodando sem quedas. | Identificar se houve reinício inesperado. |
| `core reload` | Recarrega todas as configurações sem derrubar ligações. | Aplicar alterações com segurança. |
| `core restart gracefully` | Reinicia o Asterisk apenas quando a última ligação for finalizada. | Manutenção segura durante o expediente. |

### B. Comandos de Canais e Chamadas Ativas

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `core show channels` | Lista todas as chamadas em andamento no momento. | Ver quais clientes e ramais estão conversando. |
| `core show channel PJSIP/1001-xxxx` | Mostra detalhes técnicos de uma chamada específica. | Verificar codec, jitter e tempo de conexão. |
| `channel request hangup PJSIP/1001-xxxx` | Derruba imediatamente uma chamada travada. | Liberar um ramal que ficou preso. |

### C. Comandos PJSIP (Ramais e Troncos)

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `pjsip show endpoints` | Lista todos os ramais e troncos com estado de registro. | Ver quem está Online / Offline. |
| `pjsip show registrations` | Mostra status dos troncos conectados a operadoras. | Testar se a linha telefônica externa está funcionando. |
| `pjsip set logger on` | Ativa a exibição de pacotes SIP brutos no console. | Diagnosticar falhas de autenticação e mensagens SIP (401, 404, 486). |
| `pjsip set logger off` | Desativa o log de pacotes SIP. | Evitar sobrecarga de logs no terminal. |

### D. Comandos de Debug e Log

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `core set debug 5` | Define o nível de debug (0 a 10). | Ativa debug nível 5 para ver mais detalhes. |
| `core set verbose 5` | Define o nível de verbose (0 a 10). | Mostra mais informações no console. |
| `core set debug channel PJSIP/2000` | Ativa o debug em um canal específico. | Debug apenas do ramal 2000. |
| `no debug channel PJSIP/2000` | Desativa o debug de um canal. | Para de mostrar o debug do ramal 2000. |
| `logger show channels` | Lista os canais de log configurados. | Mostra `/var/log/asterisk/full`, `security` etc. |
| `logger mute` | Liga/desliga a saída de log no console. | Silencia os logs no terminal. |
| `logger set level DEBUG on` | Ativa logs de DEBUG no console. | Passa a mostrar somente mensagens de DEBUG. |

### E. Comandos de Filas (Queues)

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `queue show 100` | Mostra o status de uma fila específica. | Exibe membros, chamadas na fila e estratégia. |
| `queue show` | Lista todas as filas configuradas. | Visão geral de todas as filas do PABX. |
| `queue add member PJSIP/2000 to 100` | Adiciona um membro à fila. | Coloca o ramal 2000 na fila 100. |
| `queue add member Local/7078@from-queue/n to 200` | Adiciona um membro com interface Local. | Adiciona agente estático à fila 200. |
| `queue remove member PJSIP/2000 from 100` | Remove um membro da fila. | Tira o ramal 2000 da fila 100. |
| `queue remove member Local/7078@from-queue/n from 200` | Remove um membro com interface Local. | Remove agente estático da fila 200. |
| `queue pause member PJSIP/2000 from 100` | Pausa um membro da fila. | O membro 2000 deixa de receber chamadas. |
| `queue unpause member PJSIP/2000 from 100` | Despausa um membro da fila. | O membro 2000 volta a receber chamadas. |
| `queue set penalty PJSIP/2000 5 from 100` | Define a penalidade de um membro. | Penalidade maior = prioridade menor na distribuição. |
| `queue reset stats 100` | Reseta as estatísticas da fila. | Zera os contadores de chamadas da fila 100. |
| `queue reload all` | Recarrega todas as filas. | Aplica mudanças sem reiniciar o Asterisk. |
| `queue show rules` | Mostra as regras do `queuerules.conf`. | Exibe regras de horário/penalidade das filas. |

### F. Comandos de Dialplan

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `dialplan show` | Mostra todo o dialplan. | Lista todos os contextos e extensões. |
| `dialplan show 100` | Mostra os detalhes de uma extensão. | Ver como a extensão 100 está configurada. |
| `dialplan show globals` | Mostra as variáveis globais. | Exibe todas as variáveis globais do dialplan. |
| `dialplan reload` | Recarrega apenas o dialplan. | Aplica mudanças no `extensions.conf`. |
| `dialplan set global CALLERID=1000` | Define uma variável global. | Define a variável global CALLERID como 1000. |
| `dialplan show hints` | Mostra os hints (presença) do dialplan. | Exibe devices e estados de presença. |
| `core show applications` | Lista todas as aplicações do dialplan. | Lista apps como Playback, Dial e Queue. |
| `core show application Playback` | Mostra os detalhes de uma aplicação. | Exibe a sintaxe do comando Playback. |

### G. Comandos de Banco de Dados (ASTDB)

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `database show` | Mostra todo o conteúdo do banco. | Exibe toda a base de dados do Asterisk. |
| `database showkey queue/100` | Mostra uma chave específica. | Ver os dados da fila 100. |
| `database get queue/100/calls` | Obtém o valor de uma chave. | Ver o número de chamadas atendidas. |
| `database put queue/100/status active` | Insere/atualiza um valor. | Define o status da fila como ativo. |
| `database del queue/100/status` | Remove uma chave. | Remove a chave `status`. |
| `database deltree queue` | Remove toda uma família de chaves. | Remove todos os dados de filas. |

### H. Comandos de Módulos

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `module show` | Lista todos os módulos carregados. | Exibe todos os módulos em execução. |
| `module show like app_` | Lista módulos que começam com `app_`. | Mostra `app_queue`, `app_dial` etc. |
| `module load app_queue.so` | Carrega um módulo. | Carrega o módulo de filas. |
| `module unload app_queue.so` | Descarrega um módulo. | Descarrega o módulo de filas. |
| `module reload app_queue.so` | Recarrega um módulo. | Recarrega a configuração das filas. |

### I. Comandos de Agentes e de Presença (Device State)

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `agent show all` | Mostra todos os agentes cadastrados. | Lista todos os agentes do sistema. |
| `agent show online` | Mostra os agentes online. | Exibe apenas os agentes disponíveis. |
| `agent show 2000` | Mostra os detalhes de um agente. | Ver o status do agente 2000. |
| `agent logoff 2000` | Coloca um agente offline. | Desloga o agente 2000 da fila. |
| `devstate list` | Lista estados de dispositivos customizados. | Lista todos os estados customizados. |
| `devstate change 2000 NOT_INUSE` | Altera o estado de um dispositivo. | Define o ramal 2000 como disponível. |
| `core show hints` | Mostra os hints de presença. | Exibe o estado de todos os ramais. |

### J. Comandos de Música em Espera (MOH) e Voicemail

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `moh show classes` | Lista as classes de música em espera. | Mostra `default`, `jazz`, `classical` etc. |
| `moh show files` | Lista os arquivos de música em espera. | Exibe os arquivos de áudio disponíveis. |
| `moh reload` | Recarrega as configurações de MOH. | Aplica mudanças no `musiconhold.conf`. |
| `voicemail show users` | Lista as caixas de correio configuradas. | Lista todos os usuários com voicemail. |
| `voicemail show mailbox 1000` | Mostra os detalhes de uma caixa postal. | Ver as mensagens da caixa 1000. |
| `voicemail reload` | Recarrega as configurações de voicemail. | Aplica mudanças no `voicemail.conf`. |
| `voicemail remove 1000 1` | Remove a mensagem 1 da caixa 1000. | Apaga uma mensagem específica. |
| `voicemail forward 1000 1 2000` | Encaminha uma mensagem para outra caixa. | Encaminha a mensagem para o ramal 2000. |

### K. Comandos de CDR (Registro de Chamadas) via CLI

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `cdr show active` | Mostra os CDRs ativos. | Exibe as chamadas em andamento. |
| `cdr show status` | Mostra o status do CDR. | Verificar se o CDR está funcionando. |
| `cdr submit` | Envia os CDRs pendentes para o banco. | Força o envio dos registros pendentes. |
| `cdr set debug on` | Ativa o debug de CDR. | Ver detalhes do registro de chamadas. |

### L. Comandos de RTP e RTCP

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `rtp set debug on` | Ativa o debug de RTP. | Mostra os pacotes de áudio no console. |
| `rtp set debug off` | Desativa o debug de RTP. | Para de mostrar os pacotes RTP. |
| `rtp set debug ip 192.168.1.100` | Faz debug de RTP para um IP específico. | Debug apenas de um IP. |
| `rtcp set debug on` | Ativa o debug de RTCP. | Mostra estatísticas de qualidade. |
| `rtp show settings` | Mostra as configurações de RTP. | Exibe as portas e codecs configurados. |

### M. Comandos de Gerenciamento (Manager/AMI)

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `manager show users` | Lista os usuários do manager. | Mostra os usuários AMI configurados. |
| `manager show connected` | Mostra as conexões ativas do manager. | Exibe as sessões AMI ativas. |
| `manager kick session abc123` | Desconecta uma sessão do manager. | Força o logout de uma sessão. |
| `manager reload` | Recarrega as configurações do manager. | Aplica mudanças no `manager.conf`. |
| `manager show commands` | Lista os comandos disponíveis no manager. | Mostra todos os comandos AMI. |

### N. Comandos Úteis para Administração

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `!` | Executa um comando do shell. | `!ls -la` lista os arquivos do diretório. |
| `ulimit -n` | Mostra o limite de arquivos abertos. | Exibe, por exemplo, `1024`. |
| `ulimit -n 4096` | Altera o limite de arquivos abertos. | Aumenta o limite para 4096. |
| `realtime load` | Exibe as variáveis do RealTime. | Mostra as configurações de banco de dados. |
| `config list` | Lista os arquivos de configuração carregados. | Exibe todos os `.conf` carregados. |
| `config reload extensions.conf` | Recarrega um arquivo de configuração. | Recarrega apenas o dialplan. |

### O. Comandos PJSIP Complementares

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `pjsip show endpoint 2000` | Mostra os detalhes de um endpoint. | Ver a configuração do ramal 2000. |
| `pjsip show contacts` | Lista os contatos registrados. | Mostra os ramais registrados no momento. |
| `pjsip show transports` | Lista os transportes configurados. | Mostra UDP/TCP/TLS configurados. |
| `pjsip qualify endpoint 2000` | Envia OPTIONS para verificar se está online. | Testa se o ramal 2000 está acessível. |
| `pjsip send notify 2000` | Envia uma notificação SIP para um endpoint. | Atualiza a presença do ramal. |
| `pjsip show channelstats` | Mostra estatísticas de canais PJSIP. | Exibe MOS, jitter e perda de pacotes. |

### P. Canais, Pontes e Originação

| Comando | O que faz | Exemplo Prático |
|---|---|---|
| `core show channels concise` | Lista os canais em formato compacto. | Formato mais limpo, ideal para scripts. |
| `core show calls` | Mostra informações sobre as chamadas. | Exibe, por exemplo, `2 active calls`. |
| `channel originate PJSIP/2000 application Playback hello-world` | Origina uma chamada para um ramal. | Liga para o 2000 e toca a saudação. |
| `channel redirect PJSIP/2000 to 100` | Redireciona uma chamada para outro destino. | Transfere a chamada para a fila 100. |
| `bridge show all` | Lista todas as pontes (bridges) ativas. | Mostra conferências e bridges em andamento. |
| `bridge kick PJSIP/2000` | Remove um canal de uma ponte. | Remove o ramal de uma conferência. |

---

## 3. Guia de Resolução dos 5 Maiores Problemas (Troubleshooting)

### Problema 1: Áudio Mudo ou de Uma Via Só (One-Way Audio)

- **Causa Raiz:** O PABX está atrás de um roteador/NAT e não está enviando seu IP público correto no cabeçalho SDP dos pacotes de voz (RTP).
- **Solução:** Acesse `Settings › Asterisk SIP Settings › General SIP Settings`, clique em **Detect Network Settings** para preencher o *External Address* e confirme se as portas UDP **10000 a 20000** estão liberadas no firewall.

### Problema 2: Tronco WhatsApp Meta Offline (Canal Não Sobe)

- **Causa Raiz:** Falha de handshake TLSv1.2 ou certificado Let's Encrypt gerado com hostname incorreto.
- **Solução:** Certifique-se de que o certificado em `Admin › Certificate Management` tem o mesmo hostname com sufixo `-direct` fornecido pelo AtenderBem e que o transporte está como `0.0.0.0-tls` com codec `opus` habilitado.

### Problema 3: Ramal do Webphone no AtenderBem Não Conecta

- **Causa Raiz:** Senha ( `secret` ) digitada incorretamente no cadastro do usuário ou bloqueio de porta WebSocket.
- **Solução:** Copie novamente a senha do ramal em `Applications › Extensions` no PABX e cole em `Configurações › Usuários › Habilitar Softphone` no AtenderBem.

### Problema 4: O Cliente Digita os Números na URA e o PABX Não Reconhece

- **Causa Raiz:** Incompatibilidade no envio de tons DTMF entre a operadora e o Asterisk.
- **Solução:** No tronco SIP da operadora, ajuste o parâmetro **DTMF Mode** para `rfc4733` ou `rfc2833`.

### Problema 5: Chamada Cai Imediatamente Após Atender

- **Causa Raiz:** Incompatibilidade de codecs de áudio entre as duas pontas.
- **Solução:** No FreePBX, em `Settings › Asterisk SIP Settings`, ative os codecs `ulaw`, `alaw`, `g729` e `opus` para garantir compatibilidade universal.

---

## 4. Fluxo de Diagnóstico de uma Chamada em Tempo Real

Quando o parceiro relata uma falha genérica (“não completa”, “sem áudio”, “cai sozinho”), siga esta sequência para isolar a causa antes de alterar qualquer configuração:

1. Confirme o estado geral do servidor: versão, tempo de atividade e recursos.
2. Suba temporariamente o nível de detalhe do console para enxergar o que o Asterisk está fazendo.
3. Ative o log específico do sintoma: pacotes SIP para falhas de registro/autenticação, pacotes RTP para problemas de áudio.
4. Peça ao parceiro para reproduzir a chamada e observe a saída no console/SSH em tempo real.
5. Isole a ponta com falha: verifique se o ramal/tronco está registrado, se o canal subiu e como está a fila.
6. Encerre o diagnóstico desativando os logs para não sobrecarregar o servidor e os arquivos de log.

```
# 1. Estado geral
asterisk -rx "core show version"
asterisk -rx "core show uptime"
asterisk -rx "core show sysinfo"

# 2. Nível de detalhe
asterisk -rx "core set verbose 5"
asterisk -rx "core set debug 5"

# 3. Logs específicos
asterisk -rx "pjsip set logger on"     (falhas de SIP: 401, 404, 486)
asterisk -rx "rtp set debug on"        (problemas de áudio)

# 5. Isolamento da ponta
asterisk -rx "pjsip show endpoints"
asterisk -rx "pjsip show registrations"
asterisk -rx "core show channels"
asterisk -rx "queue show 100"

# 6. Encerramento
asterisk -rx "pjsip set logger off"
asterisk -rx "rtp set debug off"
asterisk -rx "core set verbose 0"
asterisk -rx "core set debug 0"
```

> **Exemplo de retorno de status:** `core show version` retorna algo como `Asterisk 18.12.0`; `core show uptime` retorna algo como `System uptime: 5 days, 3 hours`; e `core show calls` retorna, por exemplo, `2 active calls`. Um uptime menor do que o esperado indica reinício inesperado do Asterisk.

> **Atenção com os logs:** `pjsip set logger on` e `rtp set debug on` geram muita saída. Mantenha-os ativos apenas durante a reprodução do problema e desative-os em seguida. Os logs também ficam gravados em `/var/log/asterisk/full` (verificável com `logger show channels`).

### Derrubar uma Chamada Travada

Se um canal ficar preso (ramal ocupado mesmo sem ligação ativa), identifique o canal exato e solicite o desligamento:

```
asterisk -rx "core show channels"
asterisk -rx "channel request hangup PJSIP/1001-00000042"
```

---

## 5. Referência Rápida: Comandos Essenciais para Filas

| O que você quer fazer | Comando prático |
|---|---|
| Ver o status de uma fila | `queue show 100` |
| Ver todas as filas | `queue show` |
| Adicionar ramal à fila | `queue add member PJSIP/2000 to 100` |
| Remover ramal da fila | `queue remove member PJSIP/2000 from 100` |
| Remover ramal Local da fila | `queue remove member Local/7078@from-queue/n from 200` |
| Pausar ramal na fila | `queue pause member PJSIP/2000 from 100` |
| Despausar ramal | `queue unpause member PJSIP/2000 from 100` |
| Resetar estatísticas | `queue reset stats 100` |
| Recarregar filas | `queue reload all` |

> **Dica de uso combinado:** comandos `set` (logger, debug, verbose) alteram o comportamento *da sessão atual* do console. Prefira sempre a forma `asterisk -rx "COMANDO"` via SSH para execuções pontuais, pois ela não trava a sessão e devolve apenas o resultado do comando.

---
