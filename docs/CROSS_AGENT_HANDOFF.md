# Cloud agent handoffs

GitHub is the shared record for Claude and Codex. No local install, provider API key, or chat export is needed.

1. **Before editing:** Find the existing issue and PR. Record approved project scope and acceptance criteria in the issue or draft PR before implementation. Use one writer per branch, never main, and never force-push.
2. **As you work:** Push a reviewed checkpoint after each meaningful change and before a long build or test. Use a draft PR for incomplete work. Record what changed, the exact commit, checks run (including failures or not run), blockers, and the next step in the PR or checkpoint commit. Report a blocked push immediately. Never bulk-stage a dirty checkout or commit secrets, transcripts, private data, or outputs.
3. **At takeover:** Read the latest PR head, checkpoint commits and exact-commit CI. Resume the same branch without repeating passed checks or opening a competing PR. Existing approval and release rules still apply.

GitHub Actions writes the pushed branch, commit, and CI links in **Cross-agent handoff** on same-repo PR updates. It doesn't save unpushed work, watch AI usage, launch the other assistant, or publish anything.

Takeover prompt: “Continue this PR from its latest pushed branch. Read the existing handoff, verify CI for the exact commit, and pick up at the next step.”

To reuse, copy this guide and `.github/workflows/cross-agent-handoff.yml` and link it in shared repo instructions. Verify a same-repo draft PR and a subsequent push before relying on it.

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
