# Build routing for TechSavageWorks apps

Apply the [standing release rules](CROSS_AGENT_HANDOFF.md#standing-release-rules) to every existing and new pipeline. Keep compatible steps together, run independent jobs in parallel and reuse only verified work. Finish and verify Windows publication before updating the tour, README, screenshots or demo.

**Make this part of the first app PR.** For each new app, identify the supported Windows, Linux, and macOS build jobs before writing workflows. Use the shared `pick-runners.yml` for compatible noninteractive Windows jobs; keep Linux, macOS, interactive desktop tests, and jobs with unsupported toolchains on GitHub-hosted runners. Never invent a Windows job for an app that does not ship a Windows build.

## New Windows apps

1. Start with [TechSavageWorks Windows CI](../workflow-templates/hosted-first-windows-ci.yml), available in the organization's GitHub Actions workflow templates. As part of the first app PR, copy it to `.github/workflows/windows-ci.yml` and replace `$default-branch` with the real default branch if copying by hand. If Windows CI already exists, adapt that job rather than creating a second one.
2. Add `scripts/ci/build-windows.ps1` with the project's real noninteractive build and tests. It must work under a non-admin Windows service account, install pinned dependencies in the workspace or runner tool cache, and fail if compilation/tests fail. A placeholder that reports success is not acceptable.
3. Include a real trusted-branch GitHub Actions result and the exact commit in the development handoff. Leave any particular job hosted-only unless its required tools and runtime are supported on its overflow VM.
4. Keep release triggers, signing, updater feeds, and repository visibility separate. A routing change never authorizes a release or new secret access.

## Routing contract

- GitHub-hosted is the default. On a positive queue signal for the app's configured hosted Windows image, the shared selector can assign newly scheduled trusted jobs to compatible idle BUILDVM01 or BUILDVM02 capacity. It never cancels or moves a queued or running job. It does not measure a global GitHub outage.
- Fork PRs, untrusted triggers, explicit hosted-only jobs, missing status access, and no confirmed idle slots stay on GitHub-hosted. Windows CI may opt out via `WINDOWS_CI_HOSTED_ONLY=true` in the starter. The reusable selector accepts `hosted-only` and `buildvm02-jobs` for per-job compatibility.
- No per-project credentials should be copied from another project. The existing public-app runner-status secret is inherited by name only in the starter. If a private app lacks read access, keep its jobs hosted; do not change plan, visibility, or access to make overflow work.
- For an existing app, replace fixed VM labels and keep the same build, release and signing steps. Record the hosted-only exceptions and the exact commit in `DEVELOPMENT_HANDOFF.md`.

The template is a starting point, not an organization-wide injection mechanism. The first PR must include the workflow and its actual build entry point.
