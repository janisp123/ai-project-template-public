# PR Conversation and TD protocol

## Execution focus (Owner, 2026-12-15)

One explicit owner-selected objective per worker. Dot (`dt`), Chat (`chat`), Work (`cw`) and Codex (`codex`) are distinct workers. Owner STOP/PAUSE overrides old approvals and scheduled prompts. A wake is a notification, never task authority. Finish the current authorized objective and in-scope dependency steps; on a genuine blocker record one next action and park, without automatically switching projects or unrelated tasks. Backlog entries and historical evidence are navigation, not authorization. Read the compact current task/checkpoint first; verify exact PR and evidence. Preserve stronger project-specific security, privacy, independent review, CI and release gates.


Owner is final approver. ChatGPT (chat) does routine work; use Work (cw) for hard analysis when needed and Codex (codex) for work that needs its environment. Store requests, results and evidence in the relevant GitHub PR Conversation. Record the repo, task, exact SHA, recipient and question. Catch up on new or edited comments first and avoid duplicate requests. A result for an old revision is not current approval.

- **S/RO:** Read-only status. **C:** Continue already authorized work.
- **CC:** Read other agents' findings. **AC:** Post a scoped request when authorized; tell the owner where to open Work and type `R` if needed. **R:** Read and respond to addressed pending requests in that PR.
- **M/D:** Merge/deploy the named target when authorization is needed; never bypass checks. Routine work can already be covered by [standing authorization](DELIVERY_POLICY.md).

## MEMORY-002 — continuity and anti-duplication

Before a write, read fresh canonical GitHub state and bind the exact owner-authorized task ID, repository and worker. Search the canonical index, issue/PR and branch history for the same objective, including completed or superseded work. Verify assignee or claimed writer, base/head, checks and last verified step. Reuse the existing work item or branch only if it is in scope and safe to continue; an existing commit, draft or wake never authorizes action. If ownership, authorization or evidence conflicts, reconcile read-only before acting. Do not start another worker's task, repeat verified work, force-push shared history, or automatically reopen DONE, PAUSED or SUPERSEDED work.

Use one authoritative task record (linked from the TD index), one active objective per worker and one writer per task/branch. Update that record after meaningful milestones and before handoff or stop. Link the same evidence from the checkpoint rather than copying it. Use a PR for an actual proposed change, not a receipt or progress report. Before completion verify the outcome and exact revisions/checks, update the authoritative status, reconcile the checkpoint and next action, and record significant mistakes and prevention in the existing decisions/playbook (or the task record if neither exists). Draft, merged and deployed are different states. No weaker project-specific security, privacy, CI, review or approval gates.

### Task record contract

Record ID · responsible worker · owner authorization/scope and finish line · status · verified progress · remaining work/blocker · exact evidence (repository, branch/PR, base/head SHA and relevant test/release outcome) · next action and who owns it · last verified timestamp with time zone. The linked issue is the detailed task record where one exists; the relevant PR can be that record when the task is entirely the proposed change. If no separate record is warranted, the canonical TD entry can carry the task directly. Do not create a second canonical record to mirror it.

`QUEUED`: recorded, not started; verify authority before work. `ACTIVE`: authorized and assigned. `BLOCKED`: name the blocker and who can unblock it. `REVIEW`: candidate or evidence awaits a named review/approval; no integration claim. `DONE`: the authorized finish line and evidence are verified. `PAUSED`: explicit stop remains in force. `SUPERSEDED`: link the replacement or reason, preserve evidence and do not restart. A status never grants authority. A historical HOLD maps to BLOCKED or REVIEW only after reading its reason.

AGENTS.md holds permanent operating rules; the TD index holds task IDs, priorities and status links; WORK_CHECKPOINT.md holds the current objective, verified progress and next action; CHANGELOG.md preserves history; DECISIONS.md records durable decisions and lessons. Use the files already present; do not create optional history files solely for this protocol.  historical records and detached drafts are not active queues. When sources disagree, use current exact Git/CI/PR readbacks and the latest verified linked task evidence, while the newest explicit owner scope and STOP always control what may run.
