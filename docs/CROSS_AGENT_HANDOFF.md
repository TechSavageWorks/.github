# Cloud agent handoffs

GitHub is the default shared entry point for app development in Claude and ChatGPT/Codex. Start in the app repository: read `CLAUDE.md` or `AGENTS.md`, then the active PR's **Resume here** section. The PR is the source of truth for current work; repository instructions explain how to find it and do not duplicate its status. Both assistants need their own authorized access to the repository, but no local install, provider API key, or chat export is needed.

1. **Before editing:** Find the existing issue and PR. Record approved project scope and acceptance criteria in the issue or draft PR before implementation. Use one writer per task branch and a separate worktree or checkout for each active task. Never work on main, switch another writer’s checkout, or force-push.
2. **As you work:** Push a reviewed checkpoint after each meaningful change and before a long build or test. Use a draft PR for incomplete work. Record what changed, the exact commit, checks run (including failures or not run), blockers, and the next step in the PR or checkpoint commit. Report a blocked push immediately. Never bulk-stage a dirty checkout or commit secrets, transcripts, private data, or outputs.
3. **At takeover:** Read the latest PR head, checkpoint commits and exact-commit CI. Resume the same branch without repeating passed checks or opening a competing PR. Existing approval and release rules still apply.

GitHub Actions writes the pushed branch, commit, and CI links in **Cross-agent handoff** on same-repo PR updates. It doesn't save unpushed work, watch AI usage, launch the other assistant, or publish anything.

Takeover prompt: “Continue this PR from its latest pushed branch. Read the existing handoff, verify CI for the exact commit, and pick up at the next step.”

To reuse, copy this guide and `.github/workflows/cross-agent-handoff.yml` and link it in shared repo instructions. Verify a same-repo draft PR and a subsequent push before relying on it.

## Standing release rules

These rules apply to every existing and future app, including work in progress, for maintainers and all assistants including Codex, Claude and Antigravity. Preserve supported platforms, release channels, required checks and permissions. This policy grants no new publishing authority.

1. **Ship Windows first.** For Windows apps, build, sign, run required checks, publish and verify the Windows release before starting that release's tour, README, screenshots or demo. Schedule those updates and their checks separately after publication. Keep required release notes, signing, integrity and updater checks in the release path. Apply this sequence to the primary deliverable for apps without Windows builds. Preserve required cross-platform gates and finish every supported platform.
2. **Reduce queue time.** Keep compatible consecutive steps on one runner to avoid repeated queues, setup and transfers. Follow the [runner routing standard](APP_BUILD_ROUTING.md). Preserve required isolation for signing and clean-machine tests.
3. **Reuse verified work.** Build once per target and configuration. Test and publish the same signed bytes. Reuse a passing result only when policy permits and evidence matches all relevant inputs, including source, dependencies, toolchain, configuration, workflow, tests, platform and artifact digest where applicable. Rerun affected checks when inputs change or evidence is missing. Always perform required release-specific checks and verify live downloads and updater behavior after publication.
4. **Cache dependencies and build tools.** Key caches by platform, architecture, pinned toolchain and dependency lockfiles or equivalent inputs. Separate trusted and untrusted caches. Exclude credentials, signing material and private data. Support clean builds on cache misses.
5. **Parallelize independent work.** Run independent builds, tests and packaging concurrently within runner capacity. Respect dependencies, avoid duplicate signing and serialize publication per release channel. Never interrupt an active release to save time.
6. **Expire temporary Actions artifacts.** Set `retention-days: 3` on disposable test screenshots, diagnostic bundles and intermediate build uploads when no consumer needs them longer. Allow a longer window where a workflow reuses those exact bytes across runs. Do not shorten retention for signing inputs, published installers, checksums, update manifests or required release and test evidence. Keep the Actions spending cap in place; avoid changing the organization-wide retention ceiling, deleting existing artifacts, or re-enabling archival workflows as part of this policy.

