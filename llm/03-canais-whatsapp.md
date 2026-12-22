# Manual Omnichannel — Canais & WhatsApp

> Tema 3 de 9 do Manual Omnichannel (AtenderBem / Habilis). Texto extraído das páginas publicadas em https://ivannhabilis.github.io/manual_atenderbem/ (o HTML equivalente traz as capturas de tela; este arquivo traz o conteúdo escrito).
> Capítulos neste arquivo: 4. Cada capítulo é uma página do site com o mesmo nome.

## Capítulos

- Canais WhatsApp e Meta — https://ivannhabilis.github.io/manual_atenderbem/canais-whatsapp-meta.html
- Uso e Custos da Conta WhatsApp (Meta) — https://ivannhabilis.github.io/manual_atenderbem/canais-whatsapp-uso-custos.html
- Campanhas de Disparo Ativo (WhatsApp Cloud API) — https://ivannhabilis.github.io/manual_atenderbem/campanhas.html
- WebChat V2: identidade do visitante — https://ivannhabilis.github.io/manual_atenderbem/webchat-identidade.html

---

# Canais WhatsApp e Meta

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/canais-whatsapp-meta.html*

**Resumo.** Escolha a modalidade correta, prepare o portfólio empresarial, conecte a Cloud API e diagnostique templates, Flows, grupos e pendências da Meta sem expor credenciais.

> **Contexto de atualização:** este capítulo prioriza o *Guia Demandas Meta — Cloud API e Business Manager, Guia do parceiro 2026* e as orientações da versão 9.2 sobre Tech Provider. Telas, preços, limites, elegibilidade e políticas são controlados pela Meta e podem mudar. Confirme sempre a regra vigente na documentação oficial antes de prometer prazo, custo ou disponibilidade.

## 1. Como o WhatsApp entra na plataforma

Cada número ou integração de WhatsApp é cadastrado como uma **fila de atendimento**. Depois da conexão, a fila recebe as mensagens e as distribui aos agentes autorizados. A escolha da modalidade determina como o número é autenticado, quais recursos ficam disponíveis e quem administra os ativos no ecossistema Meta.

| Modalidade documentada | Natureza | Quando considerar | Pontos de atenção |
|---|---|---|---|
| WA Cloud API | Oficial, via Habilis como Tech Provider | Implantação oficial com cadastro integrado e menor esforço de configuração. | Exige conta Meta com acesso administrativo, portfólio consistente e meio de pagamento válido. É a única modalidade documentada que permite Coexistence. |
| WA Cloud API (Dev App) | Oficial, com aplicativo criado para o cliente | Quando o parceiro decide administrar seu próprio app, webhooks, usuário do sistema e permissões. | A Meta pode exigir verificação da empresa, análise do app, vídeos e documentação. O parceiro assume esse processo. |
| Cloud API com Coexistence | Oficial + app WhatsApp Business no celular | Quando é indispensável manter o mesmo número no aplicativo e na API. | Tem limitações adicionais de compatibilidade e sincronização; não equivale à Cloud API convencional. |
| WAMD2 / WAMD3 | Não oficial, baseada em bibliotecas comunitárias | Somente quando a operação ainda não puder migrar para a API oficial e aceitar risco operacional. | Sem garantia de estabilidade; mudanças do WhatsApp podem interromper a conexão. WAMD original está documentada como sem manutenção. |
| Gupshup | Integração histórica por provedor externo | Apenas para ambientes legados já contratados e validados. | Depende de app, credencial, webhook e saldo no provedor. Não usar como padrão de nova implantação sem confirmação atual. |

> **Diretriz:** para novas operações, prefira a Cloud API oficial. Use a modalidade convencional quando máxima compatibilidade for prioritária; avalie Coexistence somente quando manter o aplicativo no celular for requisito real.

## 2. Pré-onboarding: Business Manager e portfólio empresarial

A maioria das desativações descritas no acervo está associada à dificuldade da Meta em confirmar a existência ou a atividade da empresa, e não a uma falha da fila. Faça a preparação antes de iniciar o cadastro integrado ou criar o app.

1. **Valide a empresa:** obtenha o comprovante oficial de registro e confira razão social, endereço, telefone e atividade.
2. **Revise o site institucional:** mantenha-o disponível, explique claramente a atividade e apresente dados empresariais consistentes com o portfólio Meta.
3. **Disponibilize política de privacidade:** publique-a em nome da empresa e em domínio coerente com o negócio.
4. **Revise o portfólio empresarial:** use dados reais, e-mail comercial válido e pessoas administradoras legítimas; habilite autenticação de dois fatores quando exigida.
5. **Cheque o setor:** confronte produtos, serviços, categoria e conteúdo do site com a Política de Negócios e de Mensagens do WhatsApp, especialmente em setores regulados.
6. **Solicite a verificação:** conclua a verificação empresarial antes da ativação sempre que disponível.
7. **Cadastre a cobrança:** adicione um meio de pagamento válido diretamente na conta do cliente; o cadastro integrado não elimina esse requisito da Meta.
8. **Defina o responsável:** registre quem administrará o Business Manager, o WhatsApp Manager, as revisões e a cobrança.

