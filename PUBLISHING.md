# Safe publishing

Keep interview preparation, CV drafts, personal notes, AI session logs, real customer records, runtime databases and backups outside this repository. Ignore rules prevent accidental additions but do not remove already tracked files or historical exposure.

Before pushing, inspect `git status` and `git diff --cached`, then run:

```bash
python3 scripts/check_publication.py
gitleaks git . --log-opts="--all" --redact
```

Install the free Gitleaks CLI for local scans. Optional local commit hooks: install `pre-commit` in a development environment and run `pre-commit install`. The checked-in hook configuration pins Gitleaks and checks staged paths; each clone must opt in. CI runs the path and history checks without uploading source to a scanning service.

Review screenshot text, notebook outputs, archive contents and Git author metadata manually. Use fictional data or appropriately licensed public data in demonstrations. Keep any required environment template limited to placeholder values; never copy active credentials into `.env.example`.

If a real credential is exposed, revoke or rotate it with the provider immediately, replace it in the local secret store/environment, review provider access logs and remove it from current files. Deleting the file does not invalidate the credential. Prepare a separately approved history cleanup and account for forks, pull requests, caches and downloaded copies.
