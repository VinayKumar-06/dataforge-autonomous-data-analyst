# DataForge

Explore a CSV or SQLite database before connecting an AI provider. Profile your data locally, then inspect the read-only SQL behind a chart or answer.

[![Python 3.10+](https://img.shields.io/badge/Python_3.10%2B-0d9488?style=flat-square)](#requirements) [![Streamlit](https://img.shields.io/badge/Streamlit-1e293b?style=flat-square)](https://github.com/VinayKumar-06/dataforge-autonomous-data-analyst) [![MIT license](https://img.shields.io/badge/license-MIT-166534?style=flat-square)](LICENSE)

![CSV or SQLite to DuckDB profile to Charts and tables](docs/workflow.svg)

### Check the sample without an API key

1. [Install DataForge](#installation), then run `streamlit run app.py`.
2. Upload [sample_sales.csv](examples/sample_sales.csv) and open **Table Explorer**.
3. Search for `North`. The 30-row sample should narrow to 8 orders. Clear the filter before checking totals.

| Question | Expected result |
| --- | ---: |
| How many orders are there? | 30 |
| How many units were sold across all regions? | 326 |

> [!IMPORTANT]
> Profiling works without a model. Chat can send your question, schema, sample rows and SQL results to your chosen provider. Review [the privacy policy](PRIVACY.md) first.

## Highlights

- **Multi-provider AI:** OpenAI, Google Gemini, Anthropic Claude, DeepSeek, and local OpenAI-compatible endpoints such as Ollama or LM Studio.
- **Traceable analysis:** function calls use bounded, read-only SQL; generated chart code is parsed through an allowlist instead of executed as arbitrary Python.
- **Explore without AI:** profile the data, inspect columns and statistics, filter the table, and download CSV results.
- **Privacy controls:** session-only keys by default, an optional encrypted local key vault, and a plain-language [privacy policy](PRIVACY.md).
- **Observability:** inspect query and chart calls, status, output, and timing in the execution log.

## Expected output

The following reference images are **illustrative UI mockups** made from the project design and synthetic sample data. They are not screenshots from a running DataForge session, and the AI answer and execution values shown are examples. You can replace them with real screenshots after running the app.

| Summary dashboard | AI analyst chat |
| --- | --- |
| ![Expected summary dashboard mockup](docs/images/summary-dashboard.svg) | ![Expected AI analyst chat mockup](docs/images/analyst-chat.svg) |

| Table explorer | Execution and error logs |
| --- | --- |
| ![Expected table explorer mockup](docs/images/table-explorer.svg) | ![Expected execution log mockup](docs/images/execution-logs.svg) |

## Requirements

- Python 3.10 or newer
- pip
- Optional for chat only — a cloud API key or a local model server

## Installation

Clone the repository once, then follow the commands for your system from the parent directory.

```sh
git clone https://github.com/VinayKumar-06/dataforge-autonomous-data-analyst.git
```

### Windows PowerShell

```powershell
cd dataforge-autonomous-data-analyst
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks environment activation, run the commands using `.venv\Scripts\python.exe` instead.

### macOS or Linux

```bash
cd dataforge-autonomous-data-analyst
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Configure an AI provider

Start the app, choose a provider in the sidebar, and paste its API key into the **API key** field. The field masks the value. Keys remain in the running app session unless you explicitly save them in the encrypted vault.

| Provider | Environment variable | Default model |
| --- | --- | --- |
| OpenAI | `OPENAI_API_KEY` | `gpt-4.1-mini` |
| Gemini | `GOOGLE_API_KEY` | `gemini-2.5-flash` |
| Claude | `ANTHROPIC_API_KEY` | `claude-3-7-sonnet-latest` |
| DeepSeek | `DEEPSEEK_API_KEY` | `deepseek-chat` |
| Local (OpenAI-compatible) | Usually not needed | `qwen2.5:7b` |

You can set an environment variable instead of pasting a key. For example, in PowerShell:

```powershell
$env:OPENAI_API_KEY = "your-key"
streamlit run app.py
```

Change the provider or model name in the sidebar to match your account and endpoint. API keys are managed by their providers; follow each provider's account guidance and usage limits.

### Optional encrypted key vault

To keep provider settings between app sessions, open **Encrypted key vault**, enter a strong passphrase, choose **Unlock / create**, then choose **Save keys**. The encrypted file is written to `.dataforge/credentials.enc`, which Git ignores. You can set `DATAFORGE_VAULT_PATH` to choose another location. The passphrase is never saved; losing it means the vault cannot be unlocked. While open, keys are available to the running app process. See [PRIVACY.md](PRIVACY.md) for details.

### Local model with Ollama

Install and start Ollama, then download a model, for example:

```bash
ollama pull qwen2.5:7b
```

In DataForge, select **Local (OpenAI-compatible)** and use the displayed `http://localhost:11434/v1` URL. The model name must match the model installed in Ollama. Other compatible servers can use their own URL and model name.

## Run DataForge

From the project folder, with the virtual environment active:

```bash
streamlit run app.py
```

Open the local address printed by Streamlit in your browser.

## How to use it

1. In the sidebar, upload `examples/sample_sales.csv` or one of your own `.csv`, `.db`, `.sqlite`, or `.sqlite3` files. The included sample is synthetic and contains no real customer records.
2. For a SQLite database with multiple tables, choose an active table.
3. Open **Summary Dashboard** for row/column counts, missing values, duplicates, column health, quick charts, and numeric summaries.
4. Open **Table Explorer** to search across columns and download filtered rows.
5. Select an AI provider, enter its API key if required, then ask the **AI Analyst Chat** a question such as “Which region had the highest sales?” or click **Auto-summarize dataset**.
6. Expand the tool-call details or open **Execution & Error Logs** to inspect the SQL, chart call, result, and timing.
7. Download a Markdown analysis report from the sidebar when you want to keep the findings.

## Capture reference screenshots

After launching DataForge, upload `examples/sample_sales.csv` and use your operating system's screenshot shortcut to capture the **Summary Dashboard**, **Table Explorer**, and **Execution & Error Logs** tabs. To capture an AI chat example, configure a provider first and ask a sample question. Save approved, privacy-safe screenshots under `docs/images/` and replace these mockups in this README. The sample data is synthetic; never include API keys, private datasets, or personal information in screenshots.

## How it works

1. DataForge opens the uploaded dataset in DuckDB and inspects table names, column descriptions, and a small sample.
2. When you ask the analyst a question, DataForge sends that prompt and limited schema/sample context to the provider you selected.
3. The model can request one of the app's tools. SQL is restricted to read-only `SELECT`/`WITH` queries, and plot requests pass through a small Plotly Express allowlist.
4. DataForge returns the tool result to the model and displays the answer, chart, and execution record.

The model receives SQL tool results during tool calling so it can explain findings. DataForge does not send the uploaded file itself to the model. Review the provider's current policies before using sensitive data.

## Supported files and safeguards

- CSV and SQLite (`.db`, `.sqlite`, `.sqlite3`); maximum upload size is 200 MB.
- SQLite is opened read-only. DuckDB external access is disabled after source setup.
- Tool SQL rejects data-changing and administrative operations and returns at most 25 rows per SQL call.
- Chart text is interpreted from a restricted Plotly call format; arbitrary model-generated Python is not executed.
- Uploaded files use a temporary session directory and are removed when the session resets or ends normally.

These safeguards reduce risk but do not replace deployment security. This project is intended for local use. Before hosting it for others, add HTTPS, authentication, user isolation, rate limits, secure secret management, and a deployment-specific retention policy. Do not expose an unauthenticated instance to the public internet.

## Project structure

```text
DataForge/
├── app.py
├── requirements.txt
├── README.md
├── PRIVACY.md
├── LICENSE
├── examples/
│   └── sample_sales.csv
└── docs/
    └── images/
        ├── summary-dashboard.svg
        ├── analyst-chat.svg
        ├── table-explorer.svg
        └── execution-logs.svg
```

## License

DataForge is distributed under the [MIT License](LICENSE). It permits use, modification, and redistribution subject to the license notice and warranty disclaimer. Provider SDKs and model services have their own terms.



## Get involved

[Contributing](CONTRIBUTING.md) · [Report sensitive issues](SECURITY.md) · [Open issues](https://github.com/VinayKumar-06/dataforge-autonomous-data-analyst/issues)
