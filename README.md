# TechSavageWorks shared workflows

## Start development here

Claude and ChatGPT/Codex use GitHub as the shared starting point. Open the app repository, read `CLAUDE.md` or `AGENTS.md`, then open the active PR's **Resume here** checkpoint. To switch assistants, say **“Continue development”** in the same app context. They can continue the latest pushed work, not read one another's private chats or recover unpushed edits.

## App standards

For every new app, use the [app build routing standard](docs/APP_BUILD_ROUTING.md) in the first PR and the [cloud agent handoff](docs/CROSS_AGENT_HANDOFF.md) while developing. Follow the [inline screenshot gallery standard](docs/README_SCREENSHOT_GALLERY.md) when writing an app README. The **TechSavageWorks Windows CI (GitHub-hosted first)** starter is available from the organization's workflow templates.

The shared [runner selector](.github/workflows/pick-runners.yml) defaults to GitHub-hosted Windows and uses compatible, idle BUILDVM01 and BUILDVM02 runners only for observed hosted queue overflow. Fork PRs and jobs requiring an unsupported toolchain or an interactive desktop stay hosted. Missing runner-status access also keeps jobs hosted.

Apply the standard to existing Windows jobs without changing app code, signing, visibility, or release triggers. See the guide for compatibility rules and onboarding.
