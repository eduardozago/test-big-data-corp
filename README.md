# Test - Batch Processing Team

Programa que lê um arquivo JSONL de clubes de futebol (com jogadores
aninhados) e gera dois arquivos CSV: `clubs.csv` (1 linha por clube) e `players.csv`
(1 linha por jogador), aplicando filtro de campeonato, formatação de datas e as demais
regras de negócio descritas no enunciado.

## Como rodar

Requer Python 3.10+. Sem dependências externas, apenas a biblioteca padrão.

```bash
python run.py caminho/para/sample_clubes.jsonl
```

Por padrão os arquivos são gravados em `output/clubs.csv` e `output/players.csv`.
Para escolher outro diretório de saída:

```bash
python run.py caminho/para/sample_clubes.jsonl --output-dir outro/diretorio
```

Ao final, o programa imprime um resumo (linhas lidas, clubes gravados, jogadores
gravados, linhas descartadas por JSON inválido).

## Rodando os testes

Os testes usam `pytest`, que não é dependência do programa em si (só de
desenvolvimento):

```bash
pip install pytest
pytest
```

A suíte cobre `rules.py`, `transform.py`, `reader.py`, o pipeline completo e o
CLI de ponta a ponta (via subprocess) — incluindo casos de borda como aspas e
quebra de linha combinadas no mesmo campo, filtro de campeonato com
acentuação, e registros com todos os campos opcionais ausentes.

**Transparência sobre uso de IA:** essa suíte de testes, a validação de
consistência do código contra o enunciado (nomes/ordem exatos das colunas,
regras de robustez, formato RFC 4180) e a correção do filtro de campeonato
para aceitar `"Série A"`/`"Série B"` com acento foram feitas com apoio do
Claude (Claude Code) como assistente de IA, revisando a implementação já
escrita e apontando lacunas de cobertura e um bug real (o filtro de
campeonato não normalizava acentos). O histórico da conversa usada no
desenvolvimento acompanha esta entrega em `resumo_conversa_ia.pdf`.

## Abordagem

O processamento é uma cadeia de streaming: leitura → parse → validação/transformação
→ escrita, registro por registro, sem carregar o arquivo inteiro em memória. Isso é o
que permite o programa lidar com bases de milhões de linhas sem crescer memória
proporcionalmente ao tamanho do arquivo — tanto a leitura (`reader.py`, um generator)
quanto a escrita (`writer.py`, com os dois arquivos CSV abertos do início ao fim) são
incrementais.

Cada etapa vive em seu próprio módulo, com responsabilidade única:

| Módulo | Responsabilidade |
|---|---|
| `models.py` | Estrutura e nomes/ordem exatos das colunas de saída (fonte única da verdade) |
| `reader.py` | Lê o JSONL linha a linha (streaming) |
| `parser.py` | Faz o `json.loads` de cada linha, isolando erros de parsing |
| `rules.py` | Regras de negócio puras (data, cores, filtro de campeonato) — testáveis isoladamente |
| `transform.py` | Combina dado bruto + regras para montar `Club`/`Player` |
| `writer.py` | Escreve os CSVs em streaming, com escaping RFC 4180 (via `csv` da stdlib) |
| `pipeline.py` | Orquestra as etapas e acumula estatísticas |
| `run.py` | Entrypoint de linha de comando |

### Robustez a dados imperfeitos

O programa nunca aborta por causa de um registro problemático:

- Linha que não é JSON válido → descartada, com aviso de log; processamento segue.
- Clube sem `club_id`, ou cujo campeonato não é Série A/B → não entra em nenhum CSV.
- Jogador sem `player_id`, ou `players` que não é uma lista → jogador (ou lista)
  ignorado, sem afetar o clube.
- Datas fora do formato `yyyy-MM-dd` ou inválidas → campo fica vazio, linha continua.
- Campos ausentes ou nulos → campo vazio no CSV.

### Decisões de formatação

- **Cores**: lista unida com `|`; ausente, nula ou não-lista vira campo vazio.
- **CSV**: escrito com o módulo `csv` da stdlib, que já implementa RFC 4180
  corretamente (aspas em campos com vírgula/aspas/quebra de linha).
- **Campeonato**: filtro por `SERIE A` / `SERIE B`, normalizado por trim +
  uppercase + remoção de acentos antes da comparação (então `"Série A"`,
  `"serie a"` e `"SERIE A"` são todos aceitos).