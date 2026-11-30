# PrepVaani development record

First GitHub import: **30 November 2026**. Earlier dates below are documented work dates, not GitHub push timestamps. Exact historical source snapshots and original commit times are unavailable. Import commits contain current versions grouped by milestone; they do not pretend to recreate historical releases. Author and committer timestamps remain the real import time.

## Foundation — documented 27 October 2026

- Modular React/TypeScript frontend and FastAPI backend; SQLite storage, password hashing, revocable cookie sessions, CSRF, ownership and roles.
- Resume preparation, quizzes, profile/history, keyword learning library and isolated Docker coding runner.
- Separate Track B adapter research and Track C scratch-transformer research, original smoke fixtures and reports.
- Evidence: original dated DECISIONS.md preamble and ARCHITECTURE.md; VERIFICATION.md. Camera/focus and end-user additions have no independently reliable exact day in the continuity log, so they are not assigned invented dates.

## 24 November 2026 — Qwen and dataset expansion

- Shared local Qwen2.5 1.5B integration, coaching panels and bounded source acquisition.
- 17 categories with 800 questions each; provenance, source cards, deduplication and review gates.
- Frozen output-head and laptop head-only LoRA approach; no attention/embedding training in the laptop profile.
- Evidence: CHAT_RECORD entries H003–H012 and ADR-023–026. Current pack ordering includes the later 25 November answer-position correction.

## 25 November 2026 — GPU validation and pilot

- Verified isolated CUDA environment; real GPU smoke/stability/reload checks.
- Separate 102-example pilot (68 train/17 validation/17 test); rejected promotion after quantitative and qualitative evaluation.
- Session-expiry race protection and expanded decision/chat continuity.
- Evidence: H013–H018, GPU_VALIDATION.md, PLACEMENT_PILOT_REPORT.md and ADR-027–032.

## 25 November 2026 — Voice and timed coding

- Browser-spoken interview questions, reviewed speech transcripts and local Qwen feedback, with speech-provider privacy caveats.
- Shared fullscreen/device/focus monitoring, permission recovery and cleanup.
- 322 runnable challenges across 11 topics: 32 families x 10 labelled variants plus 2 foundational problems. Persisted random topic-selected attempts and deadlines.
- Evidence: H019–H020, VOICE_CODING_VALIDATION.md and ADR-033–036. Human speech accuracy is not certified.

## 30 November 2026 — PrepVaani GitHub publication

- Named the product PrepVaani and updated UI, HTML title, package metadata and API title.
- Initialized source control; prepared separate milestone imports with explanatory commit messages rather than one undifferentiated code dump.
- Excluded private runtime data, large model environments and raw reference attachments; retained source manifests and decision evidence.
- Requested destination: private NMaurya563/prepvaani. Publication verification is recorded in docs/GITHUB_PUBLICATION.md.
