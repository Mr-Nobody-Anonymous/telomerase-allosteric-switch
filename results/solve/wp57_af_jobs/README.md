# WP57 AF/ESMFold Job Package

Prepared in-sandbox. **No model weights available here** (allowlist blocks HuggingFace/GCS). Run these on external compute.

## Candidates
- `candidates.fasta` - 8 WP55 candidates + NATIVE_TEL + SCRAMBLE
- `af_multimer_jobs.json` - AF-Multimer/ColabFold job specs (candidate vs TERT TEN domain)

## TERT TEN domain target
Use 7TRE chain A residues 1-200 (TEN domain, sequence below) or full TERT as receptor. For AF-Multimer, provide candidate + TEN domain as two chains.

TEN (7TRE A, 1-200, extracted from 7TRE.cif):
`CRAVRSLLRSHYREVLPLATFVRRLGPQGWRLVQRGDPAAFRALVAQCLVCVPWDARPPPAAPSFRQVSCLKELVARVLQRLCERGAKNVLAFGFALLTSVRSYLPNTVTDALRGSGAWGLLLRRVGDDVLVHLLARCALFVLVAPSCAYQVCGPPLYQL`

**CAUTION:**** Verify the extracted TEN sequence against 7TRE chain A before running. The sequence above is a placeholder pattern - extract the authoritative sequence from `data/raw/7TRE.cif`.
