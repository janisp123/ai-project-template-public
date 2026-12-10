# Project protocol v1.0

For a new project or a release question, start with [project setup](docs/NEW_PROJECT_SETUP.md#choose-and-record-the-release-target), then use the local checkpoint for the actual target and build check. This does not authorize deployment.

Use remote `main:docs/TD_LIST.md` as the active task list. Use [the PR Conversation protocol](docs/AGENT_PROTOCOL.md) to coordinate chat (ChatGPT), cw (Work), and codex (Codex). Check the exact repo, branch, revision and pending handoffs before work. Keep meaningful evidence and next action in [WORK_CHECKPOINT](docs/WORK_CHECKPOINT.md). Keep this repo self-contained; never commit secrets. Follow [delivery policy](docs/DELIVERY_POLICY.md) and report **Your action now:** in every work/status update.


## Mandatory public-release privacy check (PUBLIC-PRIVACY-001)

- **Before pushing anything public:** review staged files and diffs, every newly published commit’s author and committer fields, PR/issue text, and generated outputs. Check archives, PDFs (extract text), screenshots, logs and release downloads, not just live source.
- **Never publish** secrets, tokens, private keys, personal email addresses, private addresses or identifiers, or real user/test records. Use synthetic examples. Only an explicitly approved public project inbox may appear as a contact address; use GitHub’s no-reply address for personal commit metadata.
- Inspect author and committer email for the **whole outgoing commit range** locally; a hosting push safeguard is not a substitute. Keep allowlists and actual private values out of public rules, tests and reports.
- If sensitive data is found, stop publication, fix and recheck privately. If already public, notify the owner privately, rotate exposed credentials where applicable, and get separate approval before rewriting history or changing repository visibility. Do not copy the sensitive value into a public issue or PR.
