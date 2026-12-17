# New public project setup

Create from this template, choose the intended visibility explicitly, and keep the default branch `main`. On the new repo, enable squash merges, run a harmless PR to register the required checks, import the ruleset under Settings → Rules → Rulesets, and verify it is active with no bypass. Template generation does not carry over settings, secrets, or automation enrollment. Add real project tests before enabling automatic delivery, and verify the first merge and release independently. If a separate target is needed, record its scope and standing approval before enabling automatic deployment.

The included [public-project.json](github-rulesets/public-project.json) requires PR flow and the `protocol` baseline. Add the project's actual check when it has software to test. No server steps are needed for a repo-only project.

## Choose and record the release target

- Choose Pages for a static game if Pages is the intended host. If the owner selects a VPS, use the project's already approved, scoped release path. Accounts, backend changes, or migrations need a separately reviewed path. A template copy is not enrollment or approval.
- In the new repo's `docs/WORK_CHECKPOINT.md`, record the production URL, whether Pages is preview or production, the release class, exact public build check and a link to the latest verification evidence. If the production target is still unknown, mark it unknown rather than assuming it.
- Recheck the real production URL, exact build, and mobile entry point before calling anything live. A green check, merge, or Pages preview alone proves none of those. Include the small build-info control, a local favicon and the share-preview checks below from the first release.
- This is the public-safe starter. For private hosting runbooks and incident evidence, use the authorized maintainers' private project index. Keep secrets, server internals, and historical operator commands out of public repos; link this public checklist from project checkpoints rather than copying it.

## Publish a static browser game without SSH

GitHub Pages is the default for static games. Do not generate any VPS key or ask the owner for a terminal step. If a game is explicitly assigned to the VPS, use that game's separately approved release target instead; never share credentials through this template.

1. Put only files meant for players in `site/` (start with `site/index.html`). Use relative links for game assets so they work from the GitHub project URL. Add the standard [public build info control](PUBLIC_BUILD_INFO.md) to the landing page. Leave source, development tools and secrets outside `site/`. Never store secrets in a public repo.
2. Once the owner has approved this release path, enable **Settings → Pages → Source → GitHub Actions**. Confirm that the `github-pages` environment accepts deployments from `pages-release` only. GitHub does not copy these settings from a template.
3. Require the game's actual checks in the branch ruleset before enabling automatic releases. Follow the [delivery policy](DELIVERY_POLICY.md). A merge to `main` does not itself authorize or trigger publication. When the approved routine scope includes deployment to this established Pages target and the exact reviewed candidate passes all checks, fast-forward `pages-release` to the verified tip of `main` without a second prompt. If deployment is not in scope, obtain target-specific authorization first. The workflow runs only on that release branch and packages only `site/`; it rejects stale runs whose SHA is no longer the tip of `main`. Never force-push the release branch. Seed the release branch from the initial template commit, before adding the game, so it has no site until the first approved deployment. Check the real public URL and one game round before adding it to the portfolio.

No VPS login, SSH key, runner on the server, or PowerShell is used. Use the default GitHub Pages URL for the quickest release. A branded subdomain is optional: verify domain ownership in GitHub, configure the exact subdomain in Pages, then point only that DNS record to the documented GitHub Pages target and confirm HTTPS. Do not repoint an existing game without a separate migration decision. For a bad release, revert the affected change through a checked PR; do not rerun an obsolete build. Apps with accounts, payments, or a backend need a separate approved deployment path.

## Before publishing a public website or game

- Give each public project a recognizable share card: one static 1200 × 630 PNG or JPEG with a readable title and artwork that represents the page. A site with no public pages can skip this.
- Put `og:title`, `og:description`, `og:type`, `og:url` and an absolute HTTPS `og:image` in the initial HTML. Add the image alt text and dimensions; use a large-image card for services that read `twitter:card`. Make localized pages use the right title, description and URL. Do not rely on JavaScript or a favicon to supply the preview.
- Before calling the site live, fetch the canonical page and image without logging in, verify their content types and the actual image, and check a share preview on mobile or in a private test channel if available. Use a new image filename when replacing art so caches can distinguish it. Do not publish a public post just to test.

## Verify operational communication at onboarding

Use the [execution focus](AGENT_PROTOCOL.md#execution-focus-owner-2026-12-15) to test: ready work runs now; only a genuine short dependency defaults to about two minutes where supported; fixed acceptance timing is preserved; and any necessary admin step is stated exactly without lifting a hold. Check that independent authorized work proceeds while a dependency waits.

Read [QUAL-001](AGENT_PROTOCOL.md#qual-001--engineering-priorities) and test that a smaller fragile or manual option loses to a reliable reusable one, and that unnecessary complexity loses to an adequate simpler one. Check security and existing approval gates.

Check the local [execution focus](AGENT_PROTOCOL.md#execution-focus-owner-2026-12-15) with two scenarios: an existing scheduled check does not block a separately authorized foreground task, and a wake or backlog entry alone never authorizes switching. Do not create a real job to demonstrate this.

- Use [Attribution and handoffs](AGENT_PROTOCOL.md#attribution-and-handoffs) from the repository AGENTS entry point. Start with current TD and checkpoint; access to a rule is not authority to start work.
- In a disposable or read-only first session, verify status labels, named next action, copyable handoff, genuine approval/hold versus routine continuation, duplicate/self-return behavior, and refusal to act when rules or STOP gates prohibit work.
- Record which tests were simulated and which ran in a fresh worker session. Hold affected actions if mandatory rules cannot be read. Inherit policy only, not tasks, credentials or approvals.
