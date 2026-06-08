# Agent OS — Team & Assignments

**Date:** 2026-06-07 · **Team lead:** Usman · **Product owner:** Fenil

Usman runs a **daily standup**, owns the build, and dogfoods the system with this team to test
it. The roster below is staffed from observed Fathom/Slack evidence (see notes), matched to
demonstrated ability. Two more members pending — slots held in Section "Pending".

> Process note: this assignment is itself the kind of synthesis Agent OS will automate
> (activity signal → workload → staffing). For now it's manual; later the agent maintains it.

---

## Roster & demonstrated level

| Person | Channel | Demonstrated level | Risk |
|---|---|---|---|
| **Usman** | — | Team lead + DevOps; owns harness, Unraid deploy, demo | — |
| **Manikandan K.B** | Slack | **Strongest.** Built full-stack analysis agent + email/Slack alert workflow; did onboarding script, README, CLAUDE file, real Slack webhook; production-minded | Lost a few days to laptop issue (~Jun 1); idle awaiting direction |
| **Hirak Parekh** | Fathom | Strong ML (LSTM, hackathon win), capable; onboarding task = auto-research GitHub project | **Intern until Jul 6** — timebox + capture his work before he leaves |
| **Sajal Mondal** | Fathom | Strong Java/Spring/SQL, **basic Python**; struggled with Slack gateway + core concepts (sessions) | **On make-or-break test** (deadline Mon/Tue from May 2). Confirm pass before critical-path work |
| **Pruthvik.J** | Slack | Hermes set up & running (Jun 2); read the code (SQLite, sessions, FTS5) | **Idle**, waiting on direction; needs bounded tasks |
| **Ayush Kumar** | Slack | Cloned/ran repos; tasked to build sample agent + Slack | **Slow, vague updates, no demo delivered**; needs small task + hard deadline + pairing |
| **Sudeep C N** | Slack | Newer; installed & ran Hermes (Jun 1); tasked with a Google Meet recorder (captions → summary + action items) | Early, no delivery yet; his task overlaps the meeting-to-task journey — useful Track A input |
| **Yogesh K K** | Slack | Longest tenure, least shipped; built a basic FastAPI app (auth+chat); weak fundamentals | **Heavy hand-holding, slow, offer letter still pending review.** Lowest-risk doc/test tasks + close pairing only |

---

## Immediate assignments — Plan 1 (Track B harness, ready to execute now)

Plan: `docs/superpowers/plans/2026-06-07-track-b-engineering-harness.md`.

**Dependency order:** Usman lands **Task 1 (project init)** and **Task 2 (scaffold packages)**
first — everything else depends on them. Then the rest fan out in parallel.

| Task(s) | Owner | Why this person |
|---|---|---|
| 1 init, 2 scaffold, 12 pre-commit hooks, 13 CI | **Usman** | DevOps; owns the chain end-to-end |
| 3 ruff | **Usman** (quick) | trivial, bundle with init |
| 5 import-linter / architecture (ADR enforcement) | **Manikandan** | hardest harness task; production instinct |
| 4 mypy strict gate | **Sajal** | typing discipline maps to his Java/typed-OOP strength *(pending his test result)* |
| 6 ADR template + ADR-0001, 11 design-system stub | **Pruthvik** | bounded, well-defined — unblocks him today |
| 7 PRD template + POC PRD | **Manikandan** (review by Fenil) | knows the journey from the alert-workflow build |
| 8 spec-presence check, 10 jscpd + markdownlint | **Ayush** (pair w/ Pruthvik) | small, verifiable, hard deadline = a fair test |
| 9 BDD feature + DB-access guard | **Hirak** (mentors **Sudeep**) | forces understanding of the user journey; overlaps Sudeep's meeting-recorder task |
| 14 README + final verification | **Yogesh** (Usman reviews) | lowest blast radius; documentation builds confidence |

Final verification of the green build stays with **Usman** regardless of who writes the README.

Everyone submits PRs; **Usman reviews and merges**. The harness gates every PR from the first
merge onward, so the team is dogfooding Track B immediately.

---

## Provisional assignments — Plan 2 (Track A co-pilot loop, plan pending)

To be confirmed when Plan 2 is written. Matched to strengths:

| Component | Provisional owner |
|---|---|
| Hermes runtime + Slack gateway + Unraid deploy | **Usman** |
| Synthesis skill (`skills/meeting_to_task`) + Slack flow | **Manikandan** (done Slack workflows before) |
| Fathom tool (`tools/fathom`) | **Hirak** (research/integration; land before Jul 6) |
| ClickUp typed client (`clickup/`) | **Sajal** w/ **Manikandan** support *(if he passes his test)* |
| Tests, observability, docs, smaller tool pieces | **Pruthvik**, **Ayush** |

---

## Risk handling

- **Sajal** — do **not** put on critical path until the Mon/Tue make-or-break test is passed.
  Task 4 (mypy) is low-blast-radius and reassignable if he's moved off.
- **Ayush** — Task 8 + 10 are deliberately small with a hard deadline and a pairing (Pruthvik).
  Delivery here is the signal for whether he stays on Track A work.
- **Pruthvik** — idle but capable; the bounded Track B doc/stub tasks convert waiting into output.
- **Hirak** — intern departs **Jul 6**; sequence his work early and ensure it's captured in
  `docs/` / the knowledge base before then.
- **Manikandan** — strongest; give him the hard tasks (import-linter, synthesis) and let him
  mentor. Watch for over-loading.
- **Sudeep** — too early to judge; keep his Google Meet recorder spike alive as a Track A
  meeting-capture input, and pair him on BDD (Task 9) to learn the harness. First delivery is
  the signal.
- **Yogesh** — keep on documentation/test tasks with close pairing only; do not put on the
  critical path. Offer-letter decision stays gated on a real delivery here.

---

## Roster complete (7 devs + lead)

All seven are onboarded into the same Hermes pipeline. We know where each one is (above). No
further slots open right now; revisit capacity after Plan 1 ships and Track A starts.
