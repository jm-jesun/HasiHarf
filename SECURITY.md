# Security

- No tokens, keys, passwords or personal data are stored in this repository.
- All credentials are read from environment variables (see `.env.example`).
- The `.env` file, credential JSON files and collected data are excluded through `.gitignore`.
- If a bot token is ever exposed, revoke it immediately with @BotFather using `/revoke` and issue a new one.
