# ColabFold/AF-Multimer External Template (NOT RUN IN SANDBOX)

> **External GPU compute required.** Outputs are computational screening only, not binding evidence.

## Inputs (frozen)
- `candidates.fasta` — C1-C9 + NATIVE_TEL + SCRAMBLE
- `TERT_TEN_1-200.fasta` / `TERT_full.fasta` — target context
- `af_multimer_jobs.json` — job manifest (includes C9)

## ColabFold example (run in Colab/GPU environment)
```bash
pip install -U colabfold[alphafold]
colabfold_batch --num-recycle 3 --num-models 5 candidates.fasta outputs/
```
For multimer complex jobs, prepare paired FASTA files per `af_multimer_jobs.json` (candidate:target) as required by your ColabFold version.

## Record
- software version, model weights, seeds, date, GPU type
- pLDDT, pTM/ipTM, PAE, interface residues, cross-seed consistency
- mark all outputs `COMPUTATIONAL_SCREEN_ONLY`
