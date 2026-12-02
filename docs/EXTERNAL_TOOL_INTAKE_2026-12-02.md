# External engineering tool intake — 2026-12-02

Status: discovery and candidate qualification plan only. No tool in this list
is installed, approved for execution, or a new mandatory project dependency.
This central reference does not change target projects or their governance locks.

## Upstream discovery

GitHub repository metadata was inspected on 2026-12-02. All entries below
were reported non-archived; license identifiers are repository metadata,
not a legal review. Recent push activity is not evidence of package safety.

| Priority | Canonical upstream | Role | License metadata | Qualification target |
| --- | --- | --- | --- | --- |
| P0 | https://github.com/rhysd/actionlint | Actions syntax and semantics | MIT | Valid/invalid workflow fixtures |
| P0 | https://github.com/zizmorcore/zizmor | CI security analysis | MIT | Credential persistence, injection, permissions fixtures |
| P0 | https://github.com/gitleaks/gitleaks | Secret scanning | MIT | Synthetic secret and clean fixture; redact output |
| P1 | https://github.com/google/osv-scanner | Dependency advisory scanning | Apache-2.0 | Known vulnerable and fixed lockfile; unavailable DB must not pass |
| P1 | https://github.com/agentskills/agentskills | Portable skill specification | Apache-2.0 | Validate reviewed local skill; verify denied tool invocation at runtime |
| P1 | https://github.com/modelcontextprotocol/inspector | MCP protocol tests | NOASSERTION | Review actual license before use; synthetic local server, denied operations |
| P2 | https://github.com/promptfoo/promptfoo | Agent and prompt regression evaluations | MIT | Synthetic cases only; offline first; explicit model/egress budget |
| P2 | https://github.com/github/spec-kit | Specification-driven workflow | MIT | Compare to existing roadmap/task packets; no competing source of truth |
| P2 | https://github.com/github/gh-aw | Agentic workflows | MIT | Read-only pilot and safe-output review; no automatic merge/deploy |

## Intake procedure

1. Start with a confirmed gap, current alternatives and a measurable benefit.
   Reuse the current tools where they already cover the gap.
2. Inspect upstream source, ownership, license text, maintenance, security
   advisories, transitive dependencies and proposed runtime permissions.
3. Select an exact release and immutable source SHA or image digest; verify
   official artifact provenance/checksum where published. Record acquisition
   source, artifact hash and verification method. Unresolved identity, license,
   or integrity blocks installation. Never execute a mutable latest reference.
4. Use a disposable CI runner or approved isolated lab with no production data,
   no persistent credentials, non-root privileges where applicable, bounded
   resources and explicit network allowlist. Do not give untrusted tools the
   host Docker socket, production mounts or access to unrelated repositories.
5. Run positive and negative tests, record exact tool/source identity, exit
   codes, redacted reports, runtime/memory/storage costs, limitations, and
   removal/rollback instructions. A failed download, timeout, unavailable
   advisory database or skipped test is not a successful security verdict.
6. Review findings in advisory mode before making a new check required.
   Record any exceptions, expiry, reviewer, rationale and compensating control.
   Do not replace existing checks merely because a candidate is available.
7. Keep approval for installation, project adoption, runtime activation,
   credential changes, merge and release distinct and scoped. Review tool
   updates with the same intake gates.

## Pilot order and resource choices

Start with actionlint and zizmor on a hosted CI runner; they address different
failure classes. Next compare Gitleaks against the existing scan-secrets.py
baseline and OSV-Scanner against existing dependency management. Do not
remove baseline checks until replacement evidence is independently reviewed.
Use on-demand tools instead of permanent services where possible.

Prefer creating small first-party skills from existing task, evidence and
pre-merge contracts; third-party skills are untrusted supply-chain inputs.
MCP Inspector is a testing client, not a sandbox or authorization boundary.
Prompt evaluations complement deterministic tests; they cannot replace them.
Spec Kit and Agentic Workflows are optional later pilots, not orchestrator
replacements. No model/API usage or paid execution is authorized by this file.

## Qualification record (per candidate)

- Gap / alternatives / benefit:
- Canonical repository / publisher / reviewed release / immutable identity:
- License and advisories / dependency provenance / verification method:
- Authorized scope / risk / permissions / network / limits / data classification:
- Exact environment / positive and negative cases / evidence references:
- Cost and resource observations / residual risks / rollback:
- Validation status: NOT RUN until retained evidence exists.
- Installation and activation authorization: NOT GRANTED by this document.
- Reviewer / decision / review date:

Related: docs/MCP_SERVER_SECURITY_POLICY.md,
docs/CI_SUPPLY_CHAIN_SECURITY_POLICY.md, docs/AGENT_EXECUTION_AUDIT_POLICY.md,
docs/GOVERNANCE_MATURITY_MODEL.md, docs/SECURITY_ADOPTION_NOTES_2026-11-04.md.
