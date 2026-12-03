#!/usr/bin/env python3
"""Validate frozen Workstream B candidate FASTA against expected checksums.

Usage:
  python scripts/validate_frozen_candidates.py
  python scripts/validate_frozen_candidates.py --fasta results/solve/wp57_af_jobs/candidates.fasta
"""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_FASTA = ROOT / "results/solve/wp57_af_jobs/candidates.fasta"
# Frozen baseline (WP55-WP60 / dual_workstream_execution); update only with
# new version ID + checksum + justification in candidate inventory docs.
EXPECTED = {
    "C1_graft_GGGGG|linear_graft|WP45_baseline": ("9b33f90209be3bf8", 19),
    "C2_graft_PAPAP|linear_graft|WP48": ("cc0cbc0d705f73f6", 19),
    "C3_graft_GGSGG|linear_graft|WP55": ("0ea234b55683e515", 19),
    "C4_graft_GSGSG|linear_graft|WP55": ("d04da4e908a8b429", 19),
    "C5_cyc_disulfide_GGGGG|cyclic_graft|WP55": ("cb05a5f48d1252d5", 21),
    "C6_TPP1_mini_7TRE_160_220|scaffolded_minidomain|WP55_best_P6": ("d7df4a285a9c4858", 61),
    "C7_TPP1_mini_2I46_160_220|apo_scaffold|WP55": ("d7df4a285a9c4858", 61),
    "C8_TPP1_mini_edited|edited_discovered_protein|WP55_sequence_hypothesis": ("86caa12f402de881", 58),
    "NATIVE_TEL_positive_control|TPP1_166-215_native": ("34fd461356f4e282", 58),
    "SCRAMBLE_negative_control|composition_matched_scramble": ("7034e8dab6617746", 19),
    "C9_bound_edited_7TRE160-220_T164K_Q205K": ("be7d5bc2167caab8", 61),
}


def parse_fasta(path: Path) -> dict[str, str]:
    seqs = {}
    name = None
    cur = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith(">"):
            if name is not None:
                seqs[name] = "".join(cur)
            name = line[1:]
            cur = []
        else:
            cur.append(line)
    if name is not None:
        seqs[name] = "".join(cur)
    return seqs


def validate(path: Path) -> dict:
    seqs = parse_fasta(path)
    errors = []
    for name, (exp_hash, exp_len) in EXPECTED.items():
        if name not in seqs:
            errors.append(f"missing: {name}")
            continue
        seq = seqs[name]
        got_hash = hashlib.sha256(seq.encode()).hexdigest()[:16]
        if len(seq) != exp_len:
            errors.append(f"length mismatch: {name}: got {len(seq)} expected {exp_len}")
        if got_hash != exp_hash:
            errors.append(f"hash mismatch: {name}: got {got_hash} expected {exp_hash}")
    extra = [k for k in seqs if k not in EXPECTED]
    return {
        "fasta": str(path),
        "ok": not errors,
        "errors": errors,
        "extra_entries": extra,
        "checked": len(EXPECTED),
        "found": len(seqs),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fasta", type=Path, default=DEFAULT_FASTA)
    args = ap.parse_args()
    report = validate(args.fasta)
    print(json.dumps(report, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
