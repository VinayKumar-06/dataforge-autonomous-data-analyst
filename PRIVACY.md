# DataForge Privacy Policy

Last updated: December 3, 2026

This notice describes the default behavior of the DataForge application source code. The person or organization hosting a copy of DataForge is responsible for its deployment, security, and any privacy notices required for that deployment.

## Information processed

When you use DataForge, the app processes the dataset you upload, your questions, tool-call queries and results, and provider configuration needed to make requests. During the current session, chat history, charts, and execution logs are held in Streamlit session state.

DataForge supports CSV and SQLite files. It writes an uploaded copy to a temporary directory for loading. SQLite files are opened read-only. Resetting the session closes the DuckDB connection and removes the temporary upload copy. Temporary storage cleanup also depends on the app process and host operating system ending the session normally.

## Information sent to an AI provider

AI requests are sent only when you submit a question to the analyst. DataForge sends the selected provider:

- Your prompt and the analyst instructions.
- Table names, column descriptions, and up to three sample rows from each table.
- Results returned by local SQL tools, so the model can explain them or continue its tool-call flow.

DataForge does not upload the source file itself to the AI provider. However, sample values and query results can contain personal or confidential information. Do not use sensitive data unless you have authorization and have reviewed the selected provider's terms and privacy settings.

Supported providers are OpenAI, Google Gemini, Anthropic Claude, DeepSeek, and an OpenAI-compatible endpoint such as a local Ollama or LM Studio server. For a local endpoint, requests go to the URL configured in the sidebar; the local server and network determine whether information leaves your computer.

Review the current provider terms for the account and product you use: [OpenAI API data controls](https://developers.openai.com/api/docs/guides/your-data), [Google Gemini API terms](https://ai.google.dev/gemini-api/terms), [Anthropic API data retention](https://platform.claude.com/docs/en/build-with-claude/api-and-data-retention), and [DeepSeek privacy policy](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html). Policies can differ between API and consumer products and may change.

## API keys and encryption

You can supply a key in the sidebar for the current app session or use the provider's environment variable. By default, DataForge does not write keys to disk. If you choose **Save keys**, the app stores provider settings in `.dataforge/credentials.enc` (or the path in `DATAFORGE_VAULT_PATH`).

The optional vault encrypts this file with Fernet. Its encryption key is derived from your passphrase using PBKDF2-HMAC-SHA256 with a random salt and 600,000 iterations. The passphrase is not stored. While unlocked, credentials are available to the running Python process in memory. Anyone with the passphrase and encrypted vault file can decrypt its contents. If you lose the passphrase, the vault cannot be recovered.

Encryption at rest does not protect keys from a compromised computer, a malicious app host, memory inspection, or an attacker who can access the unlocked process. For hosted deployments, use a managed secret store and restrict access to the server.

## Logs, exports, and retention

Execution logs and chat are kept in the current Streamlit session. Analysis reports and CSV downloads are generated only when you choose to download them. DataForge does not include analytics or a separate telemetry service. A hosting provider may still collect its own server, network, or error logs.

The app does not control retention by external model providers. Check the selected provider's current privacy and data-retention terms before use.

## Security controls and limitations

DataForge limits uploads to 200 MB, attaches SQLite read-only, rejects non-SELECT SQL operations, disables DuckDB external access after the source is opened, and interprets chart code through an allowlisted parser rather than executing arbitrary generated Python. These controls reduce risk but do not make the app safe for untrusted public access by themselves.

Before hosting for others, add HTTPS, authentication, per-user isolation, resource limits, secure secret management, and operational retention/deletion procedures. Do not expose an unauthenticated instance to the public internet.

## Contact and changes

This is a project template and does not name a data controller or support contact. Add your own contact and deployment-specific privacy information before offering a hosted instance to other people. This policy may need updating when the app or deployment changes.

