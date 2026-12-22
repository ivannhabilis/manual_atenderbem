# Conectar o Manual Omnichannel ao ChatGPT / Codex

Guia curto para disponibilizar o manual como base de conhecimento de um assistant.

> Arquivo manual (não é gerado pelo `tools/build_llms.py`). Os arquivos ao lado —
> `llm/01-operacao.md` … `llm/09-base-de-conhecimento.md`, `llms.txt` e
> `llms-full.txt` — é que são gerados pelo script; para atualizá-los depois de
> editar o manual, rode `python3 tools/build_llms.py`.

## 1. O que existe para anexar

| Arquivo | Tamanho | Para que serve |
|---|---|---|
| `llm/01-operacao.md` … `llm/09-base-de-conhecimento.md` | 66 KB a 2,6 MB | O manual em 9 partes, uma por tema do menu. É o formato recomendado para anexar: a busca fica mais precisa e cada resposta cai num arquivo curto. |
| `llms-full.txt` | 4,5 MB | Os 79 capítulos num arquivo só — para quando o limite for "um arquivo" ou para varrer com `grep`. |
| `llms.txt` | 21 KB | Índice: cada tema e cada capítulo com link para a página publicada. Bom de anexar junto, e é o que se aponta quando o ChatGPT tem navegação. |
| `AGENTS.md` | 15 KB | Guia do repositório para agentes (Codex lê automaticamente). Também serve de instrução para o ChatGPT. |

Tamanho total do texto: ~4,4 milhões de caracteres (≈1,1 milhão de tokens).

## 2. Caminho A — Projeto do ChatGPT (recomendado)

1. ChatGPT → **Novos projetos** → nome `Manual AtenderBem`.
2. Em **Instruções do projeto**, cole o bloco do item 5 abaixo.
3. **Adicionar arquivos**: os 9 arquivos de `llm/` + `llms.txt`
   (se o plano limitar a quantidade, use `llms-full.txt` sozinho).
4. Faça uma pergunta de teste (item 7).

## 3. Caminho B — GPT personalizado

1. ChatGPT → **Explorar GPTs** → **Criar** → aba **Configurar**.
2. **Instruções**: cole o bloco do item 5.
3. **Conhecimento**: suba os mesmos arquivos do Caminho A.
4. Não precisa de Code Interpreter; **Navegação** é opcional (permite abrir as
   páginas HTML para ver as capturas de tela).
5. Limites que importam: até 20 arquivos por GPT; o campo Instruções aceita
   8.000 caracteres; o total de conhecimento suportado cobre com folga os
   1,1 milhão de tokens do manual.

## 4. Caminho C — Codex / agente de código no repositório

O `AGENTS.md` na raiz é lido automaticamente por Codex (CLI, IDE e nuvem),
Claude Code e afins. Nada mais é necessário além de apontar o repositório:

```bash
git clone https://github.com/ivannhabilis/manual_atenderbem.git
cd manual_atenderbem
codex "onde configuro o limite de mensagens por hora de uma campanha?"
```

Para responder rápido sem abrir o HTML: `grep -n -i "termo" llms-full.txt`.

## 5. Instruções para colar no ChatGPT (Projeto ou GPT)

```text
Você é o assistente técnico do AtenderBem (plataforma de atendimento omnichannel da Habilis). Responde em português do Brasil, direto e técnico, sem introdução e sem repetir a pergunta.

FONTE: o Manual Omnichannel anexado (arquivos do diretório llm/ ou llms-full.txt). Cada título de nível 1 (#) é um capítulo do manual; os títulos ## e ### são as seções. Cada capítulo corresponde a uma página do manual publicado.

COMO RESPONDER
1. Procure primeiro no manual, usando o rótulo que a plataforma usa na tela (ex.: "Fila", "Atendimento", "Cliente insatisfeito", "TMA", "URA", "Tronco", "Oportunidade") e sinônimos. Leia a seção inteira: limites e exceções ficam em tabelas e em blocos de observação/dica.
2. Responda na ordem útil para quem opera: o que é → onde fica na tela (caminho de menu) → o que preencher ou ajustar → limites, efeitos e pontos de atenção.
3. Cite a fonte no fim: "Fonte: <capítulo> › <seção>".
4. Se o manual não cobrir o assunto, diga isso em uma linha e pare. Não invente comportamento, campo, limite, valor, código de erro nem caminho de menu.
5. O manual cobre a plataforma até a versão 14.4. Se a pergunta citar algo mais novo, avise que o manual pode estar desatualizado nesse ponto.
6. Se a pergunta for "como eu respondo isso ao cliente", entregue primeiro um texto pronto para copiar, sem jargão interno, e só depois o detalhamento técnico.
7. Não solicite nem reproduza credenciais, chaves de API, tokens ou dados de clientes reais.
8. Quando dois indicadores do produto mostrarem números diferentes, confira "Dashboard e Indicadores" seções 9 e 10 antes de falar em erro: as bases de contagem são diferentes de propósito.
```

## 6. Caminho D — sem anexar arquivo (só com navegação ligada)

Com a navegação habilitada, dá para usar o manual publicado direto pela URL.
Prompt de abertura:

```text
Leia https://ivannhabilis.github.io/manual_atenderbem/llms.txt e use o Manual
Omnichannel como fonte para responder. Quando precisar do texto completo de um
tema, carregue o arquivo indicado na seção correspondente.
```

O texto integral está em
<https://ivannhabilis.github.io/manual_atenderbem/llms-full.txt> e as páginas
originais (com capturas de tela) em
<https://ivannhabilis.github.io/manual_atenderbem/>.

## 7. Teste rápido (confirma que a base foi carregada)

| Pergunta | Deve responder citando |
|---|---|
| "Por que os números do Dashboard não batem com o Histórico de Chats?" | Dashboard e Indicadores › Como conciliar Dashboard, Agentes e Histórico |
| "O que é a sinalização de cliente insatisfeito e onde ela aparece?" | Inteligência Artificial: IA Básica e IA Avançada › IA Básica: recursos por fila |
| "Qual a diferença entre o texto do fluxo e o arquivo .ivr?" | Fluxo, lógica e gatilhos › Do texto ao arquivo .ivr |
| "Onde fica a telefonia simplificada (SimplePBX) na tela?" | SimplePBX (Telefonia Simplificada) — trilha de configuração |

Se as respostas vierem sem citar capítulo ou inventarem menus, as instruções não
foram aplicadas — refaça o passo 2.

## 8. Manter atualizado

Toda vez que o manual muda:

```bash
cd /home/hermes/manual-omnichannel
python3 tools/build_nav.py
python3 tools/build_llms.py
./git-push.sh "docs(<tema>): <resumo>"
```

Depois do push, reenvie os arquivos de `llm/` (ou `llms-full.txt`) no Projeto/GPT,
ou apenas aguarde se estiver usando o Caminho D (a URL já serve a versão nova).