> **Setores regulados:** não reutilize listas históricas de segmentos “permitidos” ou “proibidos” como regra definitiva. As políticas mudam. Consulte a [Política de Negócios do WhatsApp](https://business.whatsapp.com/policy?lang=pt_BR), documente a análise e alinhe limitações antes do onboarding.

### Business Manager, WABA e número: não confunda

| Componente | Função no diagnóstico |
|---|---|
| Portfólio empresarial / Business Manager | Reúne empresa, pessoas, permissões, ativos, cobrança e verificação. |
| WABA | Conta do WhatsApp Business que agrupa números e configurações do canal. |
| Número comercial | Ativo que envia e recebe mensagens; pode ter qualidade, status e restrições próprios. |
| App Meta | Necessário na modalidade Dev App para permissões, token e webhook. |
| Fila na plataforma | Configuração operacional que vincula o canal aos agentes, automações e recursos internos. |

## 3. Onboarding pela fila WA Cloud API (Tech Provider)

Na documentação da versão 9.2, **WA Cloud API** identifica a modalidade Tech Provider. Ela substitui a criação manual do app por um fluxo de cadastro integrado da Meta.

1. Acesse **Configurações › Filas** e selecione **+ Adicionar**.
2. Informe um nome operacional e escolha o tipo **WA Cloud API**.
3. Salve, expanda a fila e, na aba **Conexão**, clique em **Entrar com o Facebook**.
4. Mantenha abertas as duas janelas: a janela de acompanhamento da plataforma e o cadastro integrado da Meta. Se apenas uma abrir, libere pop-ups para o domínio e reinicie o fluxo.
5. Na Meta, autentique uma pessoa com acesso administrativo, selecione ou crie o portfólio e a WABA e escolha o número correto.
6. Escolha entre número exclusivo na Cloud API ou, quando elegível e necessário, **Conectar uma conta WhatsApp Business existente** para Coexistence.
7. Se usar Coexistence, leia o QR Code pelo botão recebido na conversa do Facebook Business dentro do aplicativo. Não use **Aparelhos conectados**.
8. Clique em **Concluir** na Meta, aguarde o fechamento automático dessa janela e não feche a janela da plataforma.
9. Finalize somente quando a plataforma indicar sucesso e o estado da fila mudar para **Autenticado**.
10. No painel Meta do cliente, confirme cobrança, número, nome de exibição, qualidade e ausência de pendências.

> **Não interrompa o cadastro:** fechar uma das janelas antes do estado “Autenticado” pode deixar o fluxo incompleto. Não compartilhe no chamado capturas contendo token, códigos de verificação, telefones completos ou dados pessoais desnecessários.

### Coexistence: decisão e limitações

| Escolha | Vantagem | Limitação documentada |
|---|---|---|
| Cloud API convencional | Maior compatibilidade e operação sem depender do uso do celular. | O número deixa de operar diretamente no app WhatsApp Business. |
| Coexistence | Mantém API oficial e aplicativo WhatsApp Business no mesmo número. | Mensagens de versões antigas, Windows ou Wear OS podem não sincronizar; edição, visualização única, temporárias e outros tipos podem não chegar à plataforma. |

- Grupos e listas de transmissão do aplicativo não devem ser tratados como recursos sincronizados da API.
- Não conecte simultaneamente o mesmo número em Coexistence e em uma fila não oficial.
- A importação de histórico é descrita como beta no acervo: deve ser selecionada e autorizada durante a conexão e pode ser incompleta.
- Elegibilidade de país, versão do aplicativo, tipos de mensagem e periodicidade de abertura do celular mudam; valide na [documentação atual de Coexistence](https://developers.facebook.com/docs/whatsapp/embedded-signup/custom-flows/onboarding-business-app-users/).

## 4. WA Cloud API (Dev App)

A fila **WA Cloud API (Dev App)** preserva a modalidade em que o aplicativo é criado e administrado em nome do cliente. O acervo confirma equivalência de capacidades técnicas com a conexão convencional via Tech Provider, exceto que **Coexistence não está disponível pelo app próprio**.

### Componentes que precisam estar concluídos

- App empresarial criado em `developers.facebook.com` e associado ao portfólio correto.
- Produto WhatsApp configurado, WABA e número verificado.
- Meio de pagamento cadastrado no ativo correto.
- Usuário do sistema com permissões de gerenciamento e mensageria do WhatsApp e ativos atribuídos.
- Token de acesso tratado como segredo, armazenado apenas no campo apropriado da fila.
- URL de retorno e token de verificação do webhook obtidos na própria fila; assinatura do evento de mensagens ativada no app.

```
Checklist técnico — nunca cole valores reais na documentação
[ ] Portfólio empresarial verificado
[ ] App associado ao portfólio correto
[ ] WABA e número comercial confirmados
[ ] Usuário do sistema e ativos atribuídos
[ ] Permissões de mensageria e gerenciamento concedidas
[ ] Token armazenado somente no campo seguro da fila
[ ] Webhook validado e evento de mensagens assinado
[ ] Cobrança válida e fila habilitada
```

> **Fluxo antigo:** o Manual de Uso descreve cliques detalhados no Facebook Developers e no Business Manager. Esses menus são voláteis e podem não corresponder à interface atual. A Meta também pode exigir análise do app, vídeo e documentação. Use o roteiro acima como checklist, siga a interface vigente e não prometa suporte da Habilis para exigências de publicação de um app próprio.

## 5. Templates da Cloud API

Templates são mensagens pré-aprovadas pela Meta para comunicações iniciadas pela empresa fora das condições de mensagem livre. A classificação, a cobrança e os critérios de aprovação pertencem à Meta.

### Criar pela plataforma

1. Acesse **Templates › Templates WA Cloud**.
2. Clique em **+ Adicionar** e escolha **Cloud API**.
3. Selecione a categoria vigente apresentada pela interface — como Marketing, Utilidade ou Autenticação — e avance.
4. Configure idioma, corpo e, quando aplicável, cabeçalho, rodapé, botões e exemplos das variáveis.
5. Clique em **Publicar template** e acompanhe o estado de análise da Meta.

> **Escopo confirmado:** na versão 9.2, a criação de templates básicos está disponível tanto para WA Cloud API (Tech Provider) quanto para WA Cloud API (Dev App). Edição e exclusão continuam no painel da Meta.

### Checklist para aprovação e qualidade

| Verificação | Boa prática |
|---|---|
| Categoria | Classifique pelo objetivo real; conteúdo promocional não deve ser disfarçado como utilidade. |
| Consentimento | Mantenha evidência de opt-in e uma saída clara para interromper mensagens. |
| Variáveis | Na integração documentada, use variáveis numéricas, sequenciais e com exemplos coerentes; não deixe uma variável isolada como todo o texto. |
| Conteúdo | Use linguagem clara, contexto suficiente, ortografia revisada e sem solicitação de credenciais ou dados financeiros completos. |
| Idioma | Faça o conteúdo corresponder ao idioma selecionado. |
| Links | Use destino legítimo e identificável; valide as regras atuais da Meta para URL e botões. |
| Mídia | Inclua amostra quando a Meta solicitar e respeite formato e tamanho aceitos. |
| Qualidade | Monitore bloqueios, denúncias, leitura e pausas; reduza volume e corrija segmentação ao primeiro sinal de queda. |

> **Valores e janelas de cobrança:** materiais anteriores descrevem modelos de preço e franquias que podem estar desatualizados. Consulte a documentação oficial de precificação no momento da proposta e do envio. Não use números históricos deste acervo em orçamento.

## 6. WhatsApp Flows em URA e automações

O WhatsApp Flows permite formulários, menus e tarefas interativas dentro da conversa, como cadastro, cotação e agendamento. O recurso documentado funciona **somente em filas oficiais**.

1. No WhatsApp Manager da empresa, crie o Flow e valide sua estrutura.
2. Publique o Flow na Meta.
3. Na URA ou no Fluxo de Automação da plataforma, adicione o elemento **Enviar Flow**.
4. Selecione o Flow publicado e informe os dados exigidos pelo JSON no recurso **Adicionar Dado**.
5. Crie um Gatilho de Mensagem do tipo **Resposta Flow** para processar o retorno e encaminhar a próxima ação.
6. Teste a experiência em aparelho celular antes de liberar para produção.

### Conferência do JSON

```
{
  "version": "<versão suportada pela Meta>",
  "screens": [
    {
      "id": "ETAPA_EXEMPLO",
      "data": {
        "chave_exemplo": { "type": "string" }
      }
    }
  ]
}
```

Se uma tela declarar `data`, cada chave necessária deve ser enviada no elemento da automação. O material de apoio registra que **dados do tipo array/lista não eram suportados pela plataforma na data do documento**.

> **Compatibilidade:** trate a ausência de suporte a array/lista como restrição da versão documentada, não como regra permanente. Confirme na versão instalada. O acervo também registra que Flows devem ser testados em celular, pois a experiência pode não estar disponível em todos os clientes do WhatsApp.

## 7. Grupos, comunidades, canais e listas

Grupos do WhatsApp não se confundem com **Grupos de Acesso** internos da plataforma. Esta seção trata das conversas coletivas no aplicativo e se aplica principalmente às conexões não oficiais WAMD2/WAMD3.

| Cenário | Orientação operacional |
|---|---|
| Comunidades e canais no número WAMD | Saia deles. O guia os registra como não suportados e geradores de alto volume de eventos. |
| Grupos em WAMD2/WAMD3 | Evite; mantenha somente os estritamente necessários à operação. |
| Dois números do sistema no mesmo grupo | Remova um deles para evitar duplicação de eventos, gargalo e instabilidade. |
| Sessões paralelas | Mantenha somente a sessão do sistema e encerre outros dispositivos conectados quando a operação depender de WAMD2/WAMD3. |
| Aparelho | Prefira Android recente, WhatsApp atualizado, internet estável, notificações desativadas e download automático de mídia desabilitado. |
| Coexistence | Não conte com sincronização de grupos ou listas de transmissão para a API. |

> **Legado sem garantia:** WAMD2 e WAMD3 dependem de bibliotecas comunitárias e engenharia reversa. Não há garantia de estabilidade, continuidade ou compatibilidade. WAMD original está documentada como descontinuada para melhorias; planeje migração gradual para a Cloud API oficial. Para o que mudou nessas conexões nas versões 13.0.10 e 14.1.4 — importação de sessão autenticada (contorno do passkey) e suporte a mensagens com botões — veja a seção 13.

## 8. Gupshup — integração legada

O acervo registra uma integração histórica com a Gupshup. Ela não deve ser adotada em uma nova implantação sem confirmação comercial e técnica de que a fila continua disponível na versão atual.

1. Confirme que existe contrato ativo, saldo disponível e app aprovado no provedor.
2. Na fila, informe a credencial da **conta**, o número de origem e o nome do app — nunca registre esses valores em chamados ou manuais.
3. No provedor, configure o webhook no formato Gupshup usando a URL exibida pela própria fila.
4. Faça um teste controlado de entrada e saída e valide os eventos no histórico da fila.

```
https://<dominio-da-instancia>/webhook/process?id=<id-da-fila>
```

> **Segredo operacional:** a API Key é obtida no nível da conta Gupshup, não no app. Trate-a como credencial. Ao migrar um número de provedor externo para Cloud API, coordene a liberação do ativo e a confirmação em duas etapas com o provedor anterior; não exclua ativos sem plano de retorno e backup quando aplicável.

## 9. Diagnóstico de demandas Meta

Antes de alterar a fila, determine em qual camada está a falha. A API pode estar saudável enquanto o portfólio, o número, o template, a mídia ou a autorização estão pendentes.

| Sintoma | Verificação inicial | Encaminhamento |
|---|---|---|
| Mensagem não envia | Registre horário, fila, direção, tipo de mensagem, código e texto do erro; teste um único contato autorizado. | Consulte o código na documentação da Meta; valide janela, template, qualidade, limite e destinatário. |
| Mensagem não chega à plataforma | Compare envio e recebimento, confirme status da fila e verifique incidente público. | Em Coexistence, identifique dispositivo e tipo de mensagem; em Dev App, valide assinatura do webhook e permissões sem expor token. |
| “Conteúdo não suportado” | Identifique o tipo de mensagem e o dispositivo de origem. | Trate como limitação da Cloud API/Coexistence quando confirmado; não tente corrigir com limites internos. |
| Template rejeitado ou pausado | Leia o motivo e o status no WhatsApp Manager. | Corrija categoria, conteúdo, variáveis, idioma, mídia ou opt-in; reenvie ou solicite revisão conforme a opção oferecida pela Meta. |
| Mídia falha | Confira tipo, extensão, tamanho e acesso ao arquivo. | Use os limites atuais da documentação de mídia da Meta; alterar limite geral da plataforma não amplia a Cloud API. |
| Conta/portfólio desativado | Todos os números da WABA/conta pararam? | Revise empresa, site, categoria, documentos, política e cobrança antes da apelação. |
| Número banido | Somente um número parou e há aviso de política/qualidade? | Revise atividade, opt-in, denúncias e produtos; use a revisão oficial com argumentação documentada. |
| Conexão oficial instável em massa | Compare filas, horários e regiões. | Consulte Meta Status; o incidente pode levar algum tempo para aparecer. |
| Pop-up ou cadastro integrado não conclui | Confira bloqueador de pop-up, pessoa administradora, portfólio selecionado e pendências. | Reabra o fluxo e mantenha as duas janelas até “Autenticado”. |

### Coleta mínima para suporte

```
Instância: <nome lógico, sem credenciais>
Fila: <identificador interno>
Data/hora e fuso: <momento exato>
Direção: entrada | saída
Modalidade: Tech Provider | Dev App | Coexistence | WAMD2 | WAMD3 | legado
Tipo: texto | template | mídia | Flow | outro
Erro: <código e mensagem literal>
Reprodução: <passos objetivos>
Escopo: <um contato, uma fila ou várias filas>
Evidência sanitizada: <sem token, código, telefone completo ou PII>
```

> **Relato útil:** escolha uma ocorrência reproduzível e forneça horário e erro exatos. “Vários clientes com problema” não permite correlacionar webhook, evento, fila ou incidente da Meta.

## 10. Desativação, banimento e apelação

**Desativação da conta** afeta os números associados à conta; **banimento do número** afeta o número específico. A distinção define o diagnóstico e evita uma apelação prematura.

1. Não recorra imediatamente. Primeiro identifique se a restrição está no portfólio, WABA, número, template ou cobrança.
2. Revise integralmente o checklist de onboarding, a atividade, os produtos oferecidos, o opt-in e a qualidade.
3. Corrija inconsistências entre registro empresarial, site e Meta; mantenha evidências das correções.
4. Na conta do cliente, use o canal de revisão disponibilizado pela Meta e descreva fatos, histórico da empresa, conformidade e por que a decisão parece um falso positivo.
5. Acompanhe o protocolo e não crie recursos duplicados sem nova evidência.
6. Se a revisão for negada e a conexão for Tech Provider, encaminhe ao suporte Habilis para avaliar a possibilidade de uma segunda camada de apelação; isso não garante reativação nem detalhamento do motivo.

> **Privacidade no escalonamento:** envie dados empresariais e estatísticas somente pelo canal seguro indicado pelo suporte. O identificador da WABA, documentos e capturas do cliente não devem ser publicados em grupos, páginas do manual ou conversas sem controle de acesso.

## 11. Boas práticas contínuas

- Mantenha site, domínio, política de privacidade, cadastro empresarial e categoria sempre coerentes e disponíveis.
- Use opt-in explícito, segmentação e opt-out simples; não compre listas de contatos.
- Aqueça o volume de envio de forma gradual e monitore qualidade, denúncias, bloqueios e pausas de template.
- Use templates somente para a finalidade aprovada e nunca solicite senha, código de autenticação, cartão completo ou credenciais.
- Revise periodicamente administradores, autenticação de dois fatores, usuários do sistema, apps e ativos atribuídos.
- Guarde tokens e chaves apenas nos campos seguros. Ao suspeitar de exposição, revogue e gere novos segredos no provedor.
- Valide alterações primeiro em cenário controlado e registre data, versão da plataforma e resultado.
- Para WAMD2/WAMD3, reduza grupos e eventos, mantenha sessão exclusiva e tenha plano de migração; não prometa disponibilidade equivalente à oficial.
- Para Coexistence, alinhe previamente as limitações de dispositivos, tipos de mensagem, histórico e grupos.

## 12. Referências oficiais e hierarquia de decisão

1. **Primeiro:** mensagem, status e motivo exibidos no Business Manager, WhatsApp Manager ou cadastro integrado da conta afetada.
2. **Depois:** [visão geral da plataforma](https://developers.facebook.com/documentation/business-messaging/whatsapp/overview), [códigos de erro](https://developers.facebook.com/documentation/business-messaging/whatsapp/support/error-codes), [mídias](https://developers.facebook.com/documentation/business-messaging/whatsapp/business-phone-numbers/media/) e política vigente da Meta.
3. **Em incidentes:** Meta Status e comparação entre filas/contas.
4. **Por fim:** suporte da plataforma, com evidência sanitizada e uma ocorrência reproduzível.

> **Fontes internas consolidadas:** Manual de Uso oficial; Guia Demandas Meta — Cloud API e Business Manager (2026); Meta WAMD e Cloud API (Dev App e Tech Provider); WhatsApp Flow; Gupshup; Guia de Boas Práticas — Grupos WA; Comunicados de Versões (doc oficial) para as novidades das versões 13.0.10 a 14.1.10 (seção 13). Em conflito, este capítulo prioriza o guia de 2026 e a documentação atual da Meta; instruções históricas permanecem identificadas como legado.

## 13. Novidades recentes dos canais (v13.0.10 a v14.1.10)

As versões 13 e 14.x mudaram o comportamento de alguns canais. Os itens abaixo vêm dos **Comunicados de Versões (doc oficial)** da Habilis e complementam este capítulo; onde a nota oficial não detalha, isso é sinalizado.

| Versão | Canal | Novidade relativa a canais |
|---|---|---|
| `13.0.10` (06/07/2026) | WAMD2 | Importação de sessão já autenticada do WhatsApp Web em filas WAMD2, para lidar com os casos em que a Meta passou a exigir passkey. |
| `14` (14/07/2026) | URA/Automação e oficial | O elemento de enviar mensagem comum na URA/Automação passa a permitir enviar botões (sem espera por resposta); o cadastro de mensagens pré-definidas passa a permitir cadastrar botões; o endpoint `enqueueMessageToSend` passa a permitir envio de mensagem livre em oficial, desde que exista janela aberta com o cliente no momento do envio. |
| `14.1.4` (03/09/2026) | WAMD2 / WAMD3 | Suporte a mensagens com botões em filas WAMD2 e WAMD3. |
| `14.1.10` (18/09/2026) | Cloud API | Delay e agregação de mensagens enviadas em filas Cloud API, para redução de custos. |

### 13.1. WAMD2: importar sessão autenticada (contorno do passkey)

A v13.0.10 adicionou a possibilidade de **importar uma sessão já autenticada do WhatsApp Web** numa fila WAMD2. O objetivo declarado é tratar os casos em que a Meta passou a exigir **passkey** na autenticação. Processo comunicado:

1. No navegador do cliente, crie um **Favorito/Bookmark** e, no lugar da URL, cole o **script completo** do arquivo indicado no comunicado (importante copiar todo o conteúdo).
2. Abra o **WhatsApp Web** normalmente no Chrome, faça a autenticação (ler o QR Code e concluir a assinatura com a passkey) e aguarde carregar por completo.
3. Com o WhatsApp Web já carregado, clique no **Favorito** criado. Uma janela abrirá para escolher onde salvar o arquivo da sessão; salve e confirme. A sessão é encerrada no navegador.
4. No sistema, numa fila WAMD2, **desabilite a fila**, clique em **Importar sessão** e selecione o arquivo exportado. A fila se habilita e autentica automaticamente com os dados da sessão.

> **Validade e uso único:** o arquivo gerado **vale por 3 horas** e, depois de importado, **não serve para ser usado de novo**. Se a importação não der certo, é preciso repetir todo o processo. Trate o arquivo como credencial: contém uma sessão autenticada — não o compartilhe nem o anexe a chamados.

### 13.2. Botões em WAMD2 e WAMD3 (v14.1.4)

A v14.1.4 passou a suportar **mensagens com botões** também nas filas não oficiais **WAMD2** e **WAMD3**. Antes, o envio de botões era um recurso ligado às filas oficiais / ao fluxo de mensagens pré-definidas da v14. Na mesma versão foram corrigidos, nessas filas, *on status* (HAB-242) e o processamento de mensagens recebidas na **WAMD3** (HAB-272). Lembre que WAMD2/WAMD3 seguem sendo conexões não oficiais, sem garantia de estabilidade (ver seção 7) — o suporte a botões não altera essa natureza.

### 13.3. Cloud API: delay e agregação de mensagens (v14.1.10)

A v14.1.10, liberada a todos os clientes, trouxe **delay e agregação de mensagens enviadas em filas Cloud API** com o objetivo de **reduzir custos**. Em vez de disparar cada mensagem isoladamente, o envio em filas Cloud API pode ser retardado/agrupado. O comunicado **não detalha** os parâmetros de tempo, os limites de agrupamento nem como configurar o recurso — confirme na tela da fila e na versão instalada (ver incertezas). A mesma versão corrigiu itens relevantes a canais, listados adiante.

### 13.4. Correções de canais na v14 e na v14.1.10

- **v14.1.10 · não oficiais (HAB-260):** filas de WhatsApp não oficiais passam a **atualizar a lista de grupos a cada reconexão**; grupos em que o número entra depois do pareamento passam a aparecer, e a troca de nome de grupo passa a ser refletida.
- **v14.1.10 · Facebook/Instagram (HAB-286):** ao reconectar uma fila, as mensagens passam a sair com a **conexão nova**, e não mais com o token antigo.
- **v14.1.10 · Facebook/Instagram (HAB-318):** a tela de **saúde** passa a mostrar se a conexão tem permissão para receber comentários e quais campos estão assinados.
- **v14.1.10 · URA/automação (HAB-218):** o elemento **“Processar com IA”** passa a processar arquivos **PDF**, que antes eram ignorados.
- **v14.1.10 · arquivos (HAB-256):** arquivos de tipo pouco comum (ex.: `.dwg` ) passam a ser enviados com o tipo correto e o nome preservado, inclusive em grupos de WhatsApp.
- **v14.1.10 · Coexistence (HAB-303):** a análise de fechamento por IA não classifica mais como “não atendido” os atendimentos em que o agente respondeu, inclusive em conversas longas e com templates.

> **Hierarquia de decisão (reforço):** para comportamento de canal, a fonte oficial primária continua sendo o que a Meta exibe (WhatsApp Manager / Business Manager) e a documentação vigente (seção 12). Os itens desta seção descrevem *o que o sistema passou a fazer* nessas versões; número, validade e escopo dependem da versão instalada na instância.

> **Incertezas desta seção:**
>
> - O comunicado da v14.1.10 **não traz os parâmetros** do delay/agregação em Cloud API (tempo, tamanho do lote, onde configurar). Valide na tela da fila e na versão instalada.
> - O comunicado da v13.0.10 **não reproduz o script** do bookmark nem o formato do arquivo de sessão; obtenha o arquivo pelo canal oficial da Habilis.
> - “Botões em WAMD2/WAMD3” cobre o suporte a mensagens com botões; não implica paridade total de recursos com a Cloud API oficial.

## 14. Portfólio da Meta na fila WA Smarte e atendimento por identificador

Numa fila **WA Smarte** o número está ligado a um portfólio empresarial da Meta, e a fila pode guardar o identificador desse portfólio. Com ele preenchido, a operação consegue atender um cliente que se apresenta apenas pelo identificador de WhatsApp dele (BSUID), sem telefone conhecido.

| Item | Comportamento |
|---|---|
| Portfólio da fila | Identificador numérico do portfólio empresarial da Meta ao qual o número da fila pertence. É opcional e aceita somente dígitos; qualquer outro caractere é recusado com o erro `QUEUE_034`. Pela API, o valor fica no bloco de configuração avançada da fila, no campo `businessid`. |
| Sem o portfólio | A fila continua atendendo quem chega com número de telefone. O que fica indisponível é a abertura de atendimento por identificador, que depende do portfólio para saber a qual conta o BSUID pertence. |
| Abertura por identificador | Na tela de abertura de atendimento há dois caminhos: o número com DDD ou o identificador do cliente no portfólio. Quando o contato não tem telefone cadastrado, o sistema avisa que o atendimento será iniciado com o envio de um modelo aprovado para o identificador de WhatsApp (BSUID) do cliente — e é o seletor de portfólio dessa tela que define a conta usada no envio. |

> **Boa prática:** guarde o identificador do portfólio junto do restante da configuração da fila. Quando a edição é feita pela API, o bloco de configuração avançada é substituído por inteiro: leia a fila antes, altere só o campo desejado e reenvie os valores com `***` preservados, senão a credencial do canal se perde.

> **Atenção:** o BSUID é um identificador do WhatsApp, não um telefone. Ele não serve para busca por número, para campanhas por lista de telefones nem para elementos que exigem um número de destino; nesses casos o atendimento precisa do número do cliente.

---

# Uso e Custos da Conta WhatsApp (Meta)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/canais-whatsapp-uso-custos.html*

**Resumo.** O relatório por fila que mostra quanto a conta do WhatsApp Business consumiu, do que esse consumo era feito e por onde ele entrou. Serve para fechar o mês com número na mão, para achar a fila que está gastando demais e para decidir template e categoria com base em custo — não em impressão.

## 1. Para que serve e o que ele não é

A cobrança da Meta é por mensagem, e a maior parte do que uma operação envia é mensagem de template: lembrete, aviso de pedido, código de acesso, campanha. Quem paga a conta precisa de três respostas: quanto foi, de que categoria veio e qual fila puxou o volume. Este relatório entrega as três, fila por fila, lendo os dados direto da conta do WhatsApp Business.

Três limites precisam estar claros antes de abrir a tela:

- **É orientativo.** Os valores vêm da Meta, mas podem chegar com atraso e com ajuste retroativo. A tela diz isso no pé da janela: *Relatório orientativo, com valores aproximados obtidos da Meta. Não substitui as informações oficiais de faturamento do Gerenciador do WhatsApp da Meta.*
- **É por fila, não por conta.** Uma conta do WhatsApp Business pode alimentar vários números. O relatório mostra o que aquela fila originou; para o total da conta, some as filas ou leia o Gerenciador.
- **Precisa de coleta.** Nada aparece antes da primeira coleta da fila. A rotina automática roda de madrugada; a primeira leitura de uma fila recém-conectada costuma exigir o botão *Coletar agora*.

## 2. Onde abrir

A tela fica na lista de filas, em **Configurações › Filas**. A coluna *Funções* de cada linha traz o ícone de gráfico com a dica *Uso e custos da Meta*.

O botão existe apenas nas filas de WhatsApp Cloud API — as duas modalidades: **WA Cloud API (Dev App)** e **WA Cloud API** (Tech Provider). Filas de outros canais (WAMD, WebChat, Telegram, e-mail, Instagram) não exibem o ícone, porque não têm cobrança de mensagem na Meta. Se o ícone não aparece em uma fila de WhatsApp, confira primeiro o tipo da fila: uma fila antiga conectada por outro método não tem esse dado.

*Figura: Na coluna *Funções*, o ícone de barras abre o relatório da fila. A dica com o nome da ação aparece ao passar o mouse — é o mesmo ponto onde ficam as demais ações da fila.*

A janela abre sobre a própria lista, larga e alta, e fecha com o X no canto. O filtro e a rolagem da grade continuam como estavam.

## 3. Período

O seletor de período abre com **Este mês**. As opções e o intervalo que cada uma monta:

| Opção | Intervalo |
|---|---|
| Este mês | Do dia 1º até hoje. |
| Mês anterior | O mês fechado anterior, do primeiro ao último dia. |
| Últimos 7 dias | De seis dias atrás até hoje. |
| Últimos 30 dias | De 29 dias atrás até hoje. |
| Últimos 90 dias | De 89 dias atrás até hoje. |
| Personalizado | Duas datas escolhidas à mão, aplicadas com o botão Aplicar. |

No modo personalizado valem três regras: as duas datas são obrigatórias; a data inicial não pode ser posterior à final; e o intervalo não pode passar de **366 dias** — quem tenta recebe *O período pode ter no máximo 366 dias*. O limite não é capricho: a origem das mensagens é calculada mensagem a mensagem e um recorte longo demais estoura o tempo de resposta.

Ao lado do período aparece o intervalo efetivo (por exemplo *01/11/2026 – 24/11/2026*) e, quando a data final ficou no passado, o atalho **Atualizar até hoje**, que estica o fim do recorte sem mexer no início.

*Figura: Os atalhos cobrem o fechamento de mês e as janelas curtas de investigação. Para comparar dois meses, use *Personalizado* e mantenha o mesmo número de dias nos dois recortes.*

## 4. Como os dados chegam

A coleta é automática e roda de madrugada, trazendo os dados até o dia anterior. O rodapé da janela mostra o carimbo *Dados até dd/mm* — é a data que você deve citar em qualquer conversa sobre número.

Dois detalhes explicam leituras que parecem erradas:

- **A Meta ainda ajusta os últimos 3 dias.** Os números recentes podem subir ou descer na coleta seguinte. Fechamento de mês sério espera dois ou três dias.
- **Hoje é parcial.** O dia corrente só aparece completo depois da coleta do dia seguinte.

Quando não se quer esperar a madrugada, o botão **Coletar agora** dispara a coleta na hora. Enquanto ela roda, a janela mostra *Buscando na Meta…* e consulta o andamento a cada poucos segundos por até quinze minutos. O aviso da própria tela é literal: *Pode levar alguns minutos. Você pode fechar esta janela: a busca continua e o relatório mostra os dados novos quando você voltar*. Fechar não cancela nada.

## 5. Quando não há dados: o que cada aviso significa

Um relatório vazio não é um relatório zerado. A tela distingue “não consegui falar com a Meta” de “a Meta respondeu e não houve cobrança”. Os avisos e o que fazer:

| Situação na tela | O que aconteceu | Ação |
|---|---|---|
| A Meta recusou o acesso desta fila (token expirado ou revogado) | O token da conexão não vale mais. | Reconectar a fila. Nenhuma coleta acontece até isso ser resolvido. |
| O acesso desta fila não tem permissão para ler o uso da conta | A conexão foi autorizada sem a permissão de gerenciamento da conta do WhatsApp Business. | Reconectar concedendo a permissão de gerenciamento. |
| A conta do WhatsApp Business desta fila não foi encontrada na Meta | A conta referenciada não existe mais ou está inacessível para o token. | Conferir a conexão da fila e a conta correta no Gerenciador. |
| O número desta fila não pertence à conta do WhatsApp Business configurada | O número e a conta não batem. | Conferir a conexão. É o aviso mais comum em fila remontada com número de outra conta. |
| Ainda não há dados desta fila + A primeira coleta acontece automaticamente na madrugada | Fila conectada e sem coleta ainda. | Usar Coletar agora se o número for urgente. |
| A coleta só começa depois de resolvido o problema de conexão indicado acima | Há um aviso de conexão na própria janela. | Resolver o aviso primeiro; o botão de coleta fica bloqueado. |
| O período é longo demais para calcular a origem das mensagens | Só o bloco de origem falhou; o resto do relatório está válido. | Reduzir o período. |

*Figura: O aviso de conexão vem antes de qualquer número — de propósito. Enquanto ele estiver na tela, os cartões e tabelas não têm o que mostrar, e o botão de coleta fica desabilitado.*

## 6. Resumo do período

Quatro cartões resumem o recorte. A leitura correta depende de saber o que cada um conta:

| Cartão | O que mostra | Como ler |
|---|---|---|
| Custo no período | O valor cobrado, com um selo que diz a origem do número: Informado pela Meta, Parcialmente estimado ou Estimado. | Se o selo não for “Informado pela Meta”, o valor é conta feita com os valores de referência — trate como estimativa. |
| Mensagens pagas | As mensagens que a Meta cobra, com uma linha de contexto de N entregues. | É o volume que gera custo. A dica do cartão explica: as entregues no período são a soma das pagas com as gratuitas. |
| Mensagens gratuitas | As entregues sem cobrança, quebradas por motivo (franquia de atendimento, entrada por anúncio). | Volume alto aqui é bom: atendimento dentro da janela e conversa vinda de anúncio não são cobrados. |
| Atendimentos | Quantos atendimentos a fila teve no período e o custo médio por atendimento. | É o número que interessa para o negócio: custo por conversa, não custo por mensagem. |

O selo do custo tem três leituras e a própria tela as explica:

- *Informado pela Meta* — a conta recebeu o custo real de tudo que foi cobrado.
- *Parcialmente estimado* — parte veio da Meta, parte foi calculada pelos valores de referência.
- *Estimado* — a Meta não informou o custo desta conta; o valor é o total de mensagens pagas multiplicado pelo valor por mensagem cadastrado.

Quando existe mensagem paga sem custo da Meta e sem valor cadastrado, a tela avisa e não maquia: *Mensagens pagas fora do custo: N*, seguido de *Falta o valor por mensagem de …*. Essas mensagens ficam fora do total. É a causa mais frequente de o painel ficar abaixo da fatura.

## 7. Dia a dia

O gráfico diário mostra o período dia a dia, com duas visões alternáveis: **Mensagens** (empilhadas por categoria) e **Custo**. A dica de cada coluna traz o dia, o valor e, quando a categoria tem mais de uma parcela, o total do dia.

O gráfico não junta dias: dia sem movimento fica sem coluna, e não com zero. Um vale no meio do mês costuma ser dia sem disparo de campanha, não falha de coleta — para confirmar, olhe a tabela de categorias e o carimbo de dados.

## 8. Mensagens e custo por categoria

A tabela cruza categoria, mensagens pagas e gratuitas. As categorias são as da Meta, com o nome traduzido na tela:

| Categoria | Nome na tela | O que entra |
|---|---|---|
| MARKETING | Marketing | Promoções, ofertas e convites enviados por template. |
| MARKETING_LITE | Marketing (MM Lite) | Variante de marketing de custo reduzido, quando a conta está habilitada a usá-la. |
| UTILITY | Utilidade | Avisos de pedido, entrega, cobrança e outras atualizações enviadas por template. |
| AUTHENTICATION | Autenticação | Códigos de verificação e de acesso. |
| AUTHENTICATION_INTERNATIONAL | Autenticação internacional | O mesmo tipo de código, com tarifa internacional. |
| SERVICE | Serviço | Respostas dentro da janela de 24 horas aberta pelo cliente. |

Use esta tabela para responder “o que puxou o custo”. Em operações de varejo o padrão é Marketing dominar o volume; quando Utilidade cresce sem o volume de pedidos crescer, quase sempre é automação disparando aviso em duplicidade.

Se uma linha aparece com volume e outra não, não conclua que a categoria não existe na conta: a tabela só lista categoria com movimento no período.

## 9. Quem enviou as mensagens

Este bloco responde a pergunta que o total não responde: de onde veio o tráfego da fila. As colunas são *Origem*, *Tipo*, *Mensagens enviadas*, *% das enviadas* e *Custo aproximado*.

O *Tipo* classifica a cobrança daquela origem:

- **Paga** — a mensagem foi cobrada.
- **Franquia de atendimento** — conversa dentro da janela aberta pelo cliente, sem cobrança.
- **Entrada por anúncio** — conversa aberta por um ponto de entrada gratuito, como anúncio com clique para o WhatsApp.

A porcentagem é sempre sobre o total de mensagens *enviadas pela fila* no período — não sobre as pagas. Por isso a soma das origens fecha em 100% mesmo quando boa parte é gratuita.

O custo por origem é aproximado e rateado: a tela avisa quando não consegue atribuir tudo (*Não inclui o custo de …*). Para rateio fino, use a tabela de categorias e o custo por template.

Este é o bloco mais caro de calcular. Ele aparece depois do resto e tem três estados próprios: *Calculando a origem das mensagens…*, o erro de período longo e o erro de falha. Nenhum deles invalida os cartões e as outras tabelas.

## 10. Templates e os insights da Meta

A tabela de templates é a mais acionável do relatório: *Template*, *Categoria*, *Idioma*, *Enviados*, *Entregues*, *Lidos*, *Taxa de leitura (%)*, *Cliques* e *Custo*. Com ela você descobre o template que gasta e não é lido, e o que sustenta a operação.

Duas notas da própria tela mudam a leitura:

- **A Meta atualiza leituras e cliques só até 7 dias após o envio.** Template antigo não “perde” leitura: ele deixa de ser atualizado. Taxa de leitura de campanha velha é número congelado, não desempenho atual.
- **Sem insights habilitados, a conta pode não informar custo por template.** Aí a tabela traz os volumes e o aviso *A Meta não informa o custo por template desta conta*.

Os insights são o recurso da Meta que libera enviados, entregues, lidos, cliques e custo por template. Sem eles, esse bloco fica limitado. Habilitar é decisão de administrador e tem consequências que a tela apresenta antes de qualquer clique:

- **É irreversível.** *Depois de habilitados, os insights não podem ser desligados.*
- **Vale para a conta inteira**, não só para a fila que está aberta.
- **A Meta passa a rastrear os cliques nos links das mensagens e a usar dados anonimizados das conversas.**
- **Os dados aparecem a partir da próxima coleta** — habilitar não preenche o passado.

Quem não é administrador vê o aviso *Peça a um administrador para habilitar os insights* e o botão desabilitado. A confirmação exige marcar *Entendo que esta ação não pode ser desfeita* e só então libera *Habilitar insights definitivamente*.

A tabela de templates pode ser exportada para Excel a partir da própria janela, com o nome do arquivo carregando o identificador da fila e o intervalo do período — útil para anexar ao fechamento.

## 11. Por país e Tráfego geral

O bloco de detalhe tem duas visões, *País* e *Tráfego geral*. A primeira abre pagas, gratuitas e custo por país de destino — serve para detectar DDI errado em cadastro, que gera tarifa internacional sem ninguém notar.

A segunda é a que costuma gerar dúvida, e a própria tela se antecipa: a *Contagem geral do número* vem de outro relatório da Meta, com outros critérios, e inclui mensagens que não entram na cobrança, como as recebidas dos clientes. Por isso ela nunca fecha com o resumo de pagas e gratuitas, e isso não é erro de soma.

Regra prática: para custo e volume cobrado, use os cartões e as categorias; para dimensionar o movimento do número, use o tráfego geral. Não misture os dois no mesmo relatório.

## 12. Valores de referência

É o cadastro que permite estimar custo quando a Meta não informa o valor. Você informa a moeda e quanto custa uma mensagem paga em cada categoria; categorias que a operação não usa ficam em branco.

| Campo | Regra |
|---|---|
| Moeda | Código de três letras, como `USD` ou `BRL`. O campo aceita só letras e corta em três posições. |
| Marketing | Valor por mensagem paga desta categoria. |
| Marketing (MM Lite) | Idem, para a variante de custo reduzido. |
| Utilidade | Idem. |
| Autenticação | Idem. |
| Autenticação internacional | Idem. |
| Serviço | Idem. |

Três avisos guiam o preenchimento: *Somente administradores podem alterar os valores de referência*; a data do último salvamento aparece como *Atualizado em …*; e, quando há volume pago sem valor naquela categoria, aparece *Há mensagens pagas sem valor nesta categoria* — é o convite para completar o cadastro.

O efeito prático é direto: enquanto faltar valor, o custo daquelas mensagens fica fora do total e o selo do cartão muda para *Parcialmente estimado*. Preencher com os valores da própria fatura resolve a estimativa sem inventar tarifa.

*Figura: O cadastro é por categoria, na moeda da conta. Deixar em branco é a forma de dizer “não uso esta categoria” — não é o mesmo que valor zero.*

## 13. Fechamento mensal: exemplo completo

Cenário: operação com três filas de WhatsApp Cloud API, fechamento do mês anterior, moeda USD. Os números abaixo são de exemplo, para mostrar a mecânica.

1. **Abra cada fila com o mesmo período.** Selecione *Mês anterior* nas três. Anote o carimbo *Dados até* de cada uma — se uma delas estiver um dia atrás das outras, o fechamento fica torto.
2. **Anote os quatro cartões por fila.** Na fila principal do exemplo: 12.480 mensagens pagas, 8.320 gratuitas, 20.800 entregues (12.480 + 8.320), 1.120 atendimentos e custo de US$ 154,75 com selo *Informado pela Meta*.
3. **Confira o custo por atendimento.** 154,75 ÷ 1.120 = **0,1382**, ou seja, cerca de 14 centavos de dólar por atendimento. Esse é o número que se leva para a diretoria; o custo por mensagem não diz nada sozinho.
4. **Olhe as categorias.** Se Marketing responde por 9.120 das 12.480 pagas (73,1% do volume pago), o custo é uma decisão de campanha — cortar lembrete de utilidade não resolve.
5. **Verifique as mensagens fora do custo.** Se o rodapé do cartão de custo apontar *Mensagens pagas fora do custo: 940*, essas mensagens não entraram no total. Com valor de Utilidade a US$ 0,008, elas representam 940 × 0,008 = **US$ 7,52**.
6. **Feche com a estimativa corrigida.** 154,75 + 7,52 = **US$ 162,27** como valor provável do período.
7. **Compare com a fatura.** Fatura do Gerenciador: US$ 161,20. A diferença de 1,07 é ruído de arredondamento e do ajuste dos últimos dias — dentro do esperado. Diferença grande e sistemática é cadastro faltando ou fila não somada.
8. **Guarde a evidência.** Exporte a tabela de templates de cada fila e anexe ao fechamento com o período e o carimbo de dados. Sem isso, o número não é reproduzível três meses depois.

> **Regra de ouro do fechamento.** Sempre o mesmo recorte, sempre o mesmo conjunto de filas, sempre o carimbo de data junto. Fechamento que muda de método a cada mês não permite comparar mês nenhum.

## 14. Os mesmos números pela API

A janela conversa com o backend por um conjunto pequeno de rotas. Todas exigem sessão autenticada e recebem a fila por `queueId`:

| Rota | Método | Parâmetros | Para que serve |
|---|---|---|---|
| `/metausage/report` | GET | `queueId`, `from`, `to` ( `AAAA-MM-DD` ) | Relatório do período: totais, categorias, dias, países e o estado da coleta. |
| `/metausage/origins` | GET | `queueId`, `from`, `to` | Origem das mensagens enviadas, com tipo de cobrança e custo aproximado. |
| `/metausage/prices` | GET | `queueId` | Valores de referência cadastrados e a data do último salvamento. |
| `/metausage/prices` | PUT | `queueId`, `currency`, `rates` | Grava os valores por categoria. Restrito a administrador. |
| `/metausage/status` | GET | `queueId` | Andamento da coleta, usada pela janela enquanto a busca roda. |
| `/metausage/refresh` | POST | `queueId` | Dispara a coleta imediata (o Coletar agora ). |
| `/metausage/enableInsights` | POST | `queueId` | Habilita os insights na conta do WhatsApp Business. Irreversível. |

O relatório devolve ainda o bloco de sincronização com o estado da fila (`status`, `running`, `lastRunAt`, `lastOkAt`, `lastManualAt`, `syncedThrough`, `insightsEnabled`, `costAvailable`, `currency`, `waba`, `phone`). É esse bloco que decide o aviso exibido — vale checá-lo antes de automatizar qualquer leitura.

Quem consome esses dados por integração deve tratar dois casos que a tela trata: coleta bloqueada (o número não cresce porque nada foi coletado) e custo parcial (o total é estimativa). Somar os dois sem ler o estado produz relatório financeiro errado.

## 15. Perguntas frequentes

### O total do painel fica abaixo da fatura. Está errado?

Provavelmente não. Verifique o aviso de *mensagens pagas fora do custo*: mensagem paga sem custo da Meta e sem valor de referência cadastrado não entra no total. Complete os valores de referência e o número se aproxima. Se a diferença persistir e for grande, confira se há outra fila usando o mesmo número.

### Por que as entregues não batem com a soma das pagas e gratuitas?

Nessa tela elas batem por definição: entregues é pagas mais gratuitas. Quando o número não fecha é porque um dos lados é de outro bloco — normalmente a *Contagem geral do número*, no tráfego geral, que inclui mensagens recebidas dos clientes e usa outros critérios.

### O custo de hoje está menor do que o real

Sim, e é esperado. A coleta automática traz dados até o dia anterior, e os últimos três dias ainda podem ser ajustados pela Meta. Para um número de hoje, use *Coletar agora* e leia sabendo que ele é parcial.

### Não vejo o ícone de uso e custos na minha fila

O recurso existe para filas de WhatsApp Cloud API, nas modalidades Dev App e Tech Provider. Uma fila conectada por outro método não tem esse dado na Meta. Confira o tipo da fila na própria lista antes de procurar o botão.

### Posso desligar os insights depois de habilitar?

Não. A habilitação é definitiva e vale para a conta do WhatsApp Business inteira, não só para a fila. Ela também muda o comportamento do lado da Meta: passa a rastrear cliques nos links das mensagens e a usar dados anonimizados das conversas. Decida com essa informação na mão.

### A taxa de leitura de um template antigo caiu

Ela não cai — ela para de ser atualizada. A Meta atualiza leituras e cliques só até 7 dias após o envio. Número de campanha antiga é fotografia, não tendência.

### Por que a origem das mensagens não carrega?

Esse bloco é calculado mensagem a mensagem e é o mais pesado do relatório. Em período longo a tela desiste e pede um recorte menor; em falha de rede, mostra erro só nesse bloco. Os cartões e as outras tabelas continuam válidos.

### Os valores de referência mudam a fatura?

Não. Eles servem apenas para estimar, dentro da plataforma, o custo que a Meta não informou. A cobrança real é sempre da Meta, e a única fonte oficial é o Gerenciador do WhatsApp.

## 16. Checklist de leitura

- Confirmar o tipo da fila: só Cloud API tem esse relatório.
- Ler o aviso de conexão antes de qualquer número.
- Anotar o carimbo *Dados até* e o intervalo efetivo do período.
- Olhar o selo do custo: informado, parcial ou estimado.
- Conferir o aviso de mensagens pagas fora do custo antes de comparar com a fatura.
- Separar categoria (o que custou) de origem (de onde veio) — são perguntas diferentes.
- Não usar taxa de leitura de template com mais de 7 dias como desempenho atual.
- Fechar o mês com o mesmo recorte e o mesmo conjunto de filas, sempre com exportação anexada.

---

# Campanhas de Disparo Ativo (WhatsApp Cloud API)

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/campanhas.html*

**Resumo.** Como montar um disparo em massa por template aprovado, decidir quem recebe, em que ritmo e com qual liberação, e acompanhar o que aconteceu com cada mensagem até virar — ou não — oportunidade no CRM. O módulo ainda aparece marcado como BETA na tela.

## 1. O que é uma campanha aqui

Campanha é o envio ativo de uma mensagem de template, em massa, por uma fila de WhatsApp Cloud API. Você escolhe o template aprovado, monta a audiência com os destinatários e o valor de cada variável do corpo, e o sistema cria um registro de envio por linha — é esse registro que o disparador consome depois, no ritmo que você definir.

A campanha não é uma automação e não é uma URA. Automação e URA *reagem* a algo que chegou (mensagem, chamada, gatilho). Campanha *começa* a conversa: sai do sistema para uma lista de números que ainda não falaram com você. Quando o cliente responde, o atendimento nasce como qualquer outro e cai no destino que você indicou na etapa de respostas.

> **Três coisas definem uma campanha.** O template (o que vai ser dito, na forma aprovada pela Meta), a fila (por qual número e por qual canal o disparo sai) e a audiência (para quem). Tudo o mais — ritmo, agendamento, destino da resposta, opções de botão — é ajuste fino em cima desses três.

## 2. Quando usar

O uso certo é o que só o disparo ativo resolve. Se o cliente já está conversando com você naquele momento, o caminho é o atendimento, não a campanha.

| Cenário | O que o operador faz | O que o sistema faz |
|---|---|---|
| Aviso de utilidade para uma carteira / mudança de horário de atendimento, novo endereço da loja, janela de manutenção | Separa os números da carteira, escolhe um template de Utilidades e agenda o disparo para o início do dia seguinte. | Cria um registro por destinatário, respeita o horário agendado, abre atendimento para quem responder e conta entregas, leituras e falhas no painel. |
| Oferta segmentada / promoção de uma linha de produto para quem já comprou daquela linha | Monta a lista a partir do filtro do CRM, usa um template de Marketing com variáveis de nome e produto e limita o envio por hora para não travar a fila. | Distribui o disparo ao longo do dia, marca quem pediu para não receber marketing e liga as respostas a oportunidades do funil. |
| Retomada de base parada / clientes que não compram há três meses | Gera a audiência, deixa a campanha em Envio manual, confere a prévia do template e libera quando o time estiver pronto para atender as respostas. | Mantém tudo pendente até a liberação; nada sai antes disso. |
| Teste antes de valer para todos / template novo, texto revisado, oferta com botão | Escolhe Enviar teste agora e aguardar liberação e define o tamanho do lote de teste. | Dispara só as primeiras linhas da audiência e segura o restante até a aprovação. |

## 3. A tela de campanhas

A lista abre na rota `/base/config/campaignslist`. É uma grade simples, com busca e um único botão de criação: *Adicionar*. Cada linha é uma campanha — não um envio.

*Figura: A coluna *Funções* concentra as quatro ações de cada campanha, na ordem: liberar para envio, detalhes, estatísticas e apagar. O número em *Msgs* é o tamanho da audiência que virou registro de envio; *Teste* é o lote de teste configurado.*

| Coluna | O que mostra |
|---|---|
| ID | Identificador da campanha. É o número que você usa em qualquer chamada de API ou suporte. |
| Nome | O nome dado na criação. É o rótulo que aparece no painel de estatísticas e nos relatórios de CRM. |
| Tipo | Categoria da campanha — Marketing ou Utilidades. Precisa ser coerente com a categoria do template, porque é ela que define a cobrança da Meta. |
| Template | Template do WhatsApp Cloud API usado no disparo. Fica em branco quando o template de origem não está mais carregado na instância. |
| Fila | Fila de envio, normalmente uma fila de WhatsApp Cloud API. |
| Msgs | Quantidade de registros de envio gerados na criação. |
| Teste | Tamanho do lote de teste, quando a campanha foi criada com disparo de teste. |
| Estado | Situação do disparo: não enviada, teste enviado, enviada ou agendada. |
| Data | Data e hora de referência da campanha (o agendamento, quando existe). |
| Funções | Ações da linha — detalhadas abaixo. |

### Ações de cada campanha

| Ação | Símbolo | Para que serve |
|---|---|---|
| Liberar para envio | play | Solta os registros que estavam aguardando autorização para o disparador. Fica desabilitado quando a campanha já foi liberada — não é possível "liberar de novo". |
| Detalhes | lista | Abre a lista de destinatários linha a linha: número, situação do disparo, dado extra, mensagem de erro, se houve resposta, data da resposta e as oportunidades de CRM ligadas ao atendimento gerado. |
| Estatísticas | gráfico | Abre o painel agregado da campanha: funil de entrega, taxas e conversão em oportunidades. |
| Apagar campanha | xis | Exclui a campanha e, junto, todo o histórico de envios dela. É irreversível. |

## 4. O assistente de nova campanha

*Adicionar* abre um assistente de quatro etapas, com *Voltar* e *Avançar*. A ordem não é decorativa: cada etapa depende do que foi respondido antes — a lista de templates só habilita depois que você escolhe a fila, e a prévia do template acompanha o que você digita no caminho.

*Figura: A primeira etapa é a única obrigatória para liberar o *Avançar*: tipo, nome, fila e template. À direita, a prévia mostra como a mensagem deve chegar ao cliente — é referência visual, o layout final depende do aparelho.*

| Etapa | O que se define |
|---|---|
| 1. Início | Tipo da campanha (Marketing ou Utilidades), nome, fila de disparo e template. Opcionais: grupo de visualização (restringe quais agentes enxergam o atendimento gerado) e o comportamento quando o cliente já tem atendimento aberto no momento do envio. |
| 2. Audiência | O arquivo com os destinatários. O assistente oferece Baixar modelo — um CSV vazio no formato aceito — e o botão para carregar o arquivo preenchido. Gerar audiência converte as linhas em registros de envio. |
| 3. Respostas | O período em que uma mensagem recebida conta como resposta (padrão de 2 dias) e o destino do atendimento aberto por essa resposta (padrão: a fila). |
| 4. Liberação | Quando o disparo acontece — manual, teste, imediato ou agendado — e, opcionalmente, o limite de envios por hora. |

Duas caixas de texto do assistente merecem atenção porque explicam o resto do capítulo. Na etapa *Audiência*: *“Qualquer campo não preenchido nos dados importados será automaticamente preenchido com o valor padrão do campo do cadastro do template.”* Ou seja, variável ausente não gera mensagem quebrada — ela sai com o valor padrão definido no template. Na etapa *Liberação*, o limite por hora existe para *“não sobrecarregar a entrada de atendimentos da sua operação”*: um disparo de dez mil mensagens sem limite vira dez mil conversas de uma vez.

## 5. A audiência

A audiência é uma lista de linhas, uma por destinatário. O modelo CSV entregue pelo assistente já vem com as colunas na ordem que o sistema lê — e é essa ordem que vale, tanto no arquivo quanto na chamada de API:

| Posição | Conteúdo | Quando se aplica |
|---|---|---|
| [0] | Número do destinatário, com DDI e DDD | Sempre. É o único campo obrigatório da linha. |
| [1] | `extdata` — identificador livre (por exemplo, o id do contato no seu sistema) | Sempre. Pode ficar vazio, mas a coluna existe. |
| [2] | URL do arquivo de cabeçalho | Só quando o template tem cabeçalho de mídia (imagem, vídeo ou documento). |
| seguintes | Variáveis do corpo, na ordem em que aparecem no template | Sempre, começando em [2] quando não há cabeçalho de mídia e em [3] quando há. |

> **Linha sem destinatário válido é descartada, não corrigida.** Linha vazia, com espaço ou traço na primeira coluna, ou com texto que não é telefone nem identificador aceito pelo canal, não gera disparo. A criação informa quantas linhas foram aceitas e quantas foram ignoradas — confira essa contagem antes de liberar. O valor do número é preservado como veio: tanto faz enviar com `+55` quanto sem.

O `extdata` não é enfeite. Ele volta em cada registro de envio no *Detalhes*, é o que permite cruzar a resposta da campanha com a sua base (pedido, contrato, matrícula) sem depender do número de telefone, e é o campo que sobrevive quando o cliente troca de número.

### Quem não recebe

O cadastro do contato tem chaves próprias para bloquear campanhas de marketing e campanhas de utilidade. Elas existem separadas porque as duas coisas incomodam de formas diferentes: quem aceita um aviso de entrega pode não querer promoção. No painel de estatísticas, o bloco *Bloqueadas* — descrito na tela como *“Contato bloqueado para envio ativo”* — é justamente o contador de mensagens que não saíram por esse motivo.

## 6. Opções por botão do template

Template com botão não é só texto com variáveis: cada tipo de botão espera um dado diferente no momento do envio. Essas opções valem para a campanha inteira — todos os destinatários recebem o mesmo botão, com os mesmos valores.

| Botão no template | O que informar | Observação |
|---|---|---|
| FLOW | Token devolvido na resposta do fluxo e, se quiser, os dados iniciais da primeira tela | Sem opção informada, o envio usa o token padrão `unused`. |
| CATALOG | Código (SKU) do produto usado como miniatura | Um produto por botão. |
| MPM (vários produtos) | Seções com título e lista de SKUs | Obrigatório: até 10 seções e 30 produtos no total. Botão MPM sem seções é recusado. |
| COPY_CODE | Cupom a ser copiado | Em branco, vale o cupom já cadastrado no template. |
| QUICK_REPLY | Payload devolvido quando o cliente toca no botão | É esse payload que chega na automação que trata a resposta. |

Além dos botões, o mesmo bloco carrega a **validade da oferta por tempo limitado** (um carimbo de data e hora) — o recurso da Meta que mostra ao cliente até quando o preço vale. Um envio com três botões fica assim:

```
"templateOptions": {
  "buttons": [
    { "index": 0, "flowToken": "pedido-2026", "flowActionData": { "origem": "campanha" } },
    { "index": 1, "couponCode": "VOLTA10" },
    { "index": 2, "payload": "QUERO_FALAR" }
  ],
  "limitedTimeOffer": { "expirationTimeMs": 1790000000000 }
}
```

Cada item é identificado pela posição do botão no template — `index` zero é o primeiro botão. Botão que não precisa de dado pode ser omitido; o que não pode é o MPM ficar sem `sections`.

## 7. Respostas, destino e ritmo

Três ajustes decidem o que acontece *depois* do disparo. Todos ficam nas etapas 1, 3 e 4, e todos têm consequência operacional.

### Tempo de resposta

É a janela em que uma mensagem recebida é contada como resposta àquela campanha. O padrão é de 2 dias. Mensagem que chega fora da janela abre atendimento normalmente, mas não entra na taxa de resposta do painel. Janela curta demais subestima a campanha; longa demais mistura conversa antiga com disparo novo.

### Destino da resposta

Para onde vai o atendimento aberto quando o cliente responde. O padrão é a própria fila de envio. É aqui que a campanha conversa com o desenho da operação: disparo de cobrança pode ir para uma fila específica; disparo de oferta pode entrar numa URA antes de chegar ao time.

### Cliente com atendimento em andamento

Se o cliente já está em atendimento no momento em que a mensagem sairia, a campanha precisa escolher entre três caminhos: enviar mesmo assim (o padrão da tela), marcar como falha, ou manter na fila e enviar só depois que aquele atendimento encerrar. O terceiro é o mais conservador: não perde o disparo nem atropela a conversa em curso.

### Limite de envios por hora

Opcional, definido na criação. Funciona como teto em janela deslizante de 60 minutos: numa campanha com limite 200, saem no máximo 200 mensagens em qualquer janela de uma hora, e o resto segue no ritmo. Zero ou vazio significa sem limite. O valor é fixado na criação — para outro ritmo, é preciso criar outra campanha.

## 8. Liberação

A etapa 4 define *quando* os registros começam a ser consumidos. São quatro modos, e a diferença entre eles é grande o bastante para justificar atenção:

| Modo | O que acontece ao concluir | Uso típico |
|---|---|---|
| Envio manual (padrão) | Nada sai. Todos os registros ficam aguardando até a liberação pela ação Liberar para envio. | Campanha que será revisada por outra pessoa antes de sair. |
| Enviar teste agora e aguardar liberação | Sai apenas o lote de teste — as primeiras linhas da audiência, no tamanho que você informar. O restante fica pendente. | Validar o template e a variável com números reais antes de soltar a base. |
| Enviar agora | Todo o registro entra na fila de disparo imediatamente, respeitando o limite por hora. | Campanha já validada, com time pronto para atender. |
| Agendar envio | Só começa a partir da data e hora escolhidas. | Avisos que precisam sair em um horário comercial específico. |

> **Teste e envio imediato mandam mensagem de verdade.** As duas opções disparam na criação, sem passar pela liberação — o cliente recebe, e a mensagem é cobrada pela Meta. Em compensação, a campanha criada em *Envio manual* não gasta nada até alguém liberar. Esse é o motivo de o padrão ser o envio manual.

Pela API, o estado da campanha é um número, e ele não se confunde com a liberação dos registros:

| Estado | Significado |
|---|---|
| 0 | Não enviada — rascunho ou aguardando autorização |
| 1 | Teste enviado |
| 2 | Enviada (liberada) |
| 3 | Agendada |

> **Gravar estado 2 não libera nada.** Quem solta os registros pendentes é a ação de liberação (ou `campaigns_approve`, na API) — ela marca a campanha como enviada *e* muda os registros de aguardando para pronto. Editar o estado pela metade deixa a campanha "enviada" com tudo parado, que é o pior dos dois mundos.

## 9. Acompanhamento

O ícone de estatísticas abre um painel sobre a própria lista. Ele responde três perguntas em ordem: o disparo saiu, a mensagem foi lida, e alguém virou oportunidade.

*Figura: O topo identifica a campanha e traz o *Total de disparos*. O primeiro bloco é o funil de entrega; o segundo, a conversão no CRM. Quando ainda não há envio, o painel não desaparece: ele explica que os números aparecem a partir do primeiro despacho.*

### Funil de entrega

| Indicador | Descrição na tela | Como ler |
|---|---|---|
| Pendentes | Aguardando processamento ou retry | Ainda vão sair. Volume alto e parado indica limite por hora muito baixo, agendamento no futuro ou liberação não feita. |
| Falhas | Erros de envio definitivos | Não saem mais. A causa aparece linha a linha no Detalhes. |
| Rejeitadas | Negadas pelo provedor | A Meta recusou — template, categoria, variável ou política. |
| Bloqueadas | Contato bloqueado para envio ativo | O contato optou por não receber esse tipo de campanha. |
| Taxa de leitura | Lidas / Entregues | Qualidade do texto e do horário. Cai quando o template é genérico ou o disparo pega horário ruim. |
| Taxa de resposta | Respondidas / Entregues | Interesse real. É a taxa que conversa com a janela de resposta definida na etapa 3. |
| Taxa de problemas | Falhas + rejeições + bloqueios | Saúde técnica da lista. Acima de dois dígitos, pare e investigue antes da próxima campanha. |

### Conversão em oportunidades

O segundo bloco liga a campanha ao CRM: quantas oportunidades nasceram, quantas continuam abertas, quantas foram ganhas, perdidas, canceladas e congeladas, e quanto valem as ganhas — valor total e valor recorrente. As três taxas do topo são recortes diferentes do mesmo funil: *Conversão* (oportunidades sobre mensagens enviadas), *Sucesso* (ganhas sobre encerradas) e *Vitória global* (ganhas sobre criadas).

> **Leia a conversão junto com o volume.** Uma campanha de 300 mensagens com 10% de conversão vale mais que 3.000 mensagens com 0,5%. Comparar campanhas pela taxa, sem olhar o total, premia o disparo pequeno e esconde o caro.

### Detalhes linha a linha

O *Detalhes* é a auditoria da campanha. Para cada destinatário, mostra o número, a situação do disparo, o `extdata` informado, a mensagem de erro quando houver, se houve resposta e quando, e as oportunidades de CRM ligadas ao atendimento gerado. Em campanha grande, essa lista é volumosa — trate-a como conferência de exceção: filtre pelo que deu errado, não leia tudo.

## 10. Exemplo completo ponta a ponta

Uma campanha de utilidade avisando 120 clientes sobre mudança de horário, com liberação manual. O caminho é o mesmo da tela, só que por API — útil quando a audiência nasce de outro sistema.

1. **Separe os ingredientes.** O `id` do template aprovado e o `id` da fila de WhatsApp Cloud API. Ambos podem ser listados sem tocar em nada:
  ```
  campaigns_list { "limit": 20 }
  queues_list
  # templates do WhatsApp Cloud: use a listagem de templates da instância
  ```
2. **Monte a audiência.** Cada linha é uma pessoa. Este template de utilidade tem duas variáveis no corpo (nome e data), sem cabeçalho de mídia — então as variáveis começam na posição [2]:
  ```
  importData = [
    ["5511999990001", "pedido-8841", "Ana", "12/12"],
    ["5511999990002", "pedido-8842", "Bruno", "12/12"],
    ["5511999990003", "",            "Carla", "12/12"]
  ]
  ```
3. **Crie a campanha em modo seguro.** `sendpolicy` 0 deixa tudo pendente; nada é enviado na criação. A resposta traz o `id` da campanha e a contagem de linhas aceitas e ignoradas. Linha com número inválido não entra — e não trava as outras.
  ```
  campaigns_create {
    "name": "Aviso de horário — dezembro",
    "description": "Mudança de horário do atendimento a partir de 12/12",
    "templateid": 42,
    "queueid": 17,
    "type": 2,
    "sendpolicy": 0,
    "replytime": 172800,
    "actionwhenopen": 2,
    "hourlylimit": 60,
    "notbefore": "2026-12-11T09:00:00-03:00",
    "importData": importData
  }
  ```
4. **Confira antes de liberar.** Leia o registro criado e a audiência gerada: Aqui você vê se o template, a fila e o agendamento ficaram como esperado, e se alguma variável saiu vazia.
  ```
  campaigns_get { "id": 1201 }
  campaigns_get_messages { "id": 1201 }
  ```
5. **Libere.** A liberação é o único passo que realmente dispara: A partir daí o disparador consome os registros respeitando `notbefore` e o limite de 60 por hora.
  ```
  campaigns_approve { "id": 1201, "confirm": true }
  ```
6. **Acompanhe.** O agregado para o painel e a lista para a auditoria: O agregado devolve o funil (total, pendentes, enviadas, entregues, lidas, falhas, rejeitadas, bloqueadas, respondidas) e os números de CRM. A lista devolve o erro de cada linha que falhou.
  ```
  campaigns_get_stats { "id": 1201 }
  campaigns_get_messages { "id": 1201 }
  ```

> **Ordem que evita susto:** criar em manual, conferir, liberar, acompanhar. Quem inverte — cria já disparando e confere depois — descobre o erro de variável com a base inteira já impactada.

## 11. Armadilhas

- **Template precisa existir e estar carregado.** A criação valida o template; template apagado localmente (mas ainda aprovado na Meta) deixa a campanha sem referência e a coluna *Template* vazia na lista.
- **Categoria da campanha e do template andam juntas.** Marketing com template de utilidade (ou o contrário) é o caminho mais curto para rejeição — e a cobrança é diferente.
- **A audiência não muda depois de criada.** A edição da campanha mexe em metadados (nome, descrição, categoria, agendamento, destino); os registros de envio já gerados ficam como estão. Para outra lista, outra campanha.
- **O limite por hora nasce fixo.** Não é editável depois. Errou o ritmo, recrie.
- **Apagar a campanha apaga o histórico.** Os registros de envio somem junto, inclusive os erros. Se a prestação de contas importa, exporte antes.
- **Liberar duas vezes não existe.** A ação fica desabilitada quando a campanha já saiu; insistir pela API não reenvia nada — e é bom que não.
- **Teste consome mensagem real.** Lote de teste é disparo de verdade, com cobrança e com cliente do outro lado.
- **Botão MPM sem seções é recusado.** Não é erro de digitação: a Meta exige a lista de produtos do botão de vários itens.

## 12. Checklist

- Template aprovado, categoria coerente com o tipo da campanha.
- Fila de envio correta — é ela que define o número que o cliente vê.
- Audiência conferida: contagem de aceitas e ignoradas antes de liberar.
- Variáveis do corpo na ordem certa; `extdata` preenchido quando você precisa cruzar a resposta com a sua base.
- Opções de botão definidas (FLOW, CATALOG/MPM, COPY_CODE, QUICK_REPLY) e válvula da oferta, se houver.
- Janela de resposta e destino do atendimento combinando com o time que vai atender.
- Limite por hora definido para não afogar a fila.
- Campanha criada em manual, liberada só depois da conferência.
- Painel de estatísticas aberto no dia seguinte: pendentes, falhas, rejeitadas, bloqueadas e taxa de resposta.

## Perguntas frequentes

### Posso editar a campanha depois de criada?

Os metadados sim: nome, descrição, categoria, agendamento, janela de resposta e destino. A lista de destinatários não — ela é gerada na criação e não é recalculada. Se a audiência mudou, crie outra campanha.

### A campanha está como "Enviada", mas nada saiu. Por quê?

Provavelmente o estado foi alterado sem a ação de liberação. Marcar a campanha como enviada não solta os registros pendentes; quem faz isso é *Liberar para envio* (ou `campaigns_approve`). Confira também se o agendamento já venceu e se o limite por hora não está baixo demais.

### Apagar uma campanha já enviada afeta os atendimentos gerados?

Os atendimentos e as mensagens já trocadas continuam existindo no histórico; o que desaparece é o histórico de *envios* da campanha — os registros de disparo, seus erros e as contagens do painel. Por isso a exclusão é irreversível e exige confirmação.

### O disparo respeita quem pediu para não receber?

Sim. O cadastro do contato tem bloqueios separados para campanhas de marketing e de utilidade, e a mensagem que não sai por esse motivo é contada no bloco *Bloqueadas* do painel. Bloqueio de marketing não impede, por si, um aviso de utilidade — são permissões distintas.

### Qual a diferença entre "Enviar teste" e "Enviar agora"?

O teste dispara só as primeiras linhas da audiência, no tamanho que você definir, e deixa o resto pendente de liberação. O envio imediato coloca todo o registro na fila. Os dois mandam mensagem real na criação; o manual não manda nada até ser liberado.

---

# WebChat V2: identidade do visitante

*Fonte: https://ivannhabilis.github.io/manual_atenderbem/webchat-identidade.html*

**Resumo.** O identificador do visitante é público por natureza. Esta é a camada que impede alguém de usar o identificador de outra pessoa para abrir o atendimento e o histórico dela.

## 1. O problema, em uma frase

O widget guarda no navegador um `clientId` — o identificador daquele visitante. Quando o site **fixa** esse identificador (por exemplo, com o e-mail, o telefone, o documento ou o código do usuário logado), qualquer pessoa que descubra o valor pode tentar se passar pelo cliente. E identificadores derivados de dado do cliente são adivinháveis: telefone, e-mail e documento são fáceis de obter.

A defesa não é esconder o identificador: é exigir **prova de posse** antes de entregar a sessão que já tem atendimento ou histórico.

## 2. As duas provas aceitas

| Prova | Quem produz | Cobre | Validade |
|---|---|---|---|
| Token de sessão | O servidor da plataforma entrega a cada conexão; o widget com suporte guarda e reapresenta | O mesmo navegador, sem nenhum trabalho no site | 180 dias, renovado a cada conexão |
| Assinatura do clientId | O servidor do site, com a chave da fila | Outro dispositivo ou navegador, que ainda não tem token | Enquanto a chave for aceita — a assinatura não expira |

*Figura: O par `identify(clientId, assinatura)` é gerado no servidor do site e vai pronto na página. A chave nunca chega ao navegador.*

## 3. Gerar e guardar a chave

1. **Gere a chave** com `webchat_identity_rotate_secret {queueId}` — 64 caracteres hexadecimais, devolvidos **uma única vez**. Não existe forma de lê-la depois.
2. **Guarde no servidor do site**: variável de ambiente ou cofre de segredos. Nunca no HTML, nunca no JavaScript da página, nunca em repositório de front-end — quem lê a página leria a chave.
3. **Rotacione sem quebrar**: ao gerar uma chave nova, a anterior passa a “anterior” e continua aceita. Atualize o servidor, acompanhe `stats.signatureKeys.previous` parar de crescer e só então descarte com `webchat_identity_drop_previous_secret` (exige `confirm: true` ).
4. **Só duas valem ao mesmo tempo.** Gerar outra chave enquanto existe uma anterior guardada descarta a anterior na hora — nesse caso a ferramenta exige `confirm: true`.

## 4. Assinar corretamente

Três detalhes decidem se a assinatura vale:

- **Algoritmo:** HMAC-SHA256 em hexadecimal minúsculo. O prefixo opcional `sha256=` é aceito.
- **Chave:** o *texto* da chave exatamente como entregue, em bytes UTF-8. Não decodifique o hexadecimal — se você transformar os 64 caracteres em 32 bytes, a assinatura nunca casa.
- **Mensagem:** o `clientId` exato que a página vai fixar — mesma caixa, mesmos caracteres, sem espaços sobrando.

```
// Node.js
const { createHmac } = require("crypto");
const assinatura = createHmac("sha256", CHAVE).update(clientId, "utf8").digest("hex");

// PHP
$assinatura = hash_hmac("sha256", $clientId, $chave);

# Python
import hmac, hashlib
assinatura = hmac.new(chave.encode("utf-8"), client_id.encode("utf-8"), hashlib.sha256).hexdigest();

// C#
var assinatura = Convert.ToHexString(
    new HMACSHA256(Encoding.UTF8.GetBytes(chave)).ComputeHash(Encoding.UTF8.GetBytes(clientId))
).ToLowerInvariant();

// Java
Mac m = Mac.getInstance("HmacSHA256");
m.init(new SecretKeySpec(chave.getBytes(StandardCharsets.UTF_8), "HmacSHA256"));
String assinatura = HexFormat.of().formatHex(m.doFinal(clientId.getBytes(StandardCharsets.UTF_8)));
```

## 5. Entregar ao widget

O servidor do site gera a página já com o par pronto. O detalhe que costuma quebrar a integração: o embed carrega o widget de forma assíncrona, então `window.omniChat` ainda não existe quando o script da página roda. Espere o carregador:

```
<script>
(function boot() {
  if (!window.omniChat) return setTimeout(boot, 50);
  window.omniChat.identify("<clientId>", "<assinatura>");
})();
</script>
```

- `identify` pode ser chamado antes ou depois de a configuração do widget carregar — se for antes, é aplicado quando ela chega.
- As propriedades `window.omniChat.clientId` e `window.omniChat.clientIdSignature` só valem **depois** do evento `configLoaded`; antes, são ignoradas sem erro. Prefira `identify`.
- A assinatura vale para **aquele** `clientId`. Trocar o identificador exige assinar de novo.
- Exige widget com suporte à identidade ( `identityVersion 1` ) e servidor atualizado antes de o widget novo ser publicado.

## 6. Modo estrito

Sem prova, a plataforma já não entrega sessão limpa para um identificador que tem histórico — mas ainda restam frestas: um identificador em formato UUID, sem assinatura, pode ser reservado por quem o usar primeiro. O modo estrito fecha isso.

| Situação | Modo compatível (padrão) | Modo estrito |
|---|---|---|
| UUID sem assinatura, sem histórico | Mantido | Identidade nova |
| Identificador que não é UUID, sem assinatura | Identidade nova a cada conexão | Identidade nova, sempre |
| Identidade com atendimento ou histórico, sem prova | Identidade nova | Identidade nova |
| Sessão antiga sem prova, no momento em que o estrito é ligado | — | Identidade nova, uma única vez |

- Liga e desliga por fila com `webchat_identity_set_strict {queueId, strict}` — vale na hora, sem reinício. Quando a instância inteira está em modo estrito, todas as filas de WebChat seguem o modo, independentemente do valor da fila.
- O campo equivalente na fila é `webchatIdentityStrict` (visível em `queues_get` / `queues_update` ).
- **Ligue só depois** de gerar a chave e de o site assinar. Ligar antes transforma cada visitante em visitante novo — o histórico some para ele (e continua no painel).

## 7. Como decidir com os contadores

`webchat_identity_get` devolve, por fila de WebChat V2, o modo da instância, o modo da fila, o efetivo, se existem chaves (atual, anterior, do operador) e contadores desde o último reinício. É com eles — não com achismo — que se decide ligar o estrito.

```
{
  "instanceMode": "compat",
  "queues": [
    {
      "queueId": 123,
      "queueStrict": 0,
      "effectiveStrict": false,
      "hasSecret": true,
      "hasPreviousSecret": false,
      "activeField": "",
      "stats": {
        "total": 412,
        "capable": 386,
        "reasons": {"compat-unproven-state": 12, "signature-invalid": 0, "signature": 141},
        "capableReasons": {"signature": 141, "token": 233}
      }
    }
  ]
}
```

- **Critério de prontidão:** `capable` próximo de `total` (o widget com suporte já está publicado) e, nas filas em que o site fixa o identificador, `reasons.signature` maior que zero com `signature-invalid` em zero.
- `compat-unproven-state` e `token-unclean` **não** convergem para zero e não servem de critério: eles medem o custo de ligar o estrito, uma vez. Servem para dimensionar o impacto.
- Motivos possíveis: `token`, `token-unclean`, `signature`, `signature-invalid`, `migration`, `compat-unproven` (fila V1 ou widget antigo), `compat-unproven-state`, `compat-unproven-stateless`, `strict-stateless`, `strict-new-identity`, `strict-token-unclean` e `strict-unsigned-id` (identificador que não é UUID, trocado pelo estrito).
- Os contadores são em memória, desde o último reinício — zere a expectativa depois de qualquer manutenção.

## 8. Ativo por campo do contato

Quando um atendimento ativo é aberto informando só o contato (pelo painel ou pela abertura ativa por API), o identificador do visitante pode ser um campo do contato. É o que a chave `webchatActiveField` da fila decide:

| Valor | Identificador usado | Observação |
|---|---|---|
| `""` (padrão) | Automático: ligações já gravadas e o UUID do contato | Comportamento histórico, sem mudança |
| `number` / telefone | Telefone do contato | Adivinhável |
| E-mail | E-mail do contato | Adivinhável |
| Documento | CPF/CNPJ do contato | Adivinhável |
| Código externo / campo personalizado | O valor gravado no contato | Adivinhável |

> **Campo adivinhável só com o estrito ligado e o site assinando.** Sem a assinatura, no modo estrito, nem o próprio cliente entra no atendimento ativo apontado para telefone, e-mail ou documento. O UUID do contato é o único campo que não se adivinha.

## 9. Vínculos de visitante do contato

Cada navegador reconhecido como o contato numa fila de WebChat V2 é uma ligação registrada — e ligação feita por engano precisa de saída.

- `contacts_webchat_ids_list {id}` lista até 200 ligações do contato, mais recentes primeiro, com fila, `clientId`, origem (associação no painel, abertura ativa, integração) e datas.
- `contacts_webchat_ids_remove {id, linkId}` desfaz **uma** ligação: o navegador deixa de ser reconhecido como o contato naquela fila e os atendimentos **encerrados** daquele identificador somem do histórico do visitante — o atendimento continua existindo no contato. Atendimento aberto no momento não é afetado.
- “Invalidar sessões de WebChat” no contato **não** revoga o token de um identificador fixado pelo site.

## 10. Limites e o que não se resolve aqui

- A assinatura não expira: vale enquanto a chave for aceita. Se a chave vazar, gere outra e descarte a anterior.
- O token de sessão vale 180 dias por padrão e é renovado a cada conexão.
- Um identificador que não é UUID, sem assinatura, nunca recebe sessão limpa — nem quem o usar antes do cliente.
- O modo da instância ( `instanceMode` ) e as chaves do operador ( `hasConfSecret` ) são configuração de servidor, fora do alcance das ferramentas de integração: quem administra a instância define.
- WebChat V1 não participa desse mecanismo — as filas aparecem como `compat-unproven` no diagnóstico.

---
