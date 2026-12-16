# Project protocol v1.0

## Execution focus (Owner, 2026-12-15)

One explicit owner-selected objective per worker. Dot (`dt`), Chat (`chat`), Work (`cw`) and Codex (`codex`) are distinct workers. Owner STOP/PAUSE overrides old approvals and scheduled prompts. A wake is a notification, never task authority. Finish the current authorized objective and in-scope dependency steps; on a genuine blocker record one next action and park, without automatically switching projects or unrelated tasks. Backlog entries and historical evidence are navigation, not authorization. Read the compact current task/checkpoint first; verify exact PR and evidence. Preserve stronger project-specific security, privacy, independent review, CI and release gates.


For a new project or a release question, start with [project setup](docs/NEW_PROJECT_SETUP.md#choose-and-record-the-release-target), then use the local checkpoint for the actual target and build check. This does not authorize deployment.

Use remote `main:docs/TD_LIST.md` as the active task list. Use [the PR Conversation protocol](docs/AGENT_PROTOCOL.md) to coordinate chat (ChatGPT), cw (Work), and codex (Codex). Check the exact repo, branch, revision and pending handoffs before work. Keep meaningful evidence and next action in [WORK_CHECKPOINT](docs/WORK_CHECKPOINT.md). Keep this repo self-contained; never commit secrets. Follow [delivery policy](docs/DELIVERY_POLICY.md) and report **Your action now:** in every work/status update.

**TEST-001:** Before planning or running tests, read [the testing checklist](docs/TESTING.md). Skip it for work that doesn't involve testing. `TR` means **Test + Repair**. Retest to verify the repair. `TEST` checks only; `FIX` or `REPAIR` corrects a specified problem and verifies the fix. Follow the [testing commands](docs/TESTING.md#testing-commands) only when asked to run or plan testing.

## Mandatory public-release privacy check (PUBLIC-PRIVACY-001)

- **Before pushing anything public:** review staged files and diffs, every newly published commit’s author and committer fields, PR/issue text, and generated outputs. Check archives, PDFs (extract text), screenshots, logs and release downloads, not just live source.
- **Never publish** secrets, tokens, private keys, personal email addresses, private addresses or identifiers, or real user/test records. Use synthetic examples. Only an explicitly approved public project inbox may appear as a contact address; use GitHub’s no-reply address for personal commit metadata.
- Inspect author and committer email for the **whole outgoing commit range** locally; a hosting push safeguard is not a substitute. Keep allowlists and actual private values out of public rules, tests and reports.
- If sensitive data is found, stop publication, fix and recheck privately. If already public, notify the owner privately, rotate exposed credentials where applicable, and get separate approval before rewriting history or changing repository visibility. Do not copy the sensitive value into a public issue or PR.

## Browser security release check (WEB-SECURITY-001)

- Before the first public release and after changes to hosting, authentication or external dependencies, verify the exact public URL serves valid HTTPS and that plaintext HTTP redirects to the HTTPS URL. On managed static hosting, verify the provider's HTTPS enforcement setting. Report a verification gap instead of assuming a green build proves the live controls.
- For pages with sign-in, session data or sensitive input, use an HTTP Content-Security-Policy header tailored to the app. Inventory scripts, styles, frames and network origins. Test in staging or report-only mode first, then verify the enforced policy in real desktop and mobile browsers, including normal sign-in, verification, saved progress and sign-out where applicable. Keep approved origins narrow and avoid sending actual user data to CSP report collectors.
- Verify anti-framing, MIME-sniffing and referrer protections where supported. Document hosting limitations and any deliberate exception. Keep fixture and downloadable content synthetic and run PUBLIC-PRIVACY-001 on generated files as well.
- Keep merge, staging and live publication separate. Do not deploy or change live configuration without explicit authorization for that target. After an approved release, verify the live response and record the evidence and any remaining gaps.
