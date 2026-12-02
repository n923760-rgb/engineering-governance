# Master Engineering System — Global Reference

This is the navigation entry point for the central, project-agnostic engineering system.

## Authoritative files

1. `MASTER_GOVERNANCE.md` — primary Master Engineering System.
2. `AGENTS.md` — repository-specific maintenance instructions.
3. `docs/NEW_PROJECT_ADOPTION_PROMPT.md` — Universal Project Start Prompt v3.
4. `docs/ADOPTION_GUIDE.md` — project adoption and re-baseline process.
5. `docs/QUICK_START.md` — shortest safe adoption path.
6. `templates/MASTER_ENGINEERING_BASELINE_REPORT.md` — first-round read-only report.
7. `templates/MASTER_ENGINEERING_ROADMAP.md` — one permanent roadmap template.
8. `templates/TASK_PACKET.md` — bounded work order.
9. `templates/RESULT_PACKET.md` — attributable task result.
10. `templates/PROJECT_PROFILE.md` — target-project customization.
11. `templates/REPOSITORY_ENGINEERING_INSTRUCTIONS.md` — repository execution rules.
12. `templates/ENGINEERING_ENVIRONMENT_CONTRACT.md` — engineering lab/environment contract.
13. `templates/RESOURCE_MAP.md` — authoritative resource locations.
14. `templates/ADOPTION_STATUS.md` — adoption qualification ledger.
15. `templates/PROTECTED_ACTIONS.md` — protected-action authorization record.
16. `docs/MCP_SERVER_SECURITY_POLICY.md` — MCP package lifecycle, provenance and least privilege.
17. `docs/AGENT_EXECUTION_AUDIT_POLICY.md` — runtime call authorization and adversarial checks.
18. `docs/CI_SUPPLY_CHAIN_SECURITY_POLICY.md` — Actions, OIDC, lockfiles and agent dependencies.
19. `docs/VULNERABILITY_RESPONSE_AND_RECOVERY.md` — advisory triage, runtime checks and restore tests.
20. `docs/SECURITY_ADOPTION_NOTES_2026-11-04.md` — dated research and applicability ledger.
21. `docs/GOVERNANCE_MATURITY_MODEL.md` — evidence-gated maturity levels and agent autonomy qualifications.
22. `docs/EXTERNAL_TOOL_INTAKE_2026-12-02.md` — candidate tools, qualification gates and optional pilot order.

## Permanent operating loop

OWNER GOAL
→ VERIFIED EXECUTION CAPABILITY
→ LIVE REPOSITORY VERIFICATION
→ GOVERNANCE
→ MASTER ROADMAP
→ ENGINEERING LAB
→ ATOMIC TASK
→ ISOLATED EXECUTION
→ VALIDATION
→ DIFF + EVIDENCE
→ RESULT PACKET
→ CONTROLLER QUALIFICATION
→ OWNER / NEXT TASK / MERGE OR RELEASE DECISION

## Fixed target-project storage

- `/ENGINEERING/MASTER_ROADMAP.md` — one canonical roadmap.
- `/ENGINEERING/REPORTS/` — detailed reports.
- `/ENGINEERING/EVIDENCE/` — evidence indexes/metadata.

Do not create a competing roadmap elsewhere in the same project.

## First-round rule

Every newly adopted or re-baselined project begins with a **read-only Master Re-baseline**. No source mutation or roadmap write belongs in that first round.

The first formal deliverable is the `MASTER ENGINEERING BASELINE REPORT`, containing a proposed initial/updated roadmap state.

## Five mandatory questions

1. What exact source are we working from?
2. What execution capabilities are actually available?
3. Who authorized this exact action?
4. What evidence proves the result?
5. What actions were intentionally not performed or were blocked?

## Target-project rule

This repository is the **reference**, not the source of live truth for another project. Derive target facts live.

## Version, Risk, and Trust
Use docs/AUTHORITY_MODEL.md for precedence; live facts are a separate evidence axis. Projects record governance/GOVERNANCE_LOCK.json and review central updates before adoption. Read docs/RISK_PROFILES.md for scoped session deltas and docs/UNTRUSTED_CONTENT_POLICY.md for external content. Active owner authorization persists within its conditions.
