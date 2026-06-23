# Audit with LLM

Auditoria de fidelidade de chunks usando LLM e documentos de contexto.

## Estrutura

```
audit_with_llm/
├── audit.py                              # CLI principal
├── src/auditor/
│   ├── __init__.py
│   ├── config.py                         # Configuracao
│   ├── logger.py                         # Sistema de logging
│   ├── pipeline.py                       # Pipeline de auditoria
│   ├── models/
│   │   ├── claim.py
│   │   ├── verification_result.py
│   │   └── audit_error.py                # Modelo de erro
│   ├── core/
│   │   ├── verifier.py                   # Verificacao LLM
│   │   └── scorer.py                     # Calculo de score
│   └── services/
│       └── llm_service.py                # Servico LLM
├── data/
│   ├── chunks/                           # Arquivos JSON de chunks (6 arquivos)
│   └── documentos/                       # Diretorios com arquivos .md
│       ├── ChatGPT-direito/              # 57 arquivos (result_000.md a result_056.md)
│       └── ChatGPT-multilingues/         # 83 arquivos (result_000.md a result_082.md)
├── results/                              # Saida gerada pelo CLI
├── requirements.txt
├── .env.example
└── README.md
```

## Instalacao

```bash
cd audit_with_llm
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Configuracao

Copie o `.env.example` para `.env` e configure as variaveis:

```bash
cp .env.example .env
```

Variaveis disponiveis:

| Variavel | Descricao | Default |
|----------|-----------|---------|
| `OPENAI_API_KEY` | Chave da API OpenAI | (obrigatoria para provider openai) |
| `LLM_PROVIDER` | Provedor LLM (`openai` ou `ollama`) | `openai` |
| `LLM_MODEL` | Modelo LLM a utilizar | `google/gemma-4-e4b` |
| `LLM_BASE_URL` | URL base da API (para provedores locais) | (vazio) |
| `LLM_VERBOSE` | Ativar logs detalhados | `false` |
| `LLM_MAX_RETRIES` | Numero maximo de tentativas por chunk | `3` |
| `LLM_RETRY_DELAY` | Delay base entre retries (segundos) | `2.0` |

## Uso

```bash
python audit.py \
  --chunks ./data/chunks/ChatGPT-Desafios_e_avanços_em_LLMs_multilíngues.json \
  --documents ./data/documentos/ChatGPT-multilingues/
```

### Argumentos

| Argumento | Obrigatorio | Descricao | Default |
|-----------|-------------|-----------|---------|
| `--chunks` | Sim | Caminho para o arquivo JSON de chunks | - |
| `--documents` | Sim | Diretorio contendo os arquivos .md de contexto | - |
| `--output-dir` | Nao | Diretorio de saida para resultados | `./results` |
| `--verbose` | Nao | Ativar logs detalhados de cada requisicao | `false` |
| `--retry` | Nao | Reprocessar apenas chunks com erro de execucao anterior | `false` |
| `--max-retries` | Nao | Numero maximo de tentativas por chunk | `3` |

### Formato do chunks.json

```json
[
  {
    "text": "texto do chunk",
    "references": ["[1]", "[2]"]
  }
]
```

### Formato dos documentos

O diretorio de documentos deve conter arquivos `.md`. A quantidade de arquivos deve ser exatamente igual a quantidade de chunks no JSON (correspondencia posicional).

### Pares disponiveis

| Chunks | Documentos | Qtd |
|--------|------------|-----|
| `ChatGPT-Desafios_e_avanços_em_LLMs_multilíngues.json` | `ChatGPT-multilingues/` | 83 |
| `ChatGPT-Direito_e_Tecnologia_Regulação_e_IA.json` | `ChatGPT-direito/` | 57 |

### Exemplos de execucao

```bash
# Auditoria ChatGPT - LLMs multilingues
python audit.py \
  --chunks ./data/chunks/ChatGPT-Desafios_e_avanços_em_LLMs_multilíngues.json \
  --documents ./data/documentos/ChatGPT-multilingues/

