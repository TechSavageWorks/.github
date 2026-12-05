# TechSavageWorks shared workflows

`pick-runners.yml` decides, for each Windows job in a run, whether it runs on
the SERVER2025 self-hosted runners or on GitHub-hosted runners. Idle server
runners are used first and everything else goes to GitHub, so jobs don't queue
behind the server. Fork pull requests always use GitHub-hosted runners.

It reads runner status with the `RUNNER_STATUS_TOKEN` organization secret
(a fine-grained token with only Organization > Self-hosted runners: Read).
Without it, jobs fall back to SERVER2025 whenever `USE_SERVER2025` is `true`.

Jobs that need tools SERVER2025 lacks (for example Visual Studio C++) are listed in `hosted-only`, so they always run on GitHub.
