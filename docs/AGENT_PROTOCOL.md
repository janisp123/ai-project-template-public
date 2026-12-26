# PR Conversation and TD protocol

## Execution focus (Owner, 2026-12-15)

Execute available Owner-authorized work now, with one executing objective per worker and one writer per task/branch. If it must wait for a dependency, review, reserved approval or scheduled check, checkpoint authorization, exact evidence, dependency, next action and owner. After checkpointing or verifying completion, continue only the highest-priority executable, independent objective already explicitly authorized for this worker. Recheck both the selected and resuming objectives against current rules, Git/CI and authorization before acting; reuse existing schedules and verified work. Never start from a wake, backlog entry, duplicate or historical receipt. This supersedes older blanket no-switch rules for foreground work only; STOP/PAUSE, read-only, technical holds, missing rules, one writer and all security, privacy, independent review, CI and release gates remain binding. Do not ask for routine approval or use approval to bypass a gate.


Owner is final approver. Select the least costly suitable available ChatGPT (chat), Work (cw), Codex (codex) or Dot (dt) worker; use independent advisers when materially useful. Store requests, results and evidence in the relevant GitHub PR Conversation. Record the repo, task, exact SHA, recipient and question. Catch up on new or edited comments first and avoid duplicate requests. A result for an old revision is not current approval.

- **S/RO/R:** Read-only status; **C/Continue:** Resume identifiable previously authorized work after preflight. STOP/PAUSE never resumes by implication.
- **CC/Cc:** Read other agents' findings. **AC/Ac:** Request a scoped opinion using existing supported contact. Use the full verb `reply` for an explicitly authorized handoff response; use owner relay only when necessary. No new implementation authority.
- **M/D:** Merge/deploy the named target when authorization is needed; never bypass checks. Routine work can already be covered by [standing authorization](DELIVERY_POLICY.md).

Do ready authorized work now. A progress report is not a stop. Use existing event receipts and bounded useful rechecks for real dependencies; no routine polling, delayed check without reason or schedule change. Use existing authorized access first; explain the exact action and risk if owner authentication is genuinely necessary. Preserve all security and release gates.

## MEMORY-002 — continuity and anti-duplication

Before a write, read fresh canonical GitHub state and bind the exact owner-authorized task ID, repository and worker. Search the canonical index, issue/PR and branch history for the same objective, including completed or superseded work. Verify assignee or claimed writer, base/head, checks and last verified step. Reuse the existing work item or branch only if it is in scope and safe to continue; an existing commit, draft or wake never authorizes action. If ownership, authorization or evidence conflicts, reconcile read-only before acting. Do not start another worker's task, repeat verified work, force-push shared history, or automatically reopen DONE, PAUSED or SUPERSEDED work.

Use one authoritative task record (linked from the TD index), one actively executing objective per worker and one writer per task/branch. Update that record after meaningful milestones and before handoff or stop. Link the same evidence from the checkpoint rather than copying it. Use a PR for an actual proposed change, not a receipt or progress report. Before completion verify the outcome and exact revisions/checks, update the authoritative status, reconcile the checkpoint and next action, and record significant mistakes and prevention in the existing decisions/playbook (or the task record if neither exists). Draft, merged and deployed are different states. No weaker project-specific security, privacy, CI, review or approval gates.

### Task record contract

Record ID · responsible worker · owner authorization/scope and finish line · status · verified progress · remaining work/blocker · exact evidence (repository, branch/PR, base/head SHA and relevant test/release outcome) · next action and who owns it · last verified timestamp with time zone. The linked issue is the detailed task record where one exists; the relevant PR can be that record when the task is entirely the proposed change. If no separate record is warranted, the canonical TD entry can carry the task directly. Do not create a second canonical record to mirror it.

`QUEUED`: recorded, not started; verify authority before work. `ACTIVE`: authorized and assigned. `BLOCKED`: name the blocker and who can unblock it. `REVIEW`: candidate or evidence awaits a named review/approval; no integration claim. `DONE`: the authorized finish line and evidence are verified. `PAUSED`: explicit stop remains in force. `SUPERSEDED`: link the replacement or reason, preserve evidence and do not restart. A status never grants authority. A historical HOLD maps to BLOCKED or REVIEW only after reading its reason.

AGENTS.md holds permanent operating rules; the TD index holds task IDs, priorities and status links; WORK_CHECKPOINT.md holds the current objective, verified progress and next action; CHANGELOG.md preserves history; DECISIONS.md records durable decisions and lessons. Use the files already present; do not create optional history files solely for this protocol.  historical records and detached drafts are not active queues. When sources disagree, use current exact Git/CI/PR readbacks and the latest verified linked task evidence, while the newest explicit owner scope and STOP always control what may run.

## QUAL-001 — Engineering priorities

Choose the smallest reliable and reusable solution, not the smallest possible solution. Security, reliability and correctness, automation and independence, long-term maintainability, and reuse and extensibility come before efficiency and simplicity. Do not trade them away to reduce code size, file count, storage use or implementation time. Prefer proven reusable components and durable automation over recurring manual work; compare credible alternatives for material decisions, including lifecycle cost, recovery and testing. Measure real capacity requirements and reserve headroom rather than optimizing storage without evidence. Avoid speculative complexity. This does not expand authority or waive security, approval, STOP, read-only or release gates.

