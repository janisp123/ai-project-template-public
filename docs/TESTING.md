# Testing checklist

Read this only when planning or running tests. It applies to software and infrastructure tests; it does not replace required checks, rollout safeguards, or live-test approval.

1. **Name the decision.** Before running a test, say what uncertainty it resolves and what a pass or failure changes. Skip optional tests that change neither.
2. **Check existing evidence.** Reuse a result when the relevant code, configuration, dependencies, and environment are unchanged. Don't rerun merely because a new turn started or a status was requested.
3. **Batch by risk, not test count.** Group the normal path and distinct failures that matter. Don't repeat a deterministic check just to pass it three times. Use three consecutive runs when checking repeatability, such as restart, timing, or race behavior, or when specifically required.
4. **Use the right environment.** Simulate logic and timing; use a disposable host for install and rollback; use an authorized, reversible live check for the installed route. If a live check is blocked, record the exact blocker instead of repeating simulations.
5. **Retest what changed, then stop.** After a fix, rerun the failing case and affected checks. Run any required broad checks on the final candidate. Once the planned evidence is in, stop adding tests. Record the exact revision, environment, result/link, and what remains unverified in the existing Git task.

## Testing commands

Treat TR, TEST, FIX and REPAIR as commands only when the project owner uses them to request work, not when he mentions or quotes them. Commands are case-insensitive. Use the named target or the one clear from context; ask only when the target is ambiguous.

- TR (test and repair): Use this checklist before planning or running tests. Before choosing tests, say what decision each test or batch will inform. Reuse valid evidence when relevant code, configuration, and environment haven’t changed. Run the smallest useful batch plus required checks. If something fails, diagnose and fix it within scope, then rerun the failed and affected checks. Don’t widen the batch or repeat unchanged checks without a specific risk or a required gate. Stop when the required checks pass or no safe, useful fix remains. Report the verified result or exact blocker. TR does not authorize a merge, deployment, permission change, or live test that requires separate approval.
- TEST: Read the same checklist first and use the same test-selection and evidence-reuse rules. Report the results. Do not repair unless asked.
- FIX or REPAIR: Diagnose and correct the specified problem. Read the testing checklist before choosing or running verification. Verify the fix with focused checks; do not broaden the task to unrelated failures.

Do not open the testing checklist for unrelated work or status-only requests.
