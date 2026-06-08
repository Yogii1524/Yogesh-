# Kickoff — Instructions for Usman (Team Lead)

You own the build, the daily standup, and the demo. This is your getting-started runbook.
Full context: `docs/superpowers/specs/2026-06-07-agent-os-poc-design.md`. Task assignments:
`docs/team/assignments.md`.

---

## Day 0 — you, before the team starts

1. **Land the foundation yourself** so others aren't blocked. From the repo root, do Plan 1
   **Task 1 (project init)** and **Task 2 (scaffold packages)**, open a PR, self-merge after CI
   is green. Plan: `docs/superpowers/plans/2026-06-07-track-b-engineering-harness.md`.
2. **Protect `main`:** require PRs + passing CI before merge (GitHub → Settings → Branches →
   add rule for `main`: require pull request, require status checks `CI / harness`).
3. **Hand out the GitHub issues.** Each Plan 1 task is an issue (labels `track-b`, `plan-1`)
   already assigned per `assignments.md`. Each dev works one issue → one branch → one PR.

## Standard workflow every dev follows

One issue → one branch → one PR. No direct pushes to `main`.

```bash
git clone <repo-url> && cd <repo>
uv sync                      # install deps
uv run pre-commit install    # enable the harness git hooks
git checkout -b task-<N>-<short-name>
# ...do the task's steps from the Plan...
uv run pre-commit run --all-files   # must be all green before pushing
git push -u origin HEAD
gh pr create --fill          # PR; CI must pass; you review + merge
```

**Rule:** a PR cannot merge unless the harness passes (hooks locally + CI). If someone skips
the local hooks, CI catches them — that's the point.

## Daily standup (you run it, ~10 min)

Each person reports, in this exact shape, in the Slack channel:
- **Task #** they're on + **PR link**
- **Done since yesterday**
- **Blocker** (one line) — you unblock or reassign on the spot

Watch the at-risk people specifically (see `assignments.md` risk section):
- **Sajal** — don't give critical-path work until his make-or-break test is confirmed passed.
- **Ayush** — his small task (8/10) has a hard deadline; no delivery = signal he's off Track A.
- **Yogesh** — documentation/test only, close pairing; offer letter stays gated on real output.
- **Sudeep** — pair on BDD (Task 9); keep his Google Meet recorder spike alive for Track A.
- **Hirak** — intern leaves **Jul 6**; sequence his task early, make sure it's captured in docs.
- **Pruthvik** — was idle; his bounded tasks (6, 11) should convert to PRs fast.

## Definition of done for Plan 1

Plan 1 is done when:
1. `uv run pre-commit run --all-files && uv run pytest -v` is all green on `main`.
2. CI passes on every merged PR.
3. A deliberately ADR-violating PR is **rejected** locally and on CI (Plan Task 5, Step 5).

When that's true, ping Fenil — we write/execute **Plan 2 (Track A co-pilot loop)** and you set
up the Unraid deployment.

## Your ongoing ownership
- Daily standup + unblocking.
- PR review + merge (you are the gate).
- Track B harness health + Unraid deployment (Track A).
- The demo.