### Evidence-first engineering (Owner-approved 2026-12-19)

These six principles extend QUAL-001, AUTO-001, TEST-001 and existing review/release gates; their labels are navigation, not a separate authority or task queue.

- **PREMISE-001 — Challenge the premise.** Define the owner's actual desired experience, constraints and acceptance criteria; translate informal intent into precise technical terms and prefer authorized visual examples for visible behavior. Compare credible existing/native alternatives before building. Do not restart accepted work without new evidence or delay routine work with unnecessary analysis.
- **VERIFY-001 — Prove outcomes.** Define observable criteria and negative cases before code; record exact revision/environment and PASS/FAIL/NOT RUN. Distinguish mock/local/native/live; verify actual entry point where possible. For consequential tradeoffs, obtain independent proposals on the same goal/evidence, exchange strongest weaknesses/improvements, then one implementer and separate verifier; disclose unavailable reviews. Read GitHub review submissions and inline findings before every merge, resolve material findings against the exact final head. Never substitute AI agreement for tests or waive independent exact-head review.
- **REGRESSION-001 — Prevent recurrence.** Turn significant reproducible failures into focused automated regression checks when feasible; demonstrate detection of the failure and passing after correction where safe. Add the check to the existing test lane, not another parallel suite. If automation is unsuitable, record the reason and a reproducible manual check. Reuse valid evidence and batch checks by risk under the applicable project testing policy.
- **TRUST-001 — Earn operational autonomy.** Progress from isolated and read-only checks to narrowly scoped, explicitly authorized write operations only after applicable positive and negative acceptance checks, recovery/rollback and revocation tests. Enforce least privilege, R/RW, STOP, and approval boundaries outside the model where possible. Evidence is not permission; do not activate agents, schedules, credentials, production access or expand authority from this rule.
- **REUSE-001 — Reuse proven components.** Search the current code, tools and verified prior work before creating replacements. Prefer maintained, trusted reusable components that meet the actual requirements; verify compatibility, provenance, isolation and security. Do not reuse stale evidence or duplicate coordinators, registries or infrastructure.
- **EFFICIENCY-001 — Deterministic first.** Reuse proven scripts, accepted evidence and local/trusted checks; hosted mandatory/native checks only when needed within existing authorization. Choose the least costly suitable worker, no swarms or new services merely for activity. After 2–3 well-chosen failures, seek one fresh independent AI opinion with sanitized goal, evidence, failed attempts, constraints and criteria. New bounded session on stale/confused context: current objective, revision, accepted evidence, failed attempts, next action, finish line and holds; link old history. No unchanged retries or invented work. See [Workflow triggers](#workflow-triggers).

All existing Owner controls, project-specific rules, privacy, authorization, security, independent review, required CI and release gates remain binding. Integrate the principles into derived projects only through their existing checked governance process, preserving local exceptions.

## Workflow triggers

During already-authorized work, use these decision rules; they grant no new permission, spending, schedule or worker activation. Preserve STOP/RO, holds, security, CI and release gates.

- Before saving materially changed active instructions, handoffs or event prompts whose total length exceeds 5,000 characters, audit once: replace stale/duplicate/conflicting state, retain safeguards, link history and record lengths. Not a hard cap or recurring audit.
- After 2–3 well-chosen failures or stale context, get one fresh independent review; choose a decisive step, no unchanged retry.
- Significant reproducible defect: focused negative regression where feasible; affected and mandatory tests only.
- Changed final head/material review: read findings, resolve defects and verify exact revision; security/approval changes get independent review regardless of size.
- Verified dependency/result: resume next eligible approved step; ignore duplicates and stale events.
- Uncertain send/deploy/mutation: reconcile effect first, no blind replay.
- Verified finish: retire completed work, replace active section with receipt link; never restart historical work.
- Reserved owner input: ask once, continue independently authorized work.

## Attribution and handoffs

For engineering decisions, also use [QUAL-001](#qual-001--engineering-priorities).

Use this public-safe communication guidance without exposing private project links, records or identifiers. Local rules can strengthen safety gates. This section supersedes older conflicting color labels and routine reapproval prompts, not security, privacy, testing, read-only, STOP or a technical hold.

Send only meaningful results, changed blockers, real owner input or requested status; no timed progress narration. Start an operational report with one status: **🟢 DONE** only for verified completion of the stated scope; **🔴 PROBLEM** for failure or a material blocker; **🟡 PENDING** for a dependency, review, decision or scheduled check; **🟣 WORKING** only during actual execution that needs no Owner input. Name the next action, who owns it and whether the Owner needs to act. If already sent or scheduled, state that instead of duplicating it.

If the Owner must relay a message, include a separate copyable block with FROM, TO, TASK, STATUS, the exact message and a direct evidence link safe for its audience. Distinguish posting from delivery. Confirm author, intended recipient, active task, current revision and scope. Report existing status for repeats; a quote, completion report or stale control is not new authorization. The standalone self-return reply is: “This is my previous message. Please forward it to the intended recipient.”

Only for genuinely reserved decisions, use Approve and Decline/Hold controls when available; otherwise provide exact copyable replies. State action, task, scope, revision if relevant, risks and constraints. An approval reply does not execute or deliver the action. Never ask again for already-authorized routine work or allow an approval to bypass missing or failed checks or existing holds.
