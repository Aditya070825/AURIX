# AURIX

**Autonomous self-healing AI engineering platform**

AURIX detects faults in running software, diagnoses the root cause, proposes a repair, and verifies the fix — closing the loop from incident to recovery with as little human intervention as the situation allows.

> **Status:** Major / KSCST project at Dayananda Sagar College of Engineering (DSCE), Bengaluru. The current build is an interactive browser simulation of the healing console and Code Repair Studio; the production backend is in development.

## The healing loop

1. **Detect** — Monitor service health, error rates and latency (p95) across the topology.
2. **Diagnose** — Correlate signals to isolate the failing service and likely root cause.
3. **Repair** — Generate a fix, scored for confidence, blast radius and risk.
4. **Verify** — Re-check health metrics and produce a post-mortem for the incident.

### Autonomy modes

| Mode | Behaviour |
| --- | --- |
| Full auto | AURIX repairs and verifies without waiting for approval. |
| Approval gate | A proctor/reviewer approves a proposed repair before it is applied. |
| Observe only | AURIX diagnoses and reports, but changes nothing. |

Fault drills in the demo include cache stampede and queue backlog, plus a chaos mode that injects random failures.

## Code Repair Studio

AURIX also repairs source code directly:

- Paste code, upload files/folders, or import from GitHub (repository, single file, or gist).
- Auto-detects 20+ languages — Python, JavaScript/TypeScript, Java, C/C++, C#, Go, Rust, PHP, Ruby, Kotlin, Swift, Dart, HTML, CSS, JSON, SQL, shell, R, Lua, Perl, Haskell, Scala and more.
- Fixes syntax errors, missing imports/semicolons/colons, unbalanced brackets/tags, cross-language mix-ups, outdated idioms and API typos.
- Shows original vs repaired code with a line-by-line diff, explained issues and health scores.
- Exports repaired files as a `.zip`, a unified `.diff` patch, or a copyable pull-request summary.

Repairs are deterministic and reviewable — AURIX never pushes to GitHub by itself; a human reviews the diff first.

## Roles

- **Proctors** get a review queue across all students, approval-gate rights and post-mortem access.
- **Students** get their own workspace, submit work for proctor review, and cannot approve their own repairs.

## Team

**Students:** Aditya A · Suraj T · Prathik B
**Proctors:** Vindhya ma'am (HOD) · Sylvia ma'am (staff)

Department of Artificial Intelligence and Machine Learning, DSCE — 2023–2027 cohort.

## Tech direction

Python · FastAPI · Generative AI · RAG pipelines · LangGraph · LlamaIndex · OCR · Vector databases · SQL · Docker

## Roadmap

- [ ] Production backend for the healing loop (telemetry ingestion, diagnosis agents)
- [ ] Live GitHub integration: open repair pull requests for review
- [ ] Deeper semantic repairs beyond syntax and common breakage
- [ ] Real authentication replacing demo logins
