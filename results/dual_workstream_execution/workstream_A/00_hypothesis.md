# Workstream A — Hypothesis

**Status:** `IN_PROGRESS` (computational audit only)

## Central question
Does TPP1 influence telomerase primarily through affinity, primer retention, repeat-addition processivity, or a combination of these mechanisms?

## Competing hypotheses

| ID | Hypothesis | What would support it | What would challenge it | Status |
|---|---|---|---|---|
| H1 | TPP1 primarily changes initial catalytic activity | Independent initial-activity measurement changes with TPP1; controls exclude assay artifacts | Initial activity unchanged while processivity/retention metrics change | `NOT_TESTED` |
| H2 | TPP1 primarily changes primer retention | Independent primer-retention/chase readout changes with TPP1 | Retention unchanged; processivity distribution explained by other parameters | `NOT_TESTED` |
| H3 | TPP1 primarily changes repeat-addition processivity (RAP) | Product-length distribution and independent kinetic evidence support RAP change | Same distribution explained by retention/activity; identifiability analysis shows non-unique mapping | `NOT_TESTED` |
| H4 | Combined/mixed mechanism | Evidence separates contributions; no single mechanism fits all independent measurements | A single mechanism adequately explains all independent measurements | `NOT_TESTED` |

## Identifiability caution
Per existing repo analysis (`scripts/mechanism_classification_checks.py`, manuscript/tests), processivity distributions alone cannot uniquely distinguish extension-rate vs retention mechanisms under the stated model. Direct/independent kinetic information is required. No mechanism claim may be promoted without independent measurements.
