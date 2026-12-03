# New public project setup

Create from this template, choose the intended visibility explicitly, and keep the default branch `main`. On the new repo, enable squash merges, run a harmless PR to register the required checks, import the ruleset under Settings → Rules → Rulesets, and verify it is active with no bypass. Template generation does not carry over settings, secrets, or automation enrollment. Add real project tests before enabling automatic delivery, and verify the first merge and release independently. If a separate target is needed, record its scope and standing approval before enabling automatic deployment.

The included [public-project.json](github-rulesets/public-project.json) requires PR flow and the `protocol` baseline. Add the project's actual check when it has software to test. No server steps are needed for a repo-only project.
