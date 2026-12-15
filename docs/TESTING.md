# Testing checklist

Read this only when planning or running tests. It applies to software and infrastructure tests; it does not replace required checks, rollout safeguards, or live-test approval.

1. **Name the decision.** Before running a test, say what uncertainty it resolves and what a pass or failure changes. Skip optional tests that change neither.
2. **Check existing evidence.** Reuse a result when the relevant code, configuration, dependencies, and environment are unchanged. Don't rerun merely because a new turn started or a status was requested.
3. **Batch by risk, not test count.** Group the normal path and distinct failures that matter. Don't repeat a deterministic check just to pass it three times. Use three consecutive runs when checking repeatability, such as restart, timing, or race behavior, or when specifically required.
4. **Use the right environment.** Simulate logic and timing; use a disposable host for install and rollback; use an authorized, reversible live check for the installed route. If a live check is blocked, record the exact blocker instead of repeating simulations.
5. **Retest what changed, then stop.** After a fix, rerun the failing case and affected checks. Run any required broad checks on the final candidate. Once the planned evidence is in, stop adding tests. Record the exact revision, environment, result/link, and what remains unverified in the existing Git task.