Record queue, build, test, signing, publication and verification times in the release handoff with links to the commit and run. Distinguish a validation build from a signed, published and verified release. Aim for 5-8 minutes where realistic. This is a performance target, never a timeout or grounds to omit checks.
- Repositories are public. Never write a real customer, person, computer, domain, address or sign-in name from a report, log or screenshot in a file, commit, branch, pull request or release: use made-up ones (`example.com`, `192.0.2.x`, `SRV01`). `private-names.yml` checks each pull request and `private-names-daily.yml` checks every public repository; a new app calls the first one, as [NoCap does](https://github.com/TechSavageWorks/NoCap/blob/main/.github/workflows/private-names.yml).

### New app setup

In the first PR, include this line in the root AGENTS.md and any independent assistant instructions so future revisions reach the app.

> Follow the [shared development guide and standing release rules](https://github.com/TechSavageWorks/.github/blob/main/docs/CROSS_AGENT_HANDOFF.md#standing-release-rules) for every change and release.

Review existing workflows against these rules when working on them. Resolve conflicts through normal review while keeping required protections in force.

## Set up the README for new apps

Use the [inline screenshot gallery standard](README_SCREENSHOT_GALLERY.md) when the first real screenshots are ready. Keep the existing hero, feature tour, and release rules. If an app has no suitable screenshots, do not fabricate them.

## Set up CI for new apps

In the first app PR, follow [the app build routing standard](APP_BUILD_ROUTING.md). Use GitHub-hosted as primary and compatible idle Windows build VMs only for overflow. Record the CI workflow, eligible jobs, and hosted-only exceptions in the first handoff. An app with an existing workflow should update that workflow instead of creating duplicate builds.

## Make the next switch possible at any point

Write the first checkpoint in the draft PR **before** a long implementation step. Refresh it after a decision that changes the approach, after each small pushed slice, and before a long build or test. If a check fails or a new blocker is found, update the checkpoint before investigating further. Don't wait for the user to request a handoff or for either assistant's usage limit to approach.

Use one clearly labeled **Resume here** section in the PR. Start with the [organization PR template](../.github/pull_request_template.md); clients creating PRs via an API must fill these fields explicitly, and apps with their own template should preserve their existing review requirements. Preserve the original scope and review discussion; update only the current checkpoint. Keep it short, but leave enough for a new session to act:

- **Writer and scope:** Who is currently writing on this branch (or that it is available to take over), the approved goal, and what stays out of scope.
- **Latest work:** What changed most recently, what remains open, and any decision the next writer needs.
- **Exact source and checks:** PR, base, pushed head SHA, and check results with links or commands. Mark known unpushed work as unavailable to the next writer and label unrun or older-head checks accurately.
- **Next action and blockers:** One concrete next step, relevant files or tests, and any input, access, or dependency blocking it.
- **Release:** Who is responsible, which gates or approvals are still required, and whether it is uncut, building, or published. Only say published after verifying the release and link it. A handoff transfers context, not authority to merge or ship.

**Cold-start check:** Read the checkpoint as if the previous chat were unavailable. A new assistant must be able to tell what the user asked for, what must stay unchanged, what state is actually saved, what the evidence proves, and what to do first. Include any prerequisite branch, environment, test data (non-sensitive), or dependency that changes that first step. If a user decision or failed attempt explains the current state, summarize it here instead of writing “see earlier chat.” If a claim depends on an older commit or a different environment, label it. A checkpoint that only points back to a chat is incomplete.

Keep public checkpoint text limited to project-safe technical information. Never paste private conversations, private chat links, secrets, personal data, or customer details. If a detail cannot be recorded safely in the PR, leave a non-sensitive note that private context is needed and use an explicitly approved private location.

### Continue after the old chat stops accepting messages

A full chat is not proof that its running task or GitHub build stopped. Read the named task's checkpoint, branch head, and build/release activity without editing first. Keep separate, clearly titled work items for concurrent fixes in the same app.

- If the old chat or build is still active, don't start a second writer, repeat the build, or publish a duplicate release. Adopt the existing result once it is available.
- After the old writer has stopped or handed off, resume the same verified branch. Prefer the exact pushed checkpoint over assumptions from chat history.
- If edits exist only in the original workspace, use that authorized checkout after the handoff. If it isn't accessible, say which work is missing; don't describe a new checkout as recovering it.
- The user can say **“Continue”** in an unambiguous task, or name the fix if several are open. The assistant finds the checkpoint and handles the GitHub steps. The user doesn't need to find a URL or export a chat.

### Resume when the user just says “continue”

Treat **continue**, **keep going**, or **resume** as a request to pick up the current work without asking for an app name, PR number, or handoff link.

1. Use the current conversation, project, or open task to identify the last unfinished work the user was directing. Prefer its existing branch, PR, or **Resume here** checkpoint. If the current context lacks one, look for an explicitly assigned unfinished item in available recent project history and locate its checkpoint on GitHub.
2. Verify the live PR head and CI. If the checkpoint names an older commit, reconcile subsequent commits and checks before acting. Pick up the next unfinished step on the same work item; don't open a competing PR or repeat already verified work.
3. If more than one item still fits, ask a short question naming the two or three candidates. Don't guess from the most recently updated repository or expect the user to find a link.

“Continue” resumes existing scope; it does not grant new release or access permissions.

## Default for every new development project

When starting work in a newly created, owned app repository, check for the shared handoff before implementation. If it is missing and repository onboarding is authorized, add the **Cross-agent development handoff** Actions template (or the identical pinned caller below) and a link here from the repository's agent instructions. Ensure both assistants read that guidance: use a shared AGENTS.md and have CLAUDE.md reference it, or link here from the project's existing Claude instructions without replacing them. Verify the caller and ordinary checks on the first draft PR. Do not change release settings or repo access.

A workflow template is a starter, not automatic enrollment when a repository is created. Work outside GitHub should use the same standalone checkpoint fields in a durable workspace that both assistants are already authorized to read. Never move private notes into a public repo just to make the handoff work.

## Install across TechSavageWorks apps

After this workflow lands on the shared default branch, pin the shared revision in the app’s `.github/workflows/cross-agent-handoff.yml`:

```yaml
name: Cross-agent handoff
on:
  pull_request:
    types: [opened, reopened, synchronize, ready_for_review]
permissions:
  contents: read
jobs:
  checkpoint:
    uses: TechSavageWorks/.github/.github/workflows/cross-agent-handoff.yml@SHARED_MERGED_COMMIT_SHA
```

Use a reviewed immutable SHA, not an unmerged branch. No `secrets: inherit`. Link here from the app's shared agent instructions. Leave the app's own checks, release triggers, branch protections, and repository visibility alone. Install only on owned app repositories, not archived projects, forks or unrelated organizations. Private apps need an Actions usage check before enabling a new runner job.

This is durable GitHub checkpointing, not automatic provider failover. GitHub cannot read unpushed edits or tell when a consumer Claude or ChatGPT plan runs out. Do not add API keys, paid AI jobs, raw transcripts or a second provider trigger as part of this rollout.