# Com logs detalhados
python audit.py \
  --chunks ./data/chunks/ChatGPT-Desafios_e_avanços_em_LLMs_multilíngues.json \
  --documents ./data/documentos/ChatGPT-multilingues/ \
  --verbose

# Com retry de erros de uma execucao anterior
python audit.py \
  --chunks ./data/chunks/ChatGPT-Desafios_e_avanços_em_LLMs_multilíngues.json \
  --documents ./data/documentos/ChatGPT-multilingues/ \
  --retry

# Com max-retries customizado
python audit.py \
  --chunks ./data/chunks/ChatGPT-Desafios_e_avanços_em_LLMs_multilíngues.json \
  --documents ./data/documentos/ChatGPT-multilingues/ \
  --max-retries 5
```

## Saida

O resultado e salvo em `results/audit_<nome_do_chunks>_<timestamp>.json`:

```json
{
  "chunks_file": "data/chunks/ChatGPT-Desafios_e_avanços_em_LLMs_multilíngues.json",
  "documents_dir": "data/documentos/ChatGPT-multilingues/",
  "total_chunks": 83,
  "timestamp": "2026-06-22T14:30:00.000",
  "results": [
    {
      "chunk_index": 0,
      "chunk_text": "texto do chunk...",
      "references": ["[1]"],
      "doc_path": "data/documentos/ChatGPT-multilingues/result_000.md",
      "label": "SUPPORTED",
      "justification": "explicacao...",
      "score": 1.0,
      "error": null,
      "timestamp": "2026-06-22T14:30:01.000"
    },
    {
      "chunk_index": 3,
      "chunk_text": "outro chunk...",
      "references": ["[4]"],
      "doc_path": "data/documentos/ChatGPT-multilingues/result_003.md",
      "label": "ERROR",
      "justification": "",
      "score": -1.0,
      "error": {
        "error_type": "TimeoutError",
        "error_message": "Connection timed out"
      },
      "timestamp": "2026-06-22T14:31:05.000"
    }
  ],
  "errors": [
    {
      "chunk_index": 3,
      "chunk_text": "outro chunk...",
      "doc_path": "data/documentos/ChatGPT-multilingues/result_003.md",
      "error_type": "TimeoutError",
      "error_message": "Connection timed out",
      "timestamp": "2026-06-22T14:31:05.000"
    }
  ],
  "summary": {
    "total_supported": 70,
    "total_unsupported": 10,
    "total_contradicted": 3,
    "total_errors": 2,
    "overall_score": 0.85
  }
}
```

### Salvamento incremental

O register.json e atualizado a cada chunk processado, garantindo que resultados parciais nao sejam perdidos em caso de interrupcao.

### Barra de progresso

Durante a execucao, uma barra de progresso e exibida com estatisticas em tempo real:

```
Auditing:  45%|████████████████             | 37/83 [01:23<01:42, chunk/s]
  S=30, U=5, C=1, E=1
```

| Stat | Significado |
|------|-------------|
| `S` | Supported (suportados) |
| `U` | Unsupported (nao suportados) |
| `C` | Contradicted (contraditorios) |
| `E` | Errors (erros) |

No modo retry a bara mostra o mesmo formato:

```
Retrying:  60%|██████████████               | 3/5 [00:45<00:30, chunk/s]
  S=2, U=0, C=0, E=1
```

### Retry

Quando um chunk falha (timeout, erro de rede, erro de parsing), o sistema:

1. Registra o erro no campo `error` do result e na lista `errors`
2. Aguarda um delay com backoff exponencial (`delay * 2^attempt`)
3. Tenta novamente ate o maximo de `--max-retries` tentativas

Para reprocessar apenas os chunks que falharam:

```bash
python audit.py \
  --chunks ./data/chunks/arquivo.json \
  --documents ./data/documentos/diretorio/ \
  --retry
```

O sistema le o ultimo register do diretorio de saida e reprocessa apenas os chunks com erro.
