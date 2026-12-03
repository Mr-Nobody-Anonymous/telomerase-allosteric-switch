# Workstream B — Candidate Inventory

**Status:** `IN_PROGRESS` (computational inventory; no physical materials)

| Candidate | Length (aa) | SHA256-16 | Sequence | Material | Binding | Function |
|---|---:|---|---|---|---|---|
| `C1_graft_GGGGG|linear_graft|WP45_baseline` | 19 | `9b33f90209be3bf8` | `DWEEKEFGGGGGFSLLPTE` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| `C2_graft_PAPAP|linear_graft|WP48` | 19 | `cc0cbc0d705f73f6` | `DWEEKEFPAPAPFSLLPTE` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| `C3_graft_GGSGG|linear_graft|WP55` | 19 | `0ea234b55683e515` | `DWEEKEFGGSGGFSLLPTE` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| `C4_graft_GSGSG|linear_graft|WP55` | 19 | `d04da4e908a8b429` | `DWEEKEFGSGSGFSLLPTE` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| `C5_cyc_disulfide_GGGGG|cyclic_graft|WP55` | 21 | `cb05a5f48d1252d5` | `CDWEEKEFGGGGGFSLLPTEC` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| `C6_TPP1_mini_7TRE_160_220|scaffolded_minidomain|WP55_best_P6` | 61 | `d7df4a285a9c4858` | `EALDTSDWEEKEFGFRGTEGRLLLLQDCGVHVQVAEGGAPAEFYLQVDRFSLLPTEQPRLR` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| `C7_TPP1_mini_2I46_160_220|apo_scaffold|WP55` | 61 | `d7df4a285a9c4858` | `EALDTSDWEEKEFGFRGTEGRLLLLQDCGVHVQVAEGGAPAEFYLQVDRFSLLPTEQPRLR` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| `C8_TPP1_mini_edited|edited_discovered_protein|WP55_sequence_hypothesis` | 58 | `86caa12f402de881` | `ALDKSDWEEKEFGFEKTEGRLLLLQDCGVHVQVAEGGAPADFYLKVDRFSLLPTEQPA` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| `NATIVE_TEL_positive_control|TPP1_166-215_native` | 58 | `34fd461356f4e282` | `DWEEKEFGTLGGRGKEATPTWAKLLVQQHGVSRQVAEGAGAPAEFYLQVDRFSLLPTE` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| `SCRAMBLE_negative_control|composition_matched_scramble` | 19 | `7034e8dab6617746` | `EEWDFKEGGGGGFSLPTEL` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |
| `C9_bound_edited_7TRE160-220_T164K_Q205K` | 61 | `be7d5bc2167caab8` | `EALDKSDWEEKEFGFRGTEGRLLLLQDCGVHVQVAEGGAPAEFYLKVDRFSLLPTEQPRLR` | `NOT_TESTED` | `NOT_TESTED` | `NOT_TESTED` |

## Priority panel
- **C6_TPP1_mini_7TRE_160_220** — bound-frame minidomain, epitope RMSD 0.0 Å to bound frame (geometry ref).
- **C9_bound_edited_7TRE160-220_T164K_Q205K** — bound-frame edit fixing C8 apo mismatch (0.346 Å vs 7TRE).
- **C1_graft_GGGGG** — small graft; MD drift red flag (9.66 Å last at 30 ps).
- **Controls:** NATIVE_TEL, SCRAMBLE. C5 held: cyclization chemistry unvalidated. C8 deprioritized (apo mismatch).
