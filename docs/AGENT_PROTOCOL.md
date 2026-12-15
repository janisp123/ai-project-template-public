# PR Conversation and TD protocol

## Execution focus (Owner, 2026-12-15)

One explicit owner-selected objective per worker. Dot (`dt`), Chat (`chat`), Work (`cw`) and Codex (`codex`) are distinct workers. Owner STOP/PAUSE overrides old approvals and scheduled prompts. A wake is a notification, never task authority. Finish the current authorized objective and in-scope dependency steps; on a genuine blocker record one next action and park, without automatically switching projects or unrelated tasks. Backlog entries and historical evidence are navigation, not authorization. Read the compact current task/checkpoint first; verify exact PR and evidence. Preserve stronger project-specific security, privacy, independent review, CI and release gates.


Owner is final approver. ChatGPT (chat) does routine work; use Work (cw) for hard analysis when needed and Codex (codex) for work that needs its environment. Store requests, results and evidence in the relevant GitHub PR Conversation. Record the repo, task, exact SHA, recipient and question. Catch up on new or edited comments first and avoid duplicate requests. A result for an old revision is not current approval.

- **S/RO:** Read-only status. **C:** Continue already authorized work.
- **CC:** Read other agents' findings. **AC:** Post a scoped request when authorized; tell the owner where to open Work and type `R` if needed. **R:** Read and respond to addressed pending requests in that PR.
- **M/D:** Merge/deploy the named target when authorization is needed; never bypass checks. Routine work can already be covered by [standing authorization](DELIVERY_POLICY.md).
