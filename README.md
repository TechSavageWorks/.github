# TechSavageWorks shared workflows

## Start development here

Claude and ChatGPT/Codex use GitHub as the shared starting point. Open the app repository, read `CLAUDE.md` or `AGENTS.md`, then open the active PR's **Resume here** checkpoint. To switch chats or assistants, say **“Continue”** in the same task context, or name the fix if several are active. The assistant finds the checkpoint and checks whether the old work is still running first. Use the [default PR template](.github/pull_request_template.md) for a consistent handoff. They can continue the latest pushed work, not read one another's private chats or recover unpushed edits.

## App standards

Follow the [standing release rules](docs/CROSS_AGENT_HANDOFF.md#standing-release-rules) for every current and future app. Include the shared guide in each new repository’s agent instructions from the first PR.

For every new app, use the [app build routing standard](docs/APP_BUILD_ROUTING.md) in the first PR and the [cloud agent handoff](docs/CROSS_AGENT_HANDOFF.md) while developing. Follow the [inline screenshot gallery standard](docs/README_SCREENSHOT_GALLERY.md) when writing an app README. The **TechSavageWorks Windows CI (GitHub-hosted first)** starter is available from the organization's workflow templates.

The shared [runner selector](.github/workflows/pick-runners.yml) defaults to GitHub-hosted Windows and uses compatible, idle BUILDVM01 and BUILDVM02 runners only for observed hosted queue overflow. Fork PRs and jobs requiring an unsupported toolchain or an interactive desktop stay hosted. Missing runner-status access also keeps jobs hosted.

Apply the standard to existing Windows jobs without changing app code, signing, visibility, or release triggers. See the guide for compatibility rules and onboarding.
